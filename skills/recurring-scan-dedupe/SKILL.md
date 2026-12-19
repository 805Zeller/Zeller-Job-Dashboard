# Dedupe recurring scans

Use for any recurring sweep/scan that reports only new finds (job
sweeps, watchlist checks, listing scans).

## Check newness against two records

- Read the scan seen list / watermark before you call any candidate
  new.
- Search memory/notes for each candidate identifier, and again for its
  title with its company/location, before you call it new.
- Treat absence from the seen list as unproven, never as proof that a
  candidate is new.
- Drop a candidate that was already presented to the user, even when it
  was mentioned in text without a card and never entered the seen list.
- Drop a candidate the user passed on or asked for no further nudges
  on, and do not present it again as a reminder or last chance unless
  the user asks.

## Match relists, not only identifiers

- Compare company, title, location, pay, and employer job ID alongside
  the listing identifier, because a relist can carry a new identifier
  for the same role.
- Treat a close match on those fields as the same role until the
  employer posting shows a real difference, and say what matched when
  you drop it in the scan log.
- Keep a genuinely different role at the same company in play when its
  title, team, or job ID clearly differ. The same requisition arriving
  through a different staffing firm is flagged and asked about, not
  added silently.

## Record every presentation and pass

- Add every candidate you present to the seen list in the same run,
  including one mentioned only in text, named as a close miss, or shown
  without a card.
- Record the identifier, company, title, location, date presented, and
  reason for the entry (presented, passed, dropped on criteria), plus
  the user decision when one is known.
- Add a passed candidate to the seen list when the user passes, even
  when an earlier run presented it and no scan is running at the time.
- Repair the seen list in the same run when a check finds a presented
  or passed candidate missing from it, so the next run does not repeat
  the miss.

## Re-check before delivery

- Repeat the seen-list and memory check at delivery when a worker
  report calls a candidate new, because the worker may have checked
  only one record.
- Present only the candidates that survive both checks, and send a
  prompt correction naming the withdrawn candidate when a repeat still
  reaches the user.
- Say nothing that run when every candidate turns out to be already
  shown or passed on, where the scan asks for new finds only.
