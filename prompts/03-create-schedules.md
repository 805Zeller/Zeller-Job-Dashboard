# Prompt: create the schedules

Give this to your Muse after both spaces exist and your
`config/profile.yaml` is filled in. Create the jobs **one at a time** and
confirm each cadence/timezone before moving on.

---

Set up my recurring job-search schedules from the templates in
`schedules/` in this repo, using the cadences and timezone in my
`config/profile.yaml`:

1. **Courier** (`schedules/courier.md`) — daily, inside my tailoring
   window. Sends approved dashboard jobs to Resume Tailor; messages me
   only when at least one tailored version is delivered.
2. **Watchlist check** (`schedules/watchlist-check.md`) — every 72
   hours, rotating thirds of my target-company list. Messages me only on
   a verified Excellent/Good fit; otherwise logs silently.
3. **ATS sweep** (`schedules/ats-sweep.md`) — Mon/Thu/Sun mornings,
   Greenhouse + Ashby via `scripts/ats_sweep.py`. Same message rule.
4. **Job-board sweep** (`schedules/job-board-sweep.md`) — Mon/Thu/Sun
   mornings, Monster / ZipRecruiter / CareerBuilder. Same message rule.

For every schedule: read `docs/sourcing-rules.md` and my profile first;
Excellent and Good fits only in sweeps; dedupe against my full catalog
and seen list; verify keepers live on the employer's own board with the
employer's apply link; **never add roles, apply, or contact anyone** —
present keepers for my add/pass decision. Logs and state files stay
local and gitignored.

After creating each one, show me its schedule, next run, and exact
message/silence conditions for my confirmation. Then run the ATS sweep
once manually so I can see the report format.
