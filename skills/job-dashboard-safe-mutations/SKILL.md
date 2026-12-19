# Mutate the Job Fit Dashboard safely

Use whenever changing dashboard state (approve, dismiss, restore, mark
Applied, attach a tailored version) or syncing the optional sheet.

## Check for an application already submitted before you tailor

- List the approved jobs waiting to be tailored before a courier run or
  a manual tailoring batch.
- Search the connected mailbox for an application confirmation for each
  queued job, using its company and exact title.
- Read each matching confirmation and match it on the employer job ID
  when one is shown, otherwise on company and exact title together.
- Treat a confirmation for the same company under a different title as
  a different role, never as a match.
- Treat a sheet row marked Applied as no proof of submission, because a
  tailored version alone may flip that cell.
- Hold a job with a confirmed application out of tailoring and report
  it as already applied, with the confirmation time.
- Offer the Applied cleanup as the one decision instead of marking it
  Applied silently.
- Search again right before you present a tailored list, because an
  application can land while tailoring runs.
- Split the presented list into ready to apply and already applied, and
  never present an already applied job as ready to apply with.
- Label a confirmation you cannot tie to the exact title or job ID as
  unconfirmed and keep that job in the queue.
- Still hand over the resume when the user asks for that exact role by
  name, and note the confirmed application beside it.

## Verify the catalog key before you dismiss

- Read the current catalog list before any dismiss batch.
- Match each `jobKey` character for character against the catalog list.
- Never guess a slug from the company and title — sluggers are
  inconsistent about `&` vs `and`.
- Call `dismissJob` with the verified key only. `dismissJob` does not
  validate keys, so a wrong key creates a phantom dismissal while the
  dismissed count still looks right.
- Read the dismissed list back after the batch and compare it with the
  catalog. Clean phantoms with `restoreJob`.

## Mark Applied with the full job object

- Read the full job object for the role before you mark it.
- Call `markAppliedExternally` with the full job object and
  `appliedAt` (UTC ISO timestamp).
- Never pass `jobKey` alone to `markAppliedExternally`.
- Check the tailored version link after the call and reattach it with
  `setTailoredVersion` if the call cleared it.

## Sync the sheet without losing sheet-only data

- Search the sheet by company and title to find the row; verify both
  before writing. Never trust a remembered row number.
- Update only the changed cells for that row; append new roles at the
  next empty row and read them back.
- Never run a full overwrite of the sheet from the catalog.
- Keep "tailored means Applied" on the sheet only. Flip the dashboard
  to Applied only for a confirmed application the user has approved
  marking.

## Verify the result before you report

- Re-read the catalog/state and the sheet rows you changed.
- Report a count only after the read-back matches the intended change.
- Name any key or row you could not verify and leave that job
  unchanged.
