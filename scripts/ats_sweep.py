#!/usr/bin/env python3
"""Sweep public Greenhouse/Ashby job boards and dedupe against a local catalog.

Read-only: this script reads public boards and a local catalog JSON file.
It never writes to a dashboard, sheet, or resume tool, and never contacts
any employer or recruiter.

How each ATS is read
--------------------
* Greenhouse — public JSON API, no auth:
      GET https://boards-api.greenhouse.io/v1/boards/{token}/jobs
  Returns title, location, first_published, updated_at, absolute_url.
  Pay is not exposed by this API, so pay is always null for Greenhouse.
* Ashby — no stable public listing API. This fetches the public board page
  https://jobs.ashbyhq.com/{token} and parses the embedded "jobPostings"
  JSON array (title, location, workplace type, compensation summary).
  FRAGILITY: if Ashby changes its frontend rendering, the reader returns
  a per-board failure ("jobPostings array not found") instead of crashing.
  Ashby briefs carry NO posted date, so freshness must be checked on the
  individual job page before a candidate is presented as fresh.

Dedupe
------
Candidates are classified against your catalog (data/catalog.json shape:
{"jobs": [{"key", "company", "title", "url", ...}, ...]} or a bare list):
  * "on_board"           exact normalized company+title match, or key match
  * "possible_duplicate" loose title match (parentheticals / team suffixes
                         stripped) — treat as on-board until a human checks
  * "new"                in neither set: a genuine candidate
Title keyword matching is only a first-pass net. Every "new" candidate
still needs a full-posting read for remit fit, pay, location, and
freshness before it is presented (see docs/sourcing-rules.md).

Usage
-----
  cp config/boards.example.json config/boards.json   # then edit
  cp data/catalog.example.json data/catalog.json     # your real catalog
  python3 scripts/ats_sweep.py [--config PATH] [--catalog PATH]
                               [--boards gh:token,ashby:token,...]
                               [--all] [--out PATH] [--sleep SECONDS]

  --config   boards/keywords JSON (default: config/boards.json if present,
             else config/boards.example.json)
  --catalog  catalog JSON for dedupe (default: data/catalog.json if
             present, else no dedupe baseline)
  --boards   comma list overriding the config boards; prefix gh:/ashby:
             to force the ATS (unknown tokens try Greenhouse, then Ashby)
  --all      also derive board tokens from catalog job URLs
  --out      report path (default: ats-sweep-report-<date>.json in cwd)

Dependencies: Python 3 standard library only.
"""

import argparse
import json
import re
import sys
import time
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_KEYWORDS = [
    "Marketing Operations", "Program Manager", "GTM Operations",
    "Creative Operations", "Chief of Staff", "Business Operations",
    "Marketing Technology", "AI Operations", "Demand Operations",
    "Campaign Operations",
]
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) job-search-starter-kit ats-sweep/1.0"}


# ------------------------------------------------------------------ helpers
def slug_key(company, title):
    """Catalog-style key: lowercase, '&' dropped, non-alnum -> '-'."""
    s = "%s %s" % (company or "", title or "")
    s = s.replace("&", "")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-z0-9]+", "-", s.lower())
    return re.sub(r"-+", "-", s).strip("-")


def norm_company(name):
    if not name:
        return ""
    name = name.split("—")[0].split(" - ")[0]
    name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    name = re.sub(r"[^a-z0-9]+", " ", name.lower())
    return re.sub(r"\s+", " ", name).strip()


