# Sourcing rules

The filter every candidate passes before it is presented or added. All
numbers come from your `config/profile.yaml`; the values below are the
starter defaults for a senior marketing-operations / program-management
search. Read this file before every sourcing run, and tune it from your
own applied-vs-passed history — that history is the training set.

## The remit test (most important)

Title does not discriminate. Judge the **core remit** and the **hard
requirements**:

- **In lane:** operating the marketing function — intake, workflows,
  campaign/creative operations, program management, operating rhythms,
  dashboards/reporting, budget/forecasting, vendor management,
  AI/automation initiatives in production.
- **Pass lanes** (down-weight or drop, even with a matching title) —
  defaults in `profile.yaml`, e.g. RevOps/sales-ops-weighted, growth /
  general business-ops, GTM readiness / field ops, martech systems
  engineering, sales-side strategy.
- **Hard-requirement gaps:** if the posting *requires* (not prefers) a
  platform depth, tool, domain, clearance, or people-leadership scope you
  lack, it is not a top-tier fit. "Preferred" items do not break fit.
- **95% standard** (the exception bar): the core remit maps near-verbatim
  to your demonstrated work and the gap contains no hard requirement you
  lack. Only 95%+ roles may break the location or age rules.

## Pay rule

- No base under your floor (default **$160k**) is surfaced, **unless** the
  role is fully remote or carries sizable stock equity/bonus.
- A stated range counts if it extends well above the floor.
- No posted pay: estimate from similar roles in your metro, include only
  if the estimate plausibly reaches the floor (or an exception applies),
  and **label it an estimate** on the card.
- Below-floor roles are added only at your direct request, rated honestly
  with the exception flagged.

## Location rule

- Remote (your country) is fine. Hybrid/hub on-site outside your home
  metro is out unless 95%+ fit.
- If eligibility geography is ambiguous ("SF Metro — Remote",
  "remote, hub-preferred"), flag it as unconfirmed rather than assuming
  you qualify.
- A posting that says it is not hiring in your state is a hard flag:
  surface it and let you decide; if added, flag it prominently.

## Freshness rule

- Nothing older or reposted more than your window (default **21 days** for
  sweeps, 14 days is a stricter variant) unless 95%+ fit.
- The **employer's own posting date governs**. An aggregator/mirror
  republication is not a re-list and does not reset the clock.
- Always verify the role is still open on the employer's own board —
  mirrors go stale and closed roles linger on aggregators.

## Verification and apply links

- Every presented/added role is verified live on the employer's own
  careers/ATS page, with the **employer's own apply link** on the card.
- Aggregator-only roles (no employer page found after checking the
  careers site and ATS board) are labeled aggregator-only, with the
  sources checked named.
- Deadlines from mirrors are unconfirmed until the employer posting
  states them.
- Unnamed-client marketplace/recruiter roles are surfaced as a flagged
  option in sourcing, never added silently; roles you send directly are
  added with the flag.

## Dedupe and never-re-present

- Dedupe against **all** tracked roles (any status) by key, normalized
  company+title, and employer job ID — not just the unapplied board.
- Never re-present roles already added, applied to, passed/dismissed, or
  previously presented and declined. Keep a seen list
  (`data/seen.example.json` shape) and record every presentation, pass,
  and drop in the same run.
- A passed role does not blacklist the company: genuinely *new* postings
  at that company are in scope.
- "Dismissed" is not the same as "never applied": applied-then-rejected
  roles teach a different lesson than never-applied passes. Do not infer
  "would never apply to this lane" from a rejection alone.

## Presentation contract

Sourcing presents; you decide. Each candidate is shown with: fit rating,
title, company, location/work type, pay (stated or estimate, labeled),
posted date, employer apply link, why it fits (remit terms), and the
honest gap/flags. Report thin results honestly — closest drops with
their numbers, no padding to hit a requested count — and let you choose
which rule relaxes (freshness window, fit tier, pay floor) or when to
stop. One-off relaxations apply to that search only unless you say they
are standing changes.

## Roles you send yourself

Links you send, roles you save, and applications you submit yourself may
break the pay/location/age filters: add them at an honest tier with each
exception flagged. Self-submitted applications are recorded as Applied
with **no tailoring**. If you say a role is not the same as one already
tracked, add it as its own card; a true duplicate (same employer job ID)
is still held back and explained.
