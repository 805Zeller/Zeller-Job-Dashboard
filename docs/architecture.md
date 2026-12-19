# Architecture

## Pieces

```
                 ┌────────────────────────────────────────────┐
  sweeps/alerts  │            Job Fit Dashboard               │
  ─────────────► │  Excellent │ Good │ Tangential  (columns)  │
  (present only, │  Applied tab · Passed tab · Shortlist      │
   never add)    └──────────────┬─────────────────────────────┘
                                │ you approve a role
                                ▼
                        courier (daily)
                                │ tailorResume(jobTitle, company, description)
                                ▼
                 ┌────────────────────────────────────────────┐
                 │              Resume Tailor                 │
                 │  base resume → tailored versions +         │
                 │  matched/missing keywords + gap notes      │
                 └──────────────┬─────────────────────────────┘
                                │ version id linked back on the card
                                ▼
                        you apply yourself
                     on the employer's own site
```

Both spaces are **fullstack Muse artifacts** (server-backed, private to your
account, no public link). That is deliberate: Resume Tailor holds your
resume, and the dashboard holds your application pipeline. Neither should
ever be rebuilt as a public page.

Suggested slugs (yours may differ; keep them consistent everywhere):

- `resume-tailor`
- `job-fit-dashboard-live`

## Data ownership

- **Job catalog** (the cards): lives with the dashboard space. Catalog
  changes (adding a role) go through the space builder (`artifact.edit`),
  because there is intentionally no `addJob` action — every add is a
  reviewed, verified change with duplicate-key checks.
- **Dashboard state** (approvals, dismissals, shortlist, tailored version
  ids): server state, read/written only through the published actions in
  [`job-dashboard.md`](job-dashboard.md). Never edit the space's source,
  logs, or database directly.
- **Base resume + tailored versions**: server state in Resume Tailor, only
  through the actions in [the Resume Tailor spec](https://github.com/805Zeller/Zeller-Muse-Resume-Tailor/blob/main/docs/resume-tailor.md) in the companion repo.
- **Local files** (this repo, your copy): profile config, target-company
  list, catalog export for dedupe, seen lists, sweep logs. Personal state
  files are gitignored.
- **Google Sheet (optional)**: a mirror for browsing/sorting, synced
  changed-cells-only. It is *not* the source of truth and may carry
  sheet-only data. See [`google-sheet-sync.md`](google-sheet-sync.md).

## Cross-space links

The dashboard's "Tailored resume" button deep-links into Resume Tailor with
`?tailoredId=<id>`. Build that link **from the address the dashboard is
actually served under** (keep everything before the current space slug, swap
in the sibling slug) — never hardcode a root-relative `/spaces/...` path,
which drops the app-shell prefix and can fail with a "couldn't load space"
error before the target space even loads. Generate every sibling link
through one shared helper, and verify the click in the same shell/device
you actually use. See [`skills/cross-space-deep-links/SKILL.md`](https://github.com/805Zeller/Zeller-Muse-Resume-Tailor/blob/main/skills/cross-space-deep-links/SKILL.md) in the companion repo.

## The courier contract (summary)

Once a day, inside your tailoring window:

1. `listUnsentApprovals` on the dashboard. Empty → end silently.
2. For each unsent approved job, in order:
   - Skip any job on your explicit skip list (roles you are tailoring
     yourself); leave it unsent, do not report it as a failure.
   - Check your mailbox for an application confirmation for that exact
     company + title first; if you already applied, hold it out of
     tailoring and offer the Applied cleanup instead.
   - `markJobSending(jobKey)`.
   - Fetch the full posting text from the employer's apply link. If the
     page will not load, is login-walled, or has no usable description,
     build a 20–12,000 character summary from the card's own fields
     (title, company, location, pay, why-it-fits, gap).
   - `tailorResume` on Resume Tailor.
   - Only on success: `markJobSent`, then `markJobTailored` **with the new
     version id** so the card links straight to it.
   - On failure: leave the job unsent for the next run; do not retry in the
     same run.
3. If at least one version was delivered, send one short message naming
   each job that now has a tailored resume ready. Otherwise send nothing.

Timeout lesson: a `tailorResume` call can time out at dispatch yet complete
server-side afterwards. Before any retry, re-check `listTailored`
immediately; if a duplicate version appears, keep the highest id and delete
the earlier one. See [`skills/timeout-retry-without-duplicates/SKILL.md`](https://github.com/805Zeller/Zeller-Muse-Resume-Tailor/blob/main/skills/timeout-retry-without-duplicates/SKILL.md) in the companion repo.

## Downloads

Resume downloads must be **server-built files** (a `prepareDownload` action
returning a real URL), never client-side blob URLs — blob downloads are
swallowed by some mobile WebViews. If a download button misbehaves on your
device, the fallback is to fetch the version with `getTailored` and build
the `.docx` locally with [`scripts/build_tailored_docx.py`](https://github.com/805Zeller/Zeller-Muse-Resume-Tailor/blob/main/scripts/build_tailored_docx.py) from the companion repo, then send the
file in chat. Do not claim a download fix works on your device until you
have confirmed it there.

## What this system never does

- Apply to a job, or contact an employer/recruiter, on your behalf.
- Approve jobs for tailoring on its own — only your click/instruction.
- Edit your base resume without your explicit instruction.
- Add roles from a sweep without your add/pass decision.
- Present a role as new when it is already tracked, passed, or presented.
