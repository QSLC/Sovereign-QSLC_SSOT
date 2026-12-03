# QSLC Calendar + SSOT Sync — 2026-12-03

Status: CALENDAR_WRITTEN / SSOT_COMMITTED_VERIFIED / SOFTWARE_REPAIR_NOT_STARTED

## Calendar target
Google Calendar: Work calendar (calendar ID 00769e49ae862326fb316daf742007a8ca7bd58062fc6236e6b38cd11853403c@group.calendar.google.com).
All records are private, color-coded, and created without attendee notifications. Historical entries are marked HISTORICAL and have no reminders. Future entries have popup/email reminders.

## Historical evidence markers added
- 2026-11-25 — SSVF Returning Home transfer request (historical marker; no acceptance or receiving provider verified).
- 2026-11-27 — Stripe webhook first recorded delivery failure (historical marker; verify original Stripe delivery log).
- 2026-11-30 — CRRC callback attempt and Stripe webhook warning (historical marker; no confirmed housing assignment or webhook repair).
- 2026-12-01 — CCS SSVF request forwarded (forwarding is not approval or assignment).
- 2026-12-03 — Paychex/Brennan & Clark collection demand received (reported $1,155.55; Dec 8 deadline is calculated and must be checked against original notice).
- 2026-12-03 — Stripe security and invoice notifications (API-key creation must be owner-verified; $10 owner invoice unpaid and excluded from sales).

## Future reminders added
- 2026-12-04 09:00 Pacific — Housing/SSVF status follow-up; verify safe lodging, dog accommodation, reserved-bed status, active caseworker, documents, Texas provider and transport/warm handoff.
- 2026-12-04 10:00 Pacific — Verify Stripe API-key creation and account scope; do not expose, rotate, or delete keys without approval.
- 2026-12-06 09:00 Pacific — Stripe webhook delivery cutoff review; reported cutoff 13:02 Pacific. Verify endpoint, delivery logs, secret presence/absence, bindings and entitlement fulfillment.
- 2026-12-08 09:00 Pacific — Paychex/Brennan & Clark response deadline review; calculated from the Dec 3 five-day request, not independently verified.
- 2026-12-17 09:00 Pacific — SSVF appointment follow-up. The date was previously reported as offered, NOT confirmed as a booked appointment.

## Calendar event identifiers
| Date | Event ID |
|---|---|
| 2026-11-25 | stqqvvtpau88hg6obu2ajpi2p0 |
| 2026-11-27 | 7obaflftevielc6tdojnm35608 |
| 2026-11-30 | 3j710tkuv1opcqsk94k90fp90g |
| 2026-12-01 | kjbfghh0ed1k2onpheqfca1hjc |
| 2026-12-03 | tjakp5vc7m6gm78hjc4dhf0t2s |
| 2026-12-03 | rd1q7vqnhov3i7a0aqtgvudme8 |
| 2026-12-04 | c4f0dres107grddnma4hli448k |
| 2026-12-04 | t7hq2fga27nvjj3417kotcj1q0 |
| 2026-12-06 | 1jaa362btpuo8aap6rrm0jmja0 |
| 2026-12-08 | lnog2or5k2plmn74gdjg50m6tg |
| 2026-12-17 | 4cbt9jua14q3vsmgc8hcs67i40 |

## Software/API/web repair gate — not yet changed
The canonical public application repository README identifies `QSLC/Sovereign-QSLC_SSOT` as the public React application, with CI validation and Cloudflare Pages publishing. However, existing SSOT issue #28 explicitly says the operational EVE app's correct deployment route is the owner-controlled Google AI Studio app (app ID `7674fe3d-2bcc-41ea-99dd-5ef15afc34c2`), not Base44. The issue requires confirming the actual AI Studio GitHub repository link before syncing or overwriting code.

The previous reported Stripe webhook endpoint is `https://sovereign-eve-flow.base44.app/functions/stripe_webhook`; reported failure warning says 21 failed deliveries and a possible stop date of 2026-12-06 13:02 Pacific. This requires fresh Stripe endpoint/event readback and source confirmation before code changes.

No application code, API keys, webhook secrets, routes, DNS, checkout, deployments, Cloudflare bindings, analytics configuration, AWS resources or billing settings were changed in this sync. No production deployment or repair is claimed.

## Guardrails
- Public/private separation remains mandatory. Do not publish private housing, payroll, banking, identity or owner-only data.
- Never expose secret values.
- Do not send email, share documents, accept loan terms, authorize debits or make payments.
- Do not change DNS, secrets, routes, checkout, deployments, analytics, AWS resources or billing without explicit scoped approval.
- Record unknown as UNKNOWN; never convert synthetic or owner-issued events into customer sales.

## Commit evidence
- Repository: QSLC/Sovereign-QSLC_SSOT
- Path: evidence/2026-12-03-calendar-ssot-sync.md
- Initial commit SHA: 6f269de25429df7a5c830122899b6a37743291e8
- Read-back: file exists on main and calendar event read-back confirmed all five future reminders with the expected times, colors and notification settings.
