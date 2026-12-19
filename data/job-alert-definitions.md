# Tuned job-alert definitions

Saved-search alerts you create **in your own LinkedIn/Indeed accounts**
(the agent cannot create alerts inside your accounts for you). Rules
referenced below live in `../docs/sourcing-rules.md`; numbers come from
`../config/profile.yaml` (defaults shown: $160k floor, 7-day alert
window, home metro = your metro).

## Organization

- One alert per title cluster, not one giant alert — a noisy cluster
  can be tuned or paused without losing the others.
- 12 definitions: **5 LinkedIn, 5 Indeed, 2 Google Jobs** (manual).
- Every alert: freshness **past week**, **full-time**, Easy Apply
  **off** (apply on company sites, not Easy Apply).
- Title keywords covered: Marketing Operations, Program Manager, GTM
  Operations, Creative Operations, Chief of Staff, Business Operations,
  Marketing Technology, AI Operations, Demand Operations, Campaign
  Operations. Edit the clusters to your lanes.
- Remote alerts cover your country; one companion alert covers your
  home metro on-site/hybrid (the local pool is small, so all keywords
  go in one alert). Remote roles based locally are caught by the
  remote alerts.
- The `NOT (...)` clauses are optional tuning against sales-ops /
  rev-ops noise. If an alert returns too few hits, delete the `NOT`
  clause first.

## LinkedIn (5 alerts)

Common filters for L1–L4 (re-apply on every alert — LinkedIn resets
filters on a new search): Location = your country; Workplace type =
Remote; Date posted = Past week; Experience level = Mid-Senior +
Director; Job type = Full-time; Salary = your floor+ (only matches
postings that disclose pay — see Notes); Easy Apply **off**; alert
frequency = Daily email.

### L1 — Core Marketing Ops (Remote)
```
("Marketing Operations" OR "Marketing Program Manager" OR "Program Manager, Marketing Operations") NOT ("Sales Operations" OR "Revenue Operations")
```

### L2 — GTM / Demand / Campaign Ops (Remote)
```
("GTM Operations" OR "Go-To-Market Operations" OR "Demand Operations" OR "Campaign Operations") NOT ("Sales Operations" OR "Revenue Operations" OR "GTM Readiness" OR "Field Operations")
```

### L3 — Creative & AI Ops (Remote)
```
("Creative Operations" OR "AI Operations" OR "Marketing AI Operations" OR "AI Marketing Operations")
```

### L4 — Leadership & Martech (Remote)
```
(("Chief of Staff" AND Marketing) OR ("Business Operations" AND Marketing) OR "Marketing Technology" OR "Marketing Technology Operations")
```

### L5 — Home metro combined (on-site / hybrid)
```
("Marketing Operations" OR "Program Manager" OR "GTM Operations" OR "Creative Operations" OR "Chief of Staff" OR "Business Operations" OR "Marketing Technology" OR "AI Operations" OR "Demand Operations" OR "Campaign Operations")
```
Location = your home metro; Workplace type = On-site + Hybrid; other
filters as L1–L4.

Setup: linkedin.com/jobs → paste keyword string + location → All
filters (above) → Show results → turn **Set alert** on, confirm Daily.
Repeat per alert. Manage later via the bell icon → Job alerts.

## Indeed (5 alerts)

Common filters for I1–I4: Where = Remote; Date posted = Last 7 days;
Job type = Full-time; Salary minimum = your floor (disclosed-pay only);
"Easily apply" **off**; Daily email alerts. Indeed has no
experience-level filter equivalent — seniority is triaged manually.

### I1 — Core Marketing Ops (Remote)
```
("Marketing Operations" OR "Marketing Program Manager" OR "Program Manager, Marketing Operations")
```

### I2 — GTM / Demand / Campaign Ops (Remote)
```
("GTM Operations" OR "Go-To-Market Operations" OR "Demand Operations" OR "Campaign Operations")
```

### I3 — Creative & AI Ops (Remote)
```
("Creative Operations" OR "AI Operations" OR "Marketing AI Operations" OR "AI Marketing Operations")
```

### I4 — Leadership & Martech (Remote)
```
(("Chief of Staff" AND Marketing) OR ("Business Operations" AND Marketing) OR "Marketing Technology" OR "Marketing Technology Operations")
```

### I5 — Home metro combined
Same keyword string as L5; Where = your home metro; other filters as
I1–I4.

Setup: indeed.com (signed in) → What/Where → Find jobs → filters
(above) → "Get new jobs for this search by email" → Daily. Repeat per
alert. Manage at indeed.com/myalerts.

## Google Jobs (2 queries — no native alert)

Google Jobs has no saved-search email alert. Run these manually once
or twice a week, or have your agent run them on a schedule. Update the
`after:` date each run to (run date − 7 days), and replace the metro
and salary with yours.

### G1 — Core + GTM / Demand / Campaign
```
("Marketing Operations" OR "Program Manager" OR "GTM Operations" OR "Demand Operations" OR "Campaign Operations") jobs (remote OR "YOUR METRO") $160,000 after:YYYY-MM-DD
```

### G2 — Creative + AI + Leadership / Martech
```
("Creative Operations" OR "AI Operations" OR "Chief of Staff" OR "Business Operations" OR "Marketing Technology") jobs (remote OR "YOUR METRO") $160,000 after:YYYY-MM-DD
```

## Agent-run fallback queries (no account needed)

```
("Marketing Operations Manager" OR "Senior Marketing Operations Manager" OR "Director, Marketing Operations" OR "GTM Operations" OR "Demand Operations" OR "Campaign Operations") remote jobs posted in the last week
("Creative Operations Manager" OR "AI Operations" OR "Marketing AI Operations" OR "Chief of Staff" Marketing OR "Business Operations" Marketing OR "Marketing Technology Operations") remote jobs posted in the last week
site:boards.greenhouse.io ("Marketing Operations" OR "Program Manager" OR "GTM Operations" OR "Creative Operations" OR "AI Operations") remote
site:jobs.ashbyhq.com ("Marketing Operations" OR "Program Manager" OR "GTM Operations" OR "Creative Operations" OR "AI Operations") remote
(site:jobs.lever.co OR site:*.myworkdayjobs.com) ("Marketing Operations" OR "GTM Operations" OR "Creative Operations" OR "Program Manager") remote
```

## Notes

- **Alerts are a net, not a filter.** Every hit is triaged against
  `../docs/sourcing-rules.md` before presentation: pay, location,
  freshness (employer's date governs), 95% standard, pass lanes.
- **Dedupe against the full catalog + seen list** before presenting —
  by company+title and job ID, not just catalog key. Already-applied,
  passed, or declined roles are never re-presented.
- **Salary-filter caveat:** floor filters only match postings that
  disclose pay. Many strong roles post no salary and would be hidden.
  If an alert looks thin, drop the salary filter and triage pay
  manually.
- **Verify live on the employer's own board** and capture the
  employer's apply link (never an aggregator URL) before adding.
- Never contact an employer/recruiter; never apply. Alerts surface;
  you decide.
