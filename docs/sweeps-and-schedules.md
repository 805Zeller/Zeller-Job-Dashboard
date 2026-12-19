# Sweeps and schedules

Four recurring jobs keep the pipeline fed without spamming you. Templates
are in [`../schedules/`](../schedules/); cadences/times come from
`config/profile.yaml`. Create them one at a time with your Muse and
confirm each schedule and timezone before it goes live.

| Job | Default cadence | What it checks | Messages you when |
|---|---|---|---|
| Courier | Daily ~12:15, inside a 9–5 tailoring window | Approved-but-unsent dashboard jobs | ≥1 tailored version delivered |
| Watchlist check | Every 72h ~08:10, rotating thirds | Next third of your target-company list | ≥1 verified Excellent/Good fit |
| ATS sweep | Mon/Thu/Sun ~09:05 | Greenhouse + Ashby boards via `scripts/ats_sweep.py` | ≥1 verified Excellent/Good fit |
| Job-board sweep | Mon/Thu/Sun ~10:00 | Monster, ZipRecruiter, CareerBuilder | ≥1 verified Excellent/Good fit |

## Shared sweep rules

- **Excellent and Good fits only** in recurring sweeps; Tangential is out
  (it enters only via roles you send or manual sourcing you request).
- Title matches are a net, not a filter: read each promising posting in
  full on the employer's own board, verify it is open, classify honestly,
  and apply [`sourcing-rules.md`](sourcing-rules.md) (pay, location,
  freshness from the employer's date, 95% exception standard, pass lanes).
- Dedupe against the full catalog and seen list before presenting.
- Present each keeper with fit rating, title, company, location/work
  type, pay (labeled estimate where applicable), posted date, employer
  apply link, why it fits, and the honest gap — for your add/pass call.
- **Never add roles, never apply, never contact an employer/recruiter.**
- If nothing verified is found: send nothing; append a one-line log entry
  (date, scope checked, candidates triaged, keepers by fit, any
  inaccessible source). Silent logs are local, gitignored files.
- If a site blocks or rate-limits: stop on that site for the run, log it,
  continue with the others. Do not bypass blocks, sign in, or create
  accounts for a sweep.

## Watchlist rotation

Keep a pointer file (e.g. `watchlist-rotation.json`, gitignored) recording
which third was checked last; each run checks the next third and advances
the pointer, so every company is re-checked roughly every 9 days at a
72-hour cadence. Start from `data/target-companies.example.csv` (102
public companies across B2B SaaS, AI, media/entertainment, fintech, and
creator economy, with careers URLs and ATS type) and edit it to your
lanes. If a board URL stops resolving, check the company's corporate
careers page before dropping the company. Revisit the cadence after two
weeks: if the hit rate is near zero, drop to weekly.

## ATS sweep script

`scripts/ats_sweep.py` sweeps public Greenhouse and Ashby boards and
dedupes hits against your local catalog export:

- **Greenhouse**: public JSON API
  (`boards-api.greenhouse.io/v1/boards/{token}/jobs`) — title, location,
  first-published date, apply URL. Pay is not exposed (always null).
- **Ashby**: parses the public board page's embedded postings — title,
  location, work type, compensation summary when published. **No posted
  date**, so freshness must be checked on the individual job page.
- Boards and title keywords come from `config/boards.json` (copy the
  example); `--all` can also derive board tokens from catalog URLs.
- Output is a JSON report: per-board counts, failures with reasons, and
  candidates classified `new` / `on_board` / `possible_duplicate`.
- Read-only: it never writes to the dashboard, sheet, or Resume Tailor,
  and never contacts anyone. One retry on 429/5xx, polite sleep between
  boards; a failed board is logged and the run continues.

```bash
cp config/boards.example.json config/boards.json   # then edit
cp data/catalog.example.json data/catalog.json     # your real catalog export
python3 scripts/ats_sweep.py --config config/boards.json --catalog data/catalog.json
```

## Job-board sweep

Searches Monster, ZipRecruiter, and CareerBuilder for remote and
home-metro full-time roles using your title clusters
(`data/job-alert-definitions.md`), posted within the last 7 days where
the site supports a date filter. Verify keepers on the employer's own
careers/ATS page and capture the employer apply link where possible;
otherwise present the aggregator link labeled as such.

## Courier

See the contract in [`architecture.md`](architecture.md). Before each run
(and again before presenting results), check your mailbox for application
confirmations for queued jobs — people often apply the same day a role is
added, and an already-applied job must never be tailored or presented as
"ready to apply".

## Morning briefing (optional companion)

A short daily briefing (calendar, weather, one line per scan that
finished that morning) pairs well with the 08:10 watchlist slot. Rule:
scan lines come only from scans that actually finished that morning —
never report a scan as "nothing new" before it has run.
