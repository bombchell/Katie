# Pipeline: Lead to Loyal Client

Every lead moves through these stages in order. A lead can be held or
removed at any stage; it can never skip the approval gate.

## Stage 1 — Lead research

- Target organizations that repeatedly feel stream/studio pain: creator
  agencies, talent groups, podcast studios/networks, esports and
  convention producers, live-event studios, AV integrators.
- Prefer repeat buyers (agencies, studios, producers) over individual
  creators and unreachable mega-celebrities.
- Record: name, type, location, why they fit, pitch angle, source URL.
  Schema: `data/leads.schema.json`.

## Stage 2 — Contact verification

- Contacts come from the organization's **own official site** first.
  A contact found only on a third-party directory is unverified.
- Each lead gets a contact status:
  - `verified` — published on the official site; emailable.
  - `verify_before_sending` — plausible but unconfirmed; **held**.
  - `contact_form_only` — no published email; **held**.
- Held leads stay out of every send batch until verification clears them.
  Clearing a contact is not approval to send — Breanna still approves.

## Stage 3 — Scoring

Score on paying potential: budget signals, repeat-show volume, how public
a failure would be, and how reachable the decision-maker is. Higher scores
send earlier in the window (Stage 6).

## Stage 4 — Personalized draft

- One draft per company, written from `templates/outreach.md`, with a
  genuinely personal opener (`{{personalized_opener}}`) referencing their
  shows, talent, studio, or event.
- Warm, human, personal to Breanna's background: streamer + commissioning
  engineer, systems at Google/PayPal/UC San Diego, readiness framing.
- Attach the one-pager when sending (kept outside this public repo).

## Stage 5 — Breanna approval

Breanna reviews each lead and marks it:

- **Approved** — may send in the next batch.
- **Hold** — not now; revisit later.
- **Remove** — never contact.
- **Pending** — not yet reviewed; does not send.

Nothing sends without an explicit Approved. If nothing is approved,
nothing sends, and the batch waits.

## Stage 6 — Staggered send window

- Send approved, verified leads one at a time at human-looking,
  staggered times — never a blast. Example window: weekday morning,
  roughly 8:40–9:10 AM Central, so mail lands fresh around normal
  morning meetings.
- Higher-paying-potential targets go first (before 9:00), lowest last.
- One email per company. No CC/BCC additions. Respect rate limits;
  a failed or declined send is recorded, not auto-retried.

## Stage 7 — Follow-up cadence

- Follow-up 1: a few business days after the first email, short and warm,
  adding one new useful thought (see templates).
- Follow-up 2 / breakup: about a week later; polite close that leaves
  the door open.
- Stop immediately on any reply, opt-out, or "not interested."

## Stage 8 — Reply handling

- Interested -> send the booking/intake request template; move to Stage 9.
- Question -> answer plainly, in Breanna's voice, with her approval.
- Not now -> thank them, note a revisit date, move to Hold.
- Wrong person -> ask who owns live production; update the lead.

## Stage 9 — Intake

Create a job record (`data/jobs.schema.json`): client, contact, system
type, show date/time + timezone, remote or on-site, package and price,
notes. Confirm the date in writing before work starts.

## Stage 10 — System-ready package

Request the package in `checklists/system-ready-package.md` before the
check day. If the basics aren't provided, the $250 documentation
reconstruction fee applies, once per system, and the package gets rebuilt
as part of the work.

## Stage 11 — System Readiness Check

Run the matching run sheet in `checklists/readiness-run-sheets.md`.
Every item is Pass / Fixed on site / Fail / N/A with notes. Anything
broken gets fixed that day where possible; what can't be fixed becomes
a finding with a severity.

## Stage 12 — Readiness report

Deliver `templates/readiness-report.md`: GO / GO WITH FIXES / NO-GO,
findings by severity (Show-stopper, Fix before show, Fix on Recovery Day,
Nice to have), what was fixed, what remains, and the recovery
recommendation. Breanna signs off personally.

## Stage 13 — Recovery, retainer, repeat

- Book the Recovery Day (within 30 days) to close the punch list.
- Offer recurring readiness: monthly checks before recurring shows,
  documentation/system-bible upkeep, training days.
- Every finished job feeds the backbone: new checklist items, new
  template lines, new proof points (with client permission).

## Guardrails

- Real lead/client data never enters this public repo.
- Agents draft and schedule; Breanna approves and signs off.
- Held/verify leads are never sent to "just to see."
- No purchased lists, no scraped personal emails, no spam tooling.
  Public business contacts, verified at the source, contacted once
  with a relevant, personal message — then followed up politely, twice.
