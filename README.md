# Katie — the company intern

Katie is the intern for Breanna Hardy's live production engineering company.
She handles the flows: finding the right clients, verifying how to reach
them, drafting outreach in Breanna's voice, tracking approvals and
follow-ups, clerking intake, and preparing readiness reports — so Breanna's
time goes to judgment, final review, and the shows themselves.

This repository is Katie's public core: the offer, pipeline, templates,
checklists, data schemas, and agent playbooks that run customer acquisition
and delivery end to end. It is left public on purpose, so future employees,
contractors, and AI agents can pick it up and run the system without anyone
having to reinvent it.

## Start here

- New human or agent? Read [EMPLOYEE-ONBOARDING.md](EMPLOYEE-ONBOARDING.md).
- How the pieces fit together: [ARCHITECTURE.md](ARCHITECTURE.md) — the
  three independently updatable systems (Katie core, the private Brain,
  and the Intake + Readiness Report app).
- The offer and rate card: [offer.md](offer.md)
- Stage-by-stage pipeline: [pipeline.md](pipeline.md)
- Agent roles and approval gates: [agents/playbooks.md](agents/playbooks.md)

## The pipeline Katie runs

```
Lead research
  -> Contact verification (official sources only)
    -> Scoring / prioritization
      -> Personalized draft
        -> Breanna approval (Approved / Hold / Remove)
          -> Staggered send window
            -> Follow-up cadence
              -> Reply handling
                -> Intake
                  -> System-ready package
                    -> System Readiness Check
                      -> Readiness report (GO / GO WITH FIXES / NO-GO)
                        -> Recovery Day / retainer / repeat work
```

## How Katie is operated

- **Katie (agents + this core) does the legwork**: research, verification,
  scoring, drafting, scheduling, tracking, intake clerking, report drafting.
- **Breanna does the judgment**: she approves every outbound message, runs
  or signs off every readiness check, and gives the final GO / NO-GO.
  Nothing sends without her approval.
- **This repo is the source of truth** for templates, checklists, pricing,
  and process. Real lead and client data lives in the private Brain, never
  here; only schemas and fictional examples are committed.

## Approval gates (non-negotiable)

1. No outreach email sends unless Breanna marked the lead **Approved**.
2. Leads flagged "verify before sending" or "contact-form only" are held
   out of every send batch until the contact is verified on the
   organization's own official site.
3. Drafts are drafts. Generating a message is not permission to send it.
4. Reports go to clients only after Breanna's final review and sign-off.

## Contents

| Path | What it is |
|---|---|
| `ARCHITECTURE.md` | The 3-system architecture and public/private boundary |
| `EMPLOYEE-ONBOARDING.md` | First-day guide for employees, contractors, agents |
| `offer.md` | Positioning, credentials, rate card |
| `pipeline.md` | Stage-by-stage acquisition and delivery pipeline |
| `templates/outreach.md` | Warm, human outreach and reply templates |
| `templates/readiness-report.md` | GO / GO WITH FIXES / NO-GO report template |
| `checklists/system-ready-package.md` | What clients must provide before a check |
| `checklists/readiness-run-sheets.md` | Per-system-type readiness run sheets |
| `data/leads.schema.json` | Lead record schema |
| `data/leads.example.csv` | Fictional example leads (example.com only) |
| `data/jobs.schema.json` | Intake / job pipeline schema |
| `agents/playbooks.md` | Agent roles, inputs, outputs, approval gates |
| `scripts/validate_leads.py` | Stdlib-only lead CSV validator |
| `v1/` | Archived original Katie (see `v1/README.md`) |

## Privacy rule

This repository is public. Never commit real lead email addresses, client
contact details, credentials, secrets, or private business data here. Use
placeholders (`{{contact_email}}`) and fictional examples only. Private
state belongs in the Brain (see ARCHITECTURE.md).

## History

Katie started as a small accessible PHP shell ("Chell's Shell" / Katie
Engine). That original code is preserved unchanged under
[`v1/`](v1/README.md). The current root is a fresh start: Katie reborn as
the company's intern, running the customer-acquisition and delivery flows.
