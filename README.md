# Muse Job Dashboard — Starter Kit

Dashboard for jobs organized by fit criteria.

A sanitized, reusable blueprint for a personal, AI-assisted job search built
with [Muse](https://muse.ai): a **Job Fit Dashboard** space plus the
recurring **sourcing sweeps** and daily **courier** that feed it.

This repo contains **no one's resume, job history, application record, email,
or personal data**. It is the system design — prompts, specs, rules, schedule
templates, and helper scripts — with placeholders you fill in with your own
background. The space itself is a Muse-hosted app tied to your own account,
so a `git pull` cannot clone someone else's running copy; instead, you hand
this folder to your own Muse and it recreates the system for you.

## Companion repo

The dashboard's courier sends approved jobs to **Resume Tailor**, which
rewrites your resume per posting and links each tailored version back on
its card:

**https://github.com/805Zeller/Zeller-Muse-Resume-Tailor**

Clone both for the full system. Build Resume Tailor first (or at least
before enabling the courier schedule).

## What you get

| Piece | What it does |
|---|---|
| **Job Fit Dashboard** | Three fit columns (Excellent / Good / Tangential), approve-to-tailor queue, Applied and Passed tabs, shortlist, employer apply links on every card. |
| **Courier** | Once a day, sends each approved job to Resume Tailor and links the tailored version back on the dashboard. |
| **Watchlist check** | Every 72 hours, checks the next third of a target-company list for new postings. |
| **ATS sweep** | Mon/Thu/Sun mornings, sweeps Greenhouse + Ashby boards (`scripts/ats_sweep.py`) and triages title matches. |
| **Job-board sweep** | Mon/Thu/Sun mornings, checks Monster, ZipRecruiter, and CareerBuilder. |
| **Job alerts** | Tuned LinkedIn/Indeed saved-search definitions you create in your own accounts. |
| **Sheet sync (optional)** | Mirrors the dashboard to a Google Sheet, changed cells only. |

The sweeps only ever *present* verified roles for your add/pass decision.
Nothing in this system applies to jobs or contacts employers for you.

## Quickstart

1. **Clone both repos**

   ```bash
   git clone https://github.com/805Zeller/Zeller-Job-Dashboard.git
   git clone https://github.com/805Zeller/Zeller-Muse-Resume-Tailor.git
   cd Zeller-Job-Dashboard
   ```

2. **Give the folders to your Muse.** Open Muse, point it at this folder
   (and the Resume Tailor folder), and say something like:

   > Read `README.md` and `docs/architecture.md` in this repo and set up
   > the job-search system for me, step by step. Ask me for anything you
   > need.

3. **Fill in your profile.** Copy `config/profile.example.yaml` to
   `config/profile.yaml` (gitignored) and replace every placeholder: target
   titles/lanes, pay floor, home metro, remote/hybrid rules, freshness
   window, pass lanes, timezone, and schedule times. This one file drives
   the sourcing rules in `docs/sourcing-rules.md`.

4. **Build the two spaces.** Resume Tailor first, using the companion
   repo's build prompt; then the dashboard with
   [`prompts/02-build-job-dashboard.md`](prompts/02-build-job-dashboard.md),
   following [`docs/job-dashboard.md`](docs/job-dashboard.md). Upload your
   own resume to Resume Tailor so it can seed your base resume — it stays
   in your account and is never committed.

5. **Connect accounts (optional but recommended).**
   - **Gmail** — lets Muse catch application confirmations and rejections
     so the board stays accurate and nothing gets tailored twice.
   - **Google Sheets** — if you want the spreadsheet mirror
     (`docs/google-sheet-sync.md`).
   - **LinkedIn / Indeed** — create the saved-search alerts in
     `data/job-alert-definitions.md` in your own signed-in browser; Muse
     cannot create alerts inside your accounts for you.

6. **Create the schedules.** Hand Muse the templates in `schedules/` one
   at a time (or use
   [`prompts/03-create-schedules.md`](prompts/03-create-schedules.md)) and
   confirm each cadence/timezone from your profile: courier (daily),
   watchlist (every 72h, rotating thirds), ATS sweep and job-board sweep
   (Mon/Thu/Sun mornings).

7. **Seed the board.** Ask Muse to source a first batch of roles using
   `docs/sourcing-rules.md`, or send it job links yourself. Approve the
   ones you like; the courier tailors them; you apply on the employer's
   own site.

## Repo map

- `config/` — your profile template + ATS board config for the sweep
  script.
- `docs/` — architecture, dashboard spec, sourcing rules, sweeps, safety,
  sheet sync.
- `prompts/` — copy-paste build prompts for the dashboard and the
  schedules.
- `schedules/` — the four recurring-job templates, generalized.
- `data/` — example target-company list (102 public companies, no
  annotations), job-alert definitions, empty catalog/seen-list examples.
- `scripts/` — `ats_sweep.py` (config-driven Greenhouse/Ashby sweep with
  dedupe). The DOCX builder lives in the
  [Resume Tailor repo](https://github.com/805Zeller/Zeller-Muse-Resume-Tailor).
- `skills/` — reusable Muse skill templates for safe dashboard
  mutations, scan dedupe, and employer apply links.

## Safety rules baked in

- Never auto-apply; never contact an employer or recruiter.
- Only roles **you** approve get tailored.
- Every role is verified live on the employer's own board, and every card
  links the employer's own apply page where one exists.
- Sweeps message you only when a verified Excellent/Good fit is found;
  otherwise they log silently. They never add roles on their own.
- Personal data (resume, catalog, seen lists, logs, sheet IDs, credentials)
  is gitignored and must never be committed. See
  [`docs/safety-and-privacy.md`](docs/safety-and-privacy.md).

## License

MIT — see [`LICENSE`](LICENSE). Use it, fork it, adapt the rules to your own
search.
