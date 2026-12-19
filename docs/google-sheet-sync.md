# Google Sheet mirror (optional)

A spreadsheet mirror of the dashboard is handy for sorting, filtering,
and sharing a read-only view with a coach or friend. It is optional, and
it is **not** the source of truth.

## Shape

One tab (e.g. "All Jobs"), frozen header + filter, one row per role:

`Fit | Title | Company | Location | Work type | Pay | Pay note | Posted |
Why it fits | Gap | Apply link | Status | Tailored version`

Statuses mirror the board: `Unapplied`, `Applied`, `Passed` (plus your
own conventions if you add them).

## Sync rules (the important part)

- **Changed cells only. Never full-overwrite the sheet from the
  catalog.** The sheet will accumulate sheet-only data (rows for
  applications you submitted yourself, corrected apply links, notes,
  filenames) that a full refresh would silently destroy.
- **Verify the row before writing**: find it by searching company +
  title, confirm both match, then update only the changed cells and read
  them back. Row numbers drift as roles are added; never trust a
  remembered row number without checking.
- **Append new roles** at the next empty row and read the row back.
- Company-name matching: strip " — Team" suffixes when matching catalog
  companies to sheet companies, or near-identical names will miss.
- Keep the sheet ID/URL in your local config or memory, **never in the
  repo**.

## "Tailored means Applied" (optional convention)

One useful convention: when a tailored resume is created for a role,
flip its **sheet** row to `Applied` with the version id — it keeps the
sheet tidy as a "worked" list. This is **sheet-only**: do not flip the
dashboard card to Applied for tailoring alone, because the dashboard's
external-Applied mark can clear the tailored-version link and because
tailored ≠ submitted. Dashboard Applied is reserved for confirmed
applications you approve marking; after marking, check the tailored link
and reattach it if needed (`setTailoredVersion`).

Corollary: a sheet row marked Applied is **not proof of submission**.
Before tailoring or presenting a role as ready to apply, check your
mailbox for the employer's confirmation for that exact company + title.
