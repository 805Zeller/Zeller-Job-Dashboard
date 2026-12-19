# Schedule template: target-company watchlist check

- **Cadence:** every 72 hours at the profile time (default 08:10 local),
  rotating the target-company list in thirds.
- **Timezone:** `person.timezone` from the profile.
- **Inputs:** your target-company list (start from
  `data/target-companies.example.csv`), `docs/sourcing-rules.md`,
  `config/profile.yaml`, dashboard catalog + seen list for dedupe.
- **State (local, gitignored):** rotation pointer file recording which
  third was checked last; one-line-per-run check log.

## Instructions for the scheduled run

Check the next third of the target-company watchlist for NEW job
postings. Read the rotation pointer, check that third, then advance the
pointer. For each company, open its careers/board URL and look for
postings matching the sourcing rules: **Excellent and Good fits only**
(Tangential is out of recurring sweeps), pay rule, location rule,
freshness window from the **employer's own posting date**, and the 95%
standard for location/age exceptions. Classify each candidate Excellent
or Good honestly, by remit and hard requirements rather than title.

Every candidate must be verified live on the employer's own board with
the employer's own apply link, and deduped against the full dashboard
catalog (key and normalized company+title, employer job ID where
available) and the seen list. Never re-present roles already tracked,
applied to, passed, or previously presented and declined. A passed role
does not blacklist the company — new postings there are in scope. If a
board URL stops resolving, check the company's corporate careers page
before dropping the company; log boards you could not verify.

Message the user **only** if at least one verified Excellent/Good role
is found, presenting each with fit rating, title, company,
location/work type, pay (stated or estimate, labeled), posted date,
employer apply link, why it fits, and the honest gap, for their
add/pass call. Record every presentation in the seen list in the same
run. If nothing verified is found, send nothing and append a one-line
log entry (date, third checked, companies checked, candidates by fit,
unverifiable boards).

Never add roles to the dashboard or sheet, never apply, and never
contact an employer or recruiter. Revisit the cadence after two weeks
of runs; if the hit rate is near zero, propose dropping to weekly.