def norm_title(title, loose=False):
    if not title:
        return ""
    t = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    t = t.lower()
    if loose:
        t = t.split("—")[0]
        t = re.sub(r"\s-\s.*$", "", t)
        t = re.sub(r"\([^)]*\)", "", t)
    t = t.replace("&", " and ")
    t = re.sub(r"[^a-z0-9]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def load_catalog(path):
    if not path or not Path(path).exists():
        return []
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    jobs = data.get("jobs", []) if isinstance(data, dict) else data
    return [j for j in jobs if isinstance(j, dict) and j.get("company") and j.get("title")]


def build_dedup_sets(jobs):
    keys, exact, loose = set(), set(), set()
    for j in jobs:
        if j.get("key"):
            keys.add(j["key"])
        keys.add(slug_key(j["company"], j["title"]))
        exact.add((norm_company(j["company"]), norm_title(j["title"])))
        loose.add((norm_company(j["company"]), norm_title(j["title"], loose=True)))
    return keys, exact, loose


def derive_board_tokens(jobs):
    """token -> (ats, company), from catalog job URLs."""
    tokens = {}
    for j in jobs:
        url = j.get("url") or ""
        m = re.search(r"(?:job-boards\.greenhouse\.io|boards\.greenhouse\.io)/([^/?#]+)", url)
        if m:
            tokens.setdefault(m.group(1), ("gh", j["company"]))
            continue
        m = re.search(r"jobs\.ashbyhq\.com/([^/?#]+)", url)
        if m:
            tokens.setdefault(m.group(1), ("ashby", j["company"]))
    return tokens


# ------------------------------------------------------------------ fetching
def http_get(url, timeout=25):
    req = Request(url, headers=UA)
    with urlopen(req, timeout=timeout) as resp:
        return resp.status, resp.read()


def fetch_with_retry(url, timeout=25, retries=1):
    """One retry on 429/5xx or connection error, with a short backoff."""
    last_exc = None
    for attempt in range(retries + 1):
        try:
            return http_get(url, timeout=timeout)
        except HTTPError as e:
            last_exc = e
            if e.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(3 * (attempt + 1))
                continue
            raise
        except URLError as e:
            last_exc = e
            if attempt < retries:
                time.sleep(2)
                continue
            raise
    raise last_exc


def fetch_greenhouse(token):
    url = "https://boards-api.greenhouse.io/v1/boards/%s/jobs" % token
    status, body = fetch_with_retry(url)
    jobs = json.loads(body.decode("utf-8")).get("jobs", [])
    out = [{
        "title": j.get("title"),
        "location": (j.get("location") or {}).get("name"),
        "work_type": None,   # not exposed by the boards API
        "pay": None,         # nor is pay
        "posted": j.get("first_published"),
        "updated": j.get("updated_at"),
        "url": j.get("absolute_url"),
        "source_id": str(j.get("id")),
    } for j in jobs]
    return out, {"total_listed": len(jobs), "http_status": status}


def _extract_json_array(html, marker):
    """JSON array following `marker`, via bracket matching (string-aware)."""
    i = html.find(marker)
    if i == -1:
        return None
    j = html.find("[", i)
    if j == -1:
        return None
    depth, in_str, esc, k = 0, False, False, j
    while k < len(html):
        c = html[k]
        if in_str:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                in_str = False
        elif c == '"':
            in_str = True
        elif c == "[":
            depth += 1
        elif c == "]":
            depth -= 1
            if depth == 0:
                return json.loads(html[j:k + 1])
        k += 1
    return None


def fetch_ashby(token):
    url = "https://jobs.ashbyhq.com/%s" % token
    status, body = fetch_with_retry(url)
    postings = _extract_json_array(body.decode("utf-8", errors="replace"),
                                   '"jobPostings":')
    if postings is None:
        raise ValueError("jobPostings array not found in board HTML — "
                         "Ashby may have changed its frontend rendering")
    out = []
    for p in postings:
        locs = [p.get("locationName")]
        for s in p.get("secondaryLocations") or []:
            if s.get("locationName"):
                locs.append(s["locationName"])
        out.append({
            "title": p.get("title"),
            "location": " • ".join(x for x in locs if x) or None,
            "work_type": p.get("workplaceType"),
            "pay": p.get("compensationTierSummary") or None,
            "posted": None,  # Ashby briefs carry no posted date
            "updated": None,
            "url": "https://jobs.ashbyhq.com/%s/%s" % (token, p.get("id")),
            "source_id": p.get("id"),
        })
    return out, {"total_listed": len(postings), "http_status": status}


FETCHERS = {"gh": fetch_greenhouse, "ashby": fetch_ashby}


# ------------------------------------------------------------------ matching
def match_keyword(title, keywords):
    t = (title or "").lower()
    for kw in keywords:
        if kw.lower() in t:
            return kw
    return None


def age_days(iso):
    if not iso:
        return None
    try:
        dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return (datetime.now(timezone.utc) - dt).days
    except ValueError:
        return None


def sweep_board(token, ats, company, keywords, freshness_days):
    report = {"token": token, "ats": ats, "company": company, "status": "ok",
              "total_listed": 0, "keyword_matches": 0, "on_board": 0,
              "possible_duplicate": 0, "new": 0, "error": None}
    candidates = []
    try:
        jobs, meta = FETCHERS[ats](token)
    except HTTPError as e:
        report.update(status="failed", error="HTTP %s on %s board %s" % (e.code, ats, token))
        return report, candidates
    except Exception as e:  # URLError, JSON error, Ashby parse failure, ...
        report.update(status="failed", error="%s: %s" % (type(e).__name__, e))
        return report, candidates
    report["total_listed"] = meta["total_listed"]
    for j in jobs:
        kw = match_keyword(j["title"], keywords)
        if not kw:
            continue
        report["keyword_matches"] += 1
        age = age_days(j["posted"])
        candidates.append({
            "board": token, "ats": ats, "company": company,
            "title": j["title"], "matched_keyword": kw,
            "location": j["location"], "work_type": j["work_type"],
            "pay": j["pay"], "posted": j["posted"], "updated": j["updated"],
            "age_days": age,
            "fresh": age is not None and age <= freshness_days,
            "url": j["url"], "dedup": "new", "catalog_match": None,
        })
    return report, candidates


def classify(cand, dedup):
    keys, exact, loose = dedup
    company, title = cand["company"], cand["title"]
    if slug_key(company, title) in keys or \
            (norm_company(company), norm_title(title)) in exact:
        cand["dedup"] = "on_board"
    elif (norm_company(company), norm_title(title, loose=True)) in loose:
        cand["dedup"] = "possible_duplicate"
    if cand["dedup"] != "new":
        cand["catalog_match"] = {"company": company, "title": title}
    return cand


# ------------------------------------------------------------------ main
def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Sweep Greenhouse/Ashby boards and dedupe against a local catalog.")
    ap.add_argument("--config", default=None, help="boards/keywords JSON")
    ap.add_argument("--catalog", default=None, help="catalog JSON for dedupe")
    ap.add_argument("--boards", help="comma list of tokens, optionally gh:/ashby: prefixed")
    ap.add_argument("--all", action="store_true",
                    help="also derive board tokens from catalog URLs")
    ap.add_argument("--out", default=None)
    ap.add_argument("--sleep", type=float, default=0.5,
                    help="pause between boards, seconds")
    args = ap.parse_args(argv)

    config_path = Path(args.config) if args.config else (
        REPO_ROOT / "config" / "boards.json"
        if (REPO_ROOT / "config" / "boards.json").exists()
        else REPO_ROOT / "config" / "boards.example.json")
    config = json.loads(config_path.read_text(encoding="utf-8")) \
        if config_path.exists() else {}
    keywords = config.get("title_keywords") or DEFAULT_KEYWORDS
    freshness_days = int(config.get("freshness_window_days") or 21)

    catalog_path = Path(args.catalog) if args.catalog else REPO_ROOT / "data" / "catalog.json"
    catalog = load_catalog(catalog_path)
    dedup = build_dedup_sets(catalog)
    derived = derive_board_tokens(catalog)

    # boards: token -> (ats, company)
    boards = {}
    for b in config.get("boards", []):
        boards[b["token"]] = (b.get("ats", "gh"), b.get("company") or b["token"])
    if args.all:
        for token, (ats, company) in derived.items():
            boards.setdefault(token, (ats, company))
    if args.boards:
        boards = {}
        for raw in args.boards.split(","):
            raw = raw.strip()
            if not raw:
                continue
            if ":" in raw:
                ats, token = raw.split(":", 1)
                token = token.strip()
                company = derived.get(token, (None, token))[1]
                boards[token] = (ats.strip(), company)
            elif raw in derived:
                boards[raw] = derived[raw]
            else:
                boards[raw] = ("gh", raw)  # unknown: try GH, then Ashby

    if not boards:
        print("no boards configured; see config/boards.example.json", file=sys.stderr)
        return 2

    per_board, failures, all_candidates = [], [], []
    board_items = sorted(boards.items())
    for i, (token, (ats, company)) in enumerate(board_items):
        attempts = [ats] if ats in FETCHERS else ["gh", "ashby"]
        # Unknown tokens (no catalog/config ATS): GH first, Ashby fallback.
        if token not in derived and not any(
                b.get("token") == token for b in config.get("boards", [])) \
                and args.boards and ":" not in (args.boards or ""):
            attempts = ["gh", "ashby"]
        rep, cands, tried, first_err = None, [], [], None
        for a in attempts:
            if i > 0 or a != attempts[0]:
                time.sleep(args.sleep)
            rep, cands = sweep_board(token, a, company, keywords, freshness_days)
            tried.append(a)
            if rep["status"] == "ok":
                break
            if len(attempts) > 1 and a == attempts[0]:
                first_err = rep["error"]
                continue
            if len(attempts) > 1:
                rep["error"] = "GH: %s | Ashby: %s" % (first_err, rep["error"])
        if rep["status"] != "ok":
            failures.append({"token": token, "ats_tried": tried, "error": rep["error"]})
        for c in cands:
            classify(c, dedup)
            rep[c["dedup"] if c["dedup"] != "new" else "new"] += 1
        per_board.append(rep)
        all_candidates.extend(cands)
        print("[%s/%s] %s (%s): listed=%s matches=%s new=%s on_board=%s dup?=%s %s" % (
            i + 1, len(board_items), token, rep["ats"], rep["total_listed"],
            rep["keyword_matches"], rep["new"], rep["on_board"],
            rep["possible_duplicate"],
            ("FAILED: " + rep["error"]) if rep["status"] != "ok" else ""), flush=True)

    new_cands = [c for c in all_candidates if c["dedup"] == "new"]
    report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "config_path": str(config_path),
        "catalog_path": str(catalog_path) if catalog else None,
        "catalog_roles": len(catalog),
        "boards_attempted": len(board_items),
        "boards_ok": sum(1 for r in per_board if r["status"] == "ok"),
        "boards_failed": len(failures),
        "title_keywords": keywords,
        "freshness_window_days": freshness_days,
        "totals": {
            "listed": sum(r["total_listed"] for r in per_board),
            "keyword_matches": sum(r["keyword_matches"] for r in per_board),
            "on_board": sum(r["on_board"] for r in per_board),
            "possible_duplicate": sum(r["possible_duplicate"] for r in per_board),
            "new": len(new_cands),
        },
        "per_board": per_board,
        "failures": failures,
        "candidates": sorted(all_candidates,
                             key=lambda c: (c["dedup"] != "new", c["board"], c["title"] or "")),
        "new_candidates": new_cands,
        "notes": [
            "Greenhouse pay is not exposed by the boards API (always null).",
            "Ashby briefs carry no posted date: freshness must be checked on the job page.",
            "Title match is a first-pass net only; read each new posting in full "
            "for remit fit, pay, location, and freshness before presenting it.",
        ],
    }
    out = Path(args.out) if args.out else Path(
        "ats-sweep-report-%s.json" % datetime.now().strftime("%Y-%m-%d"))
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print("wrote %s (%d candidates, %d new, %d failed boards)"
          % (out, len(all_candidates), len(new_cands), len(failures)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
