# Prompt: build the Job Fit Dashboard

Give this to your Muse (with `docs/job-dashboard.md`,
`docs/sourcing-rules.md`, and your `config/profile.yaml` in context).
Build Resume Tailor first so tailored links have somewhere to point.

---

Build me a private, server-backed space called **Job Fit Dashboard**
(slug `job-fit-dashboard-live`) for tracking job roles by fit. Follow the
spec in `docs/job-dashboard.md` in this repo exactly. Key requirements:

- **Board** with three fit columns — Excellent (green), Good (yellow),
  Tangential (red) — plus search, work-type filter, sort by pay,
  shortlist stars, and per-card approve.
- Job record: `key` (unique kebab-case), `fit`, `title`, `company`,
  `loc`, `work`, `pay`, `payNote`, `posted`, `tags`, `why`, `gap`,
  `src`, `url` (employer's own apply link).
- **Approved pipeline**: Approved → Sending → Sent → Tailored. Tailored
  cards show a "Tailored resume" link into the Resume Tailor space with
  `?tailoredId=<id>`, built from the address this space is actually
  served under (preserve any app-shell prefix; never hardcode a
  root-relative sibling path). One shared helper generates every such
  link.
- **Applied tab** for jobs I applied to myself (status `external`),
  **Passed tab** for dismissed roles (restorable with one tap; passing
  never deletes a tailored version), **Shortlist** for starred roles.
- **Empty states**: an empty tab/filter shows a card naming the view,
  stating zero items, giving the other views' counts, and linking to
  them. Header shows a last-updated date refreshed on every change.
- Publish these actions: `approveJob {job}`, `getState`,
  `listUnsentApprovals` (excludes external/applied),
  `markJobSending {jobKey}`, `markJobSent {jobKey}`,
  `markJobTailored {jobKey, tailoredVersionId}`,
  `setTailoredVersion {jobKey, tailoredVersionId}`,
  `markAppliedExternally {job, appliedAt}` (full job object + UTC
  timestamp), `dismissJob {jobKey}`, `restoreJob {jobKey}`,
  `unapproveJob {jobKey}`, `toggleShortlist {jobKey}`.
- **No `addJob` action**: catalog adds go through you (the builder),
  verifying total count, no duplicate keys, and apply URLs byte-for-byte
  before reporting success.
- Start with an empty catalog. I will send you roles and sourcing
  requests; classify fit by remit and hard requirements using
  `docs/sourcing-rules.md` and my profile, flag every exception on the
  card, and never approve, apply, or contact anyone on your own.

After building, add one fictional example role so I can test approve →
courier → tailored link end to end, then remove it.
