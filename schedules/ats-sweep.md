# Schedule template: ATS sweep (Greenhouse / Ashby)

- **Cadence:** weekly Mon/Thu/Sun at the profile time (default ~09:05
  local).
- **Timezone:** `person.timezone` from the profile.
- **Inputs:** `scripts/ats_sweep.py` + `config/boards.json`,
  `docs/sourcing-rules.md`, `config/profile.yaml`, dashboard catalog +
  seen list for dedupe.
- **State (local, gitignored):** sweep report JSON, one-line-per-run log.

## Instructions for the scheduled run

Run the ATS sweep:

```bash
python3 scripts/ats_sweep.py --config config/boards.json --catalog data/catalog.json
```

Read `docs/sourcing-rules.md` and the profile first. Look for
**Excellent and Good fits only** (Tangential is out). Title matches are
only a net, not a filter: read each promising posting in full on the
employer's own board, verify it is open, classify it Excellent or Good
honestly by remit and hard requirements, and check pay / location /
freshness (window from the **employer's own posting date**; Ashby board
listings carry no date, so check the date on the job page). Apply the
pay rule (floor with remote/equity exceptions; unposted pay estimated
and labeled), the location/age filters with the 95% exception standard,
and the pass lanes. Dedupe against the full catalog and seen list;
never re-present tracked, applied, passed, or declined roles.

Message the user **only** if at least one verified Excellent/Good role
is found, presenting each with fit rating, title, company,
location/work type, pay (stated or estimate, labeled), posted date,
employer apply link, why it fits, and the honest gap, for their
add/pass call. Record presentations in the seen list in the same run.
If nothing verified is found, send nothing and append a one-line log
entry (date, boards swept, candidates triaged, verified keepers by fit,
failed boards).

Never add roles to the dashboard or sheet, never apply, and never
contact an employer or recruiter. The script is read-only against
public boards; keep request volume polite (built-in sleep/retry) and
log failures instead of hammering a board.
