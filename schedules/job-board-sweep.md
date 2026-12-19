# Schedule template: job-board sweep (Monster / ZipRecruiter / CareerBuilder)

- **Cadence:** weekly Mon/Thu/Sun at the profile time (default ~10:00
  local).
- **Timezone:** `person.timezone` from the profile.
- **Inputs:** `docs/sourcing-rules.md`, `config/profile.yaml`, title
  clusters in `data/job-alert-definitions.md`, dashboard catalog + seen
  list for dedupe.
- **State (local, gitignored):** one-line-per-run log.

## Instructions for the scheduled run

Check Monster (monster.com), ZipRecruiter (ziprecruiter.com), and
CareerBuilder (careerbuilder.com) for NEW postings that are
**Excellent or Good fits** (Tangential is out of recurring sweeps).
Read the sourcing rules and profile first, and search with the title
clusters from the job-alert definitions. Search each site for
remote roles (your country) and home-metro on-site/hybrid roles,
full-time, posted within the last 7 days where the site supports a
date filter.

Apply the standing rules: pay floor with remote/equity exceptions (a
range counts if it extends well above the floor; unposted pay estimated
and labeled); no hybrid/hub on-site outside the home metro and nothing
older than the freshness window unless 95%+ fit; down-weight the pass
lanes. Title matches are only a net: read each promising posting in
full, classify Excellent or Good honestly by remit and hard
requirements, verify it is still open, and whenever possible verify it
on the employer's own careers/ATS page and capture the employer's own
apply link rather than the aggregator URL. Dedupe against the full
catalog (company+title and job ID where available) and seen list; never
re-present tracked, applied, passed, or declined roles.

Do not sign in, create accounts, apply, or contact any employer or
recruiter. If a site blocks access or rate-limits, stop on that site
for this run, log it, and continue with the others; do not try to
bypass the block.

Message the user **only** if at least one verified Excellent/Good role
is found, presenting each with fit rating, title, company, source site,
location/work type, pay (stated or estimate, labeled), posted date,
employer apply link where verified (otherwise the aggregator link,
labeled as such), why it fits, and the honest gap, for their add/pass
call. Record presentations in the seen list in the same run. If
nothing verified is found, send nothing and append a one-line log
entry (date, sites checked, candidates triaged, verified keepers by
fit, any inaccessible site).

Never add roles to the dashboard or sheet.
