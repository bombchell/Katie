# Employee onboarding — your first day with Katie

Welcome. Katie is the company's intern: she handles the flows so the humans
can do judgment work. This repo is her public core, and everything you need
to learn the system is here. You do not need private access to get started.

## What the company does

Breanna Hardy is a live production engineer. She makes live systems ready
before the audience arrives — streamer on one side of the camera,
commissioning engineer on the other. Clients are creator agencies, podcast
studios, conventions and live events, esports productions, and AV
integrators who need systems checked, fixed, and signed off before showtime.

Read [offer.md](offer.md) for positioning, credentials, and the rate card.

## The three systems (read ARCHITECTURE.md)

1. **Katie** (this repo, public) — the intern's core: process, templates,
   checklists, schemas, playbooks.
2. **The Brain** (private, starvingstreamers.com) — real data, credentials,
   scheduling, sending. You only get access when your role requires it.
3. **Intake + Readiness Report app** — delivery: intake, package
   checklists, run sheets, GO / NO-GO reports.

## First-day path

1. Read `README.md`, then `ARCHITECTURE.md`.
2. Read `offer.md` until you can explain the System Readiness Check, the
   Recovery Day, and the documentation-reconstruction fee in your own words.
3. Walk `pipeline.md` stage by stage. For each stage, note: input, output,
   who approves, what "done" means.
4. Read `agents/playbooks.md`. Whether you are a human or an AI agent,
   these are the roles and the approval gates you will work inside.
5. Skim `templates/outreach.md` for voice: warm, human, personal. We lead
   with systems Breanna has worked on (Google, PayPal, UC San Diego), spell
   out Certified Technology Specialist, and never hype acronyms at creators.
6. Skim `checklists/` so you know what a client must provide before a check
   and what gets tested during one.
7. Look at `data/leads.schema.json` and `data/leads.example.csv`, then run
   the validator on the example:

   ```
   python3 scripts/validate_leads.py data/leads.example.csv
   ```

8. Read `v1/README.md` for where Katie came from. The archive is history,
   not current process — do not build on it.

## Rules that never bend

- **Nothing sends in Breanna's name without her approval.** Drafts wait.
- **Unverified contacts are held.** "Verify before sending" and
  "contact-form only" leads never enter a send batch until the contact is
  confirmed on the organization's own official site.
- **No private data in this repo.** No real emails, client details,
  credentials, or secrets — ever. Placeholders and fictional examples only.
- **Readiness language:** a live system is either ready and working, or it
  fails catastrophically in front of an audience. We sell readiness, not
  rescue. Never call the package a "rescue kit."
- **Accuracy about Breanna:** 5× TwitchCon attendee (not Twitch staff),
  Certified Technology Specialist spelled out for creator audiences, mobile
  IRL described as bonded-cellular encoder → ingest server → platform.

## How changes happen

- Process, template, checklist, or pricing change: branch + pull request,
  Breanna reviews before merge.
- Learned something from real client work? Write it up generically — no
  client names or contact details — and propose it as a Katie improvement.
- Schema changes bump the version in `data/` and note what the Brain must
  migrate.

## Your first task

Pick one pipeline stage and shadow it end to end with fictional example
data: research a made-up lead, verify nothing (it's fictional), draft from
the template, and mark it Pending approval. If you can explain where the
approval gate sits and why, you're ready for supervised real work.
