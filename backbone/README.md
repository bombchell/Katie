# Customer Acquisition Backbone

The operating system for Breanna Hardy's live production engineering business:
finding the right clients, earning their trust before a show is on the line,
and turning every job into a system that is ready before the audience arrives.

This folder is the backbone. It holds the offer, the pipeline, the templates,
the checklists, the data schemas, and the agent playbooks that run customer
acquisition end to end — with a human approval gate at every point where
something leaves the building in Breanna's name.

## The pipeline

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

## How it is operated

- **AI agents do the legwork**: research, verification, scoring, drafting,
  scheduling, tracking, intake clerking, and report drafting.
  See `agents/playbooks.md`.
- **Breanna does the judgment**: she approves every outbound message,
  runs or signs off every readiness check, and gives the final
  GO / NO-GO. Nothing sends without her approval.
- **This repo is the source of truth** for templates, checklists, pricing,
  and process. Real lead and client data lives outside this public repo;
  only schemas and fictional examples are committed here.

## Approval gates (non-negotiable)

1. No outreach email sends unless Breanna marked the lead **Approved**.
2. Leads flagged "verify before sending" or "contact-form only" are held
   out of every send batch until the contact is verified on the
   organization's own official site.
3. Drafts are drafts. An agent generating a message is not permission
   to send it.
4. Reports go to clients only after Breanna's final review and sign-off.

## Contents

| Path | What it is |
|---|---|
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

## Privacy rule

This repository is public. Never commit real lead email addresses, client
contact details, credentials, or private business data here. Use
placeholders (`{{contact_email}}`) and fictional examples only.
