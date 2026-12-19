# Safety and privacy

This system handles your resume, your application pipeline, and (if you
connect them) your mailbox and spreadsheets. Treat all of it as private.

## Hard rules

- **Never auto-apply.** The agent sources, classifies, tailors, and
  presents. You submit every application yourself, on the employer's site.
- **Never contact employers or recruiters** — no messages, emails, or
  form submissions on your behalf without a specific, moment-level
  instruction from you.
- **Only approved roles get tailored.** Approval is your click on the
  board or your explicit instruction in chat.
- **Never invent resume content.** Tailoring reorders and rewords what
  your base resume supports; unsupported requirements become gap notes.
- **No credentials in the repo or chat.** Use your platform's secure
  connection/vault flows for logins and API keys. Never commit `.env`
  files, tokens, passwords, or one-time codes; never paste them into
  prompts, issues, or schedule definitions.

## What must never be committed

`.gitignore` covers these by default — keep it that way, and check
`git status` before every commit:

- Your resume in any format, and every tailored version.
- `config/profile.yaml` (your filled-in profile) and any `*.local.*` file.
- Your real catalog export, seen lists, sweep logs/reports, rotation
  pointer, and application records.
- Google Sheet IDs/URLs, account IDs, chat IDs, device IDs.
- Email content, confirmation/rejection records, calendar data.
- Secrets of any kind (keys, tokens, passwords, session cookies).

Before publishing a fork, grep the tree for your name, email domains,
phone, address, employers, and sheet/account IDs, and confirm zero hits
outside intentional placeholders. Remember git history: removing a file
in a later commit does not unpublish it.

## Sharing this kit

The kit is designed to be shared **sanitized**: specs, prompts, rules,
templates, and scripts with placeholders. If you adapt it with your own
examples, use fictional companies/roles (like `Example Co` in the dashboard repo's `data/` examples)
rather than your real pipeline. A public repo should reveal your
*system*, never your *search*.

## Account connections

- Connect Gmail/Sheets only through the platform's official connector
  flow, and scope what you grant.
- Saved-search alerts (LinkedIn/Indeed) are created by you, signed in as
  yourself; the agent should not need your passwords to run the sweeps.
- If a site blocks automated reads, stop and log it — do not route around
  bot checks, rate limits, or login walls for job sourcing.

## Data accuracy

- Verify before presenting: live posting, employer apply link, employer
  posting date, pay as stated (estimates labeled).
- Read live state before reporting counts; verify mutations by reading
  back. A count that "looks right" is not verification.
- Surface ambiguity honestly (location eligibility, unnamed clients,
  unconfirmed deadlines) instead of smoothing it over.
