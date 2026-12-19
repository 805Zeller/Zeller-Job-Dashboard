# Job Fit Dashboard — spec

A private, server-backed Muse space holding every role you are tracking,
organized into three fit tiers. You approve roles; the courier sends them
to Resume Tailor; you apply yourself on the employer's site.

Build prompt: [`../prompts/02-build-job-dashboard.md`](../prompts/02-build-job-dashboard.md).

## Fit tiers

- **Excellent** (green) — core remit maps near-verbatim to your work, pay /
  location / freshness rules pass, no hard requirement you lack.
- **Good** (yellow) — strong overlap with one flagged exception or gap
  (pay band, location eligibility, a preferred-not-required skill, level).
- **Tangential** (red) — adjacent remit or a real domain/hard-requirement
  gap. Roles you send directly, or apply to yourself, are added at an
  honest tier with every exception flagged plainly — never silently
  upgraded.

Classify by **remit and hard requirements, not title**: the same title can
be an excellent fit at one company and a pass at another.

## Job record

Every card carries:

| Field | Meaning |
|---|---|
| `key` | Unique kebab-case slug, e.g. `example-co-marketing-operations-manager`. Verify character-for-character before any mutation; slug rules are inconsistent about `&`/`and`, so never guess a key. |
| `fit` | `excellent` \| `good` \| `tangential` |
| `title`, `company` | As posted by the employer. |
| `loc` | Location string. |
| `work` | Remote / Hybrid / On-site (+ days/hub detail when stated). |
| `pay` | Display string, e.g. `$180,000–$220,000 + equity + bonus`. |
| `payNote` | Caveats: "estimate only", "OTE not base", band source, etc. |
| `posted` | Employer posting date string. |
| `tags` | Up to ~12 short tags. |
| `why` | Why it fits your background, in remit terms. |
| `gap` | The honest gap / flags. Never blank-wash a hard requirement. |
| `src` | Where it was found (employer board, alert, sweep, sent by you). |
| `url` | **Employer's own apply link** wherever one exists — never an aggregator/mirror link. Aggregator-only roles are flagged as such. |

## Statuses and tabs

- **Board** — three fit columns, search, work-type filter, sort by pay,
  shortlist stars, per-card approve + "copy to Resume Tailor".
- **Approved pipeline** — Approved → Sending → Sent → Tailored. Tailored
  cards link to their Resume Tailor version (`?tailoredId=<id>`).
- **Applied** — jobs you applied to yourself (status `external`, "Applied
  by you"). Never queued for the courier; no tailoring unless you ask.
  Self-submitted applications you add after the fact go here directly.
- **Passed** — dismissed roles, restorable with one tap. Passing never
  deletes a tailored version.
- **Shortlist** — starred roles.
- **Empty states** — an empty tab/filter shows a card naming the view,
  stating it holds zero items, giving the other views' counts, and linking
  to them. The header shows the last-updated date, refreshed on every
  change.

## Published actions

| Action | Args | Notes |
|---|---|---|
| `approveJob` | `{ job: {…full record…} }` | Queues for the courier; stores a snapshot. Re-approving a sent job re-queues it. |
| `getState` | — | Approvals (with send status + `tailoredVersionId`), shortlisted keys, dismissed keys. Read live state before trusting any count. |
| `listUnsentApprovals` | — | Courier queue. Excludes `external` (already applied). |
| `markJobSending` | `{ jobKey }` | Courier step. |
| `markJobSent` | `{ jobKey }` | Records send time. |
| `markJobTailored` | `{ jobKey, tailoredVersionId }` | Always pass the version id so the card links to it. |
| `setTailoredVersion` | `{ jobKey, tailoredVersionId }` | Backfill/reattach a version link without changing status. |
| `markAppliedExternally` | `{ job: {…full record…}, appliedAt }` | **Full job object, never `jobKey` alone.** `appliedAt` is a UTC ISO timestamp. Removes any dismissal; never courier-queued. May clear the tailored link — check and reattach with `setTailoredVersion`. |
| `dismissJob` | `{ jobKey }` | Pass. Clears approval. Does **not** validate the key against the catalog — verify the exact key first or you will create phantom dismissals while the count looks right. |
| `restoreJob` | `{ jobKey }` | Undo a pass (also cleans up phantom dismissals). |
| `unapproveJob` | `{ jobKey }` | Back to the unapplied board. |
| `toggleShortlist` | `{ jobKey }` | Star/unstar. |

There is deliberately **no `addJob` action**: catalog adds go through the
space builder, which verifies total count, no duplicate keys, and apply
URLs byte-for-byte before reporting success.

## Adding roles (workflow)

1. Discover via employer boards, alerts, sweeps, aggregators, or links you
   send. Aggregators are discovery only.
2. **Verify live on the employer's own board** and capture the employer's
   apply link. Mirror deadlines/status are unconfirmed until the employer
   posting says so.
3. **Dedupe** against the whole catalog by key *and* normalized
   company+title (and employer job ID where available). Same requisition
   via a different staffing firm: flag it and ask — do not add a second
   card silently. A role you say is not the same as an existing card gets
   its own card; a true duplicate (same employer job ID) is held back.
4. Classify fit honestly; flag every rule exception on the card.
5. Present for your add/pass decision (sweeps) or add + approve (roles you
   sent directly, unless you say otherwise). "Add to board" = add +
   approve for the courier, not tailor-now, unless you ask.
6. Sync the optional sheet (append row) and read it back.

## Mutation safety

See `skills/job-dashboard-safe-mutations/SKILL.md`: verify keys before
dismissing, full-object Applied marks, check for an existing application
confirmation before tailoring, changed-cell sheet sync, and read-back
verification before reporting any count.
