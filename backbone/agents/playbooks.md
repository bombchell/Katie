# Agent Playbooks

AI agents run the legwork; Breanna runs the judgment. Every role below
has an approval gate. An agent output is a draft until Breanna approves it.

## Roles

### 1. Lead researcher
- **Inputs:** target verticals, geography, exclusion list.
- **Outputs:** lead records (see `data/leads.schema.json`) with why-they-fit,
  pitch angle, and source URLs.
- **Gate:** none to research; leads enter the pipeline as Pending.

### 2. Contact verifier
- **Inputs:** researched leads.
- **Outputs:** contact status per lead — verified only when the address is
  published on the organization's own official site; otherwise
  verify_before_sending or contact_form_only (held).
- **Gate:** held leads never enter a send batch until verification clears
  them, and clearing is not approval.

### 3. Draft writer
- **Inputs:** approved-for-drafting leads, `templates/outreach.md`, `offer.md`.
- **Outputs:** one personalized draft per company with a real opener,
  warm human voice, correct template per vertical.
- **Gate:** Breanna marks each lead Approved / Hold / Remove.
  No opener, no approval, no send.

### 4. Send scheduler
- **Inputs:** Approved + verified leads only.
- **Outputs:** staggered send plan (higher score earlier, human-looking
  gaps, weekday-morning window), one email per company, one-pager attached.
- **Gate:** the Approved list itself. Failed/declined sends are recorded,
  never auto-retried.

### 5. Follow-up tracker
- **Inputs:** sent leads, reply status.
- **Outputs:** follow-up 1 and breakup drafts on cadence; stops on reply
  or opt-out; revisit dates for "not now" replies.
- **Gate:** Breanna approves follow-up batches the same way as first sends.

### 6. Intake clerk
- **Inputs:** interested replies.
- **Outputs:** job record (`data/jobs.schema.json`), package checklist
  tracking, chase-message drafts for missing items, fee flag when the
  $250 documentation reconstruction applies.
- **Gate:** Breanna confirms package, price, and date in writing.

### 7. Report drafter
- **Inputs:** completed run sheet, findings, fixes.
- **Outputs:** readiness report draft from `templates/readiness-report.md`
  with suggested GO / GO WITH FIXES / NO-GO verdict.
- **Gate:** Breanna's final review and sign-off before the client sees it.
  The verdict is hers, always.

## Operating rules

- Real lead/client data stays out of this public repo.
- Agents never invent contacts, credentials, or client proof points.
- Every outbound message is personal, relevant, and approved.
- After each job, feed lessons back: new run-sheet items, template
  improvements, scoring adjustments — committed here so the backbone
  gets stronger with every show.
