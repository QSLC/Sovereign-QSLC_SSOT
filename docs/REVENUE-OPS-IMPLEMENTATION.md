# QSLC Revenue Operations and API Access

**Status:** IMPLEMENTATION PROPOSAL — NOT DEPLOYED  
**Prepared:** 2026-12-14  
**System:** QSLC EVE / Sovereign Command Center  
**Canonical public site:** https://qslc-hei.com  
**Code repository:** https://github.com/QSLC/Sovereign-QSLC_SSOT  
**Cloudflare Pages project recorded in the commercial control state:** `sovereign-qslc-ssot`

## 1. Evidence-backed state

- The public domain returned HTTP 200 during the 2026-12-14 review.
- The public catalog lists ten offers: Starter, Pro, Business, Starter Command Center Template, Self-Hosted License, Custom Build, Executive Pilot, Enterprise Core, Enterprise Scale, and Sovereign Platform.
- The Stripe product catalog configured for the EVE app includes a product named **QSLC Operations Data & API**. Its metadata describes quote/invoice sales and owner-provisioned production activation after contract.
- The catalog describes a synthetic demo scope of a time-limited demo credential, 100 calls, three fictional dispatch records, JSON access, and Living Calculator examples. Issuance of a working demo credential and production endpoint health have not been independently verified.
- The EVE Base44 app is marked Ready. Its payment analytics endpoint returned no records in the all-time query and the recent-transaction query. This app analytics store is not a substitute for direct Stripe provider readback.
- The Stripe account currently connected to the audit was not the canonical storefront account recorded in QSLC's commercial control documentation. Direct readback of the canonical account requires owner authorization.
- The current social-calendar configuration has no connected platforms and reports `can_publish=false`. No social posts were published.
- No Cloudflare Web Analytics beacon or first-party event collector was found in the inspected public source. The Analytics Engine is recorded as design-only; live visitor and conversion analytics are not verified.
- The Base44 EVE app has a published `base44.app` URL, but no custom domain is attached to that app. The public storefront remains `qslc-hei.com`.

## 2. API access policy

QSLC sells access to its own secured API service, not third-party provider credentials.

- Use organization-scoped, read-only credentials with least privilege.
- Keep provider keys in an approved server-side secret store.
- Never expose provider keys in browser code, public repositories, customer exports, logs, or the SSOT workbook.
- Issue, rotate, revoke, and audit customer tokens independently.
- Apply per-customer quotas, rate limits, expiration, usage records, and support boundaries.
- Keep synthetic demo data separate from customer production data.
- Production access is quote/invoice and contract gated until endpoint readiness and unit economics are verified.

## 3. Revenue lifecycle and evidence fields

Do not collapse these states:

`LEAD → CHECKOUT_STARTED → PAYMENT_SUCCEEDED → PAYOUT_PENDING → PAYOUT_PAID → BANK_DEPOSIT_MATCHED → FULFILLED`

Also track `REFUNDED`, `DISPUTED`, `CANCELLED`, and `REVIEW_REQUIRED` as separate outcomes.

Every sale record should include:

- sale timestamp, product ID, price ID, product name, customer reference, channel, and campaign;
- Checkout Session ID, PaymentIntent ID, Charge ID, currency, gross, tax, discount, refunds, disputes, processor fees, and net;
- payout ID, payout status, expected arrival date, and payout amount;
- bank deposit ID, posted date, account alias/last four, and matched amount;
- fulfillment status, entitlement reference, source file/provider, import timestamp, and audit correlation ID.

A checkout click is not a sale. A successful payment is collected revenue but not necessarily a bank deposit. A payout is not reconciled until matched to the receiving bank. Transfers, owner contributions, verification micro-deposits, interest, refunds, and personal-account credits are not customer revenue.

## 4. Analytics event contract

The proposed first-party event names are:

- `product_view`
- `checkout_click`
- `checkout_session_created`
- `payment_succeeded`
- `refund_issued`
- `dispute_opened`
- `payout_paid`
- `bank_deposit_matched`
- `api_demo_requested`
- `api_demo_issued`
- `api_usage`
- `subscription_renewed`
- `subscription_cancelled`

Minimum event envelope: `event_id`, `event_name`, UTC timestamp, product/price identifier, channel/campaign, currency, amount where applicable, provider reference, classification, and correlation ID. Avoid collecting unnecessary personal information. Owner-only reporting must be separated from public pages.

**Not yet active:** Cloudflare visitor analytics, first-party event collection, D1 persistence, and SSOT writeback. Do not represent these as live until provider configuration and readback tests pass.

## 5. One-step consolidation

The companion script `scripts/consolidate_revenue.py` accepts canonicalized CSV exports in the Revenue-Inbox folder and creates a staged ledger, exceptions file, and run manifest. It does not call providers, move funds, store secrets, or overwrite the SSOT workbook. It marks imports as unverified until a provider reconciliation confirms them.

Run on Windows after copying provider exports into the inbox:

```powershell
python .\scripts\consolidate_revenue.py
```

Default folders:
- Input: `%USERPROFILE%\QSLC\Revenue-Inbox`
- Output: `%USERPROFILE%\QSLC\Revenue-Output`

Use `data/templates/revenue-import-template.csv`. Provider exports must be mapped to that schema before import; arbitrary provider CSVs are not assumed to have matching columns.

## 6. Next ten execution gates

1. Reauthorize the canonical storefront Stripe account and read back live balance, payment links, charges, refunds, subscriptions, and payouts.
2. Verify every public checkout URL against the canonical Stripe account and the correct active price.
3. Confirm the intended Bluevine payout bank account in Stripe and match its ownership details; do not redirect funds to an unverified destination.
4. Resolve Stripe account verification requirements before relying on payouts.
5. Test payment success, refunds, disputes, payout events, and idempotent webhook processing in the appropriate environment.
6. Verify the production API endpoint, authentication, customer isolation, quotas, rate limits, and usage logging.
7. Issue a synthetic demo credential only after the demo endpoint and expiration/revocation behavior pass tests.
8. Enable Cloudflare Web Analytics or a first-party event collector and verify event readback; do not infer visitors or conversions from page views alone.
9. Run the consolidation script on exported provider records, reconcile to bank deposits, then import approved rows into the private SSOT.
10. Connect approved social channels, create opt-in promotional campaigns, and measure qualified leads, paid conversion, refunds, and net deposits.

## 7. Deployment and approval boundary

This change is a review branch only. It does not deploy to production, merge protected branches, modify Cloudflare DNS, change Stripe accounts or payout destinations, rotate production secrets, publish social content, or send email. Those actions require the repository's documented approval gates and provider readback.
