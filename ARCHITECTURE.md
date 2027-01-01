# Architecture — three systems, updated independently

The company runs on three systems. Each can be updated, fixed, or replaced
without rebuilding the other two, as long as the contracts between them
(schemas, templates, approval gates) stay stable.

## 1. Katie — the intern (this public repository)

Katie is the company's intern: she handles the flows. This repo is her
public core — everything needed to run customer acquisition and delivery
the same way every time:

- Offer, positioning, and rate card (`offer.md`)
- Acquisition + delivery pipeline (`pipeline.md`)
- Outreach, reply, and report templates (`templates/`)
- System-ready package checklist and readiness run sheets (`checklists/`)
- Data schemas for leads and jobs (`data/`)
- Agent playbooks with approval gates (`agents/playbooks.md`)
- Lead validation tooling (`scripts/`)

Why public: future employees, contractors, and AI agents read this core and
start working immediately, without Breanna having to reinvent or re-explain
the system. The core contains **no private data, no secrets, and no real
contacts** — placeholders and fictional examples only.

Katie changes when the *process* changes: new template, new checklist item,
new price, new pipeline stage. Process changes are reviewed like code
(branch + pull request) so the history of how the company operates is
preserved.

## 2. The Brain — private runtime (hosted on starvingstreamers.com)

The Brain is where the private, live state lives. It is hosted by Breanna
on starvingstreamers.com and is **not** in this repository.

The Brain holds:

- Real lead and client records (names, emails, notes, scores, statuses)
- Credentials and API keys for mail, calendar, and other services
- Scheduling state: send windows, follow-up timers, job calendar
- Sending machinery: actually delivering approved outreach and follow-ups
- Approval state: what Breanna marked Approved / Hold / Remove, and when
- Financial state: quotes, invoices, payments

Contract with Katie:

- The Brain **reads** Katie's core (templates, schemas, pipeline rules,
  rate card) and applies it to private data.
- The Brain **never publishes** private data back into Katie. If a process
  improvement is learned from real work, it is written up generically
  (no client names, no addresses) and proposed as a Katie change.
- Schema changes in Katie (`data/*.schema.json`) are versioned; the Brain
  migrates its stored records when it adopts a new schema version.
- Nothing leaves the Brain in Breanna's name without passing the approval
  gates in `agents/playbooks.md`.

> Hosting, DNS, and deployment of the Brain are handled separately by
> Breanna. This document defines the architecture and interface contract
> only.

## 3. Intake + Readiness Report app — delivery system

Once a client says yes, delivery runs in the Intake + Readiness Report app:

- Job intake (client, system type, show date/time, package price)
- System-ready package checklist with missing-item tracking and the
  documentation-reconstruction fee flag
- Per-system-type readiness run sheets (Pass / Fixed / Fail / N/A)
- Findings punch list with severity (show-stopper → nice to have)
- Client-ready GO / GO WITH FIXES / NO-GO report generation
- Agent draft queue (package chases, scheduling, recovery offers,
  invoices, follow-ups) — drafts only, Breanna approves before sending

Contract with the other systems:

- The app uses Katie's checklists, run sheets, report template, and rate
  card as its content source of truth.
- Job outcomes (verdict, findings, recovery booked, repeat work) feed back
  to the Brain so acquisition learns which clients and systems are worth
  pursuing.
- Client-identifying job data stays in the app/Brain, never in Katie.

## Data flow

```
                 ┌─────────────────────────────────────────────┐
                 │  KATIE (public core, this repo)             │
                 │  offer · pipeline · templates · checklists  │
                 │  schemas · playbooks · approval gates       │
                 └───────────────┬─────────────────────────────┘
                                 │ reads process + templates
                                 ▼
  Leads ──research/verify──►  ┌─────────────────────────────────┐
                              │  THE BRAIN (private,            │
  Breanna ──approves───────►  │  starvingstreamers.com)         │
                              │  real data · credentials ·      │
                              │  scheduling · sending · state   │
                              └───────┬───────────────▲─────────┘
                          approved    │               │ outcomes:
                          outreach    ▼               │ verdict, recovery,
                              ┌─────────────────┐     │ repeat work
                              │  Clients        │     │
                              └───────┬─────────┘     │
                              booked  ▼               │
                              ┌─────────────────────────────────┐
                              │  INTAKE + READINESS APP         │
                              │  intake · package · run sheets  │
                              │  findings · GO/NO-GO report     │
                              │  agent draft queue              │
                              └─────────────────────────────────┘
```

## Public vs private boundary

| Public (Katie) | Private (Brain / app) |
|---|---|
| Templates with placeholders | Filled-in messages to real people |
| Schemas and fictional examples | Real lead/client records |
| Rate card and offer | Quotes, invoices, payments |
| Checklists and run sheets | A specific client's system details |
| Playbooks and approval rules | Credentials, keys, sending state |
| Process improvements, anonymized | Anything naming a client or contact |

Rule of thumb: if it would embarrass us or expose someone if a stranger
read it, it does not go in Katie.

## Update and versioning rules

- **Katie**: change via branch + pull request. Template/pricing/process
  changes get Breanna's review before merge. Schema changes bump the
  schema version and note migration impact for the Brain.
- **Brain**: deploy independently; it pins the Katie core version it is
  running against and upgrades deliberately, not automatically.
- **Intake app**: deploy independently; checklist/report content changes
  flow from Katie, app code changes do not require Katie changes.
- Any system can be rebuilt from scratch as long as it honors the schemas,
  templates, and approval gates defined here.

## Approval gates (apply in every system)

1. Nothing sends in Breanna's name without her explicit approval.
2. Unverified or contact-form-only leads are held out of send batches.
3. Drafts are not sends; generated text waits for a human yes.
4. Client reports require Breanna's final review and sign-off.
5. Pricing exceptions and in-person commitments are Breanna's call alone.

## Onboarding

New employees, contractors, and agents start in
[EMPLOYEE-ONBOARDING.md](EMPLOYEE-ONBOARDING.md), which walks the first
day using only this public core — no private access required to learn the
system.
