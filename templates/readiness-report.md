# Readiness Report Template

Deliver after every System Readiness Check. Verdict is Breanna's call:
any open Show-stopper means NO-GO until fixed; open Fix-before-show
items mean GO WITH FIXES with named owners and deadlines.

---

# System Readiness Report — {{client}} / {{system}}

**Date:** {{date}} · **Show date:** {{show_date}} ({{timezone}})
**Engineer:** Breanna Hardy, Live Production Engineer
**Package:** {{package_name}}

## Verdict: {{GO | GO WITH FIXES | NO-GO}}

{{one_paragraph_summary_warm_and_plain}}

## What was checked

{{checked_items_from_run_sheet_with_pass_fixed_fail_na}}

## Findings

| # | Finding | Severity | Owner | Status |
|---|---|---|---|---|
| 1 | {{finding}} | Show-stopper / Fix before show / Fix on Recovery Day / Nice to have | {{owner}} | Open / Fixed / Scheduled |

Severity guide:

- **Show-stopper** — the show fails or cannot start. Fix before doors.
- **Fix before show** — show can run, but this will hurt. Fix first.
- **Fix on Recovery Day** — permanent fix scheduled within 30 days.
- **Nice to have** — polish; no show risk.

## Fixed during the check

{{fixes_applied_same_day}}

## Remaining work and recommendation

{{remaining_work}}
{{recovery_day_recommendation_if_any}}

## Documentation status

System-ready package: {{complete | reconstructed | still_missing_items}}
{{documentation_notes}}

## Sign-off

Checked and signed off by Breanna Hardy, Live Production Engineer.
{{contact_email}} · {{phone}}

*A system is either ready and working, or it fails in front of an
audience. This report is how we make sure it's the first one.*
