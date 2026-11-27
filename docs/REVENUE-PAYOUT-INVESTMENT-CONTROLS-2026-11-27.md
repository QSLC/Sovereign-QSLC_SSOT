# QSLC Revenue, Payout & Investment Controls — 2026-11-27

**Status:** READ-BACK COMPLETE / PRODUCTION PAYOUTS BLOCKED / SUBSCRIPTION FULFILLMENT NOT VERIFIED  
**Timezone:** America/Los_Angeles  
**Change boundary:** This record is additive. No Stripe settings, bank destinations, transfers, secrets, Workers, routes, or production checkout states were changed.

## 1. Live Stripe read-back

- Account: QUANTUM SOVEREIGN LOGISTICS CORP; `livemode=true`.
- `charges_enabled=true`; `payouts_enabled=true`.
- Available Stripe balance: **-$667.92 USD**; pending: **$0.00**.
- Subscription list with `status=all`: **0 subscriptions**.
- Payout schedule: **manual**, not automatic.
- Payout history returned eight records; all eight were failed negative-balance recovery withdrawals. Latest three attempts were **-$469.20** each and failed for insufficient funds. Repeated attempts are not additive liabilities. No successful positive payout was present in the returned list.

## 2. Bank destination truth

| Stripe external account | Stripe status | Default? | Control |
|---|---|---:|---|
| Coastal Community Bank •4141 (QSLC-linked Bluevine checking) | errored | Yes | BLOCKED — do not rely on it until Stripe and bank verify it |
| Stride Bank •4955 (personal Chime checking) | verified | No | Not an approved QSLC business payout destination |

The live Stripe account read shows •4141 as default_for_currency=true but status=errored. •4955 is verified but not default. Therefore, the assumption that payouts are currently landing in personal •4955 is **not supported** by this read-back. No successful payout to either destination was found in the returned payout history.

Stripe account settings show the payout descriptor as “Quantum Sovereign ” and the payout schedule as manual. Stripe card-payment descriptor settings show prefix `QSOVEREIGN` and general descriptor `QUANTUM SOVEREIGN`.

## 3. Products and internal ledger codes

The following short codes are **proposed internal accounting labels**, not guaranteed bank-statement text:

| Internal code | Product | Amount | Billing |
|---|---|---:|---|
| QSLC-SUB-STR | SaaS Starter | $49 | Monthly |
| QSLC-SUB-PRO | SaaS Pro | $149 | Monthly |
| QSLC-SUB-BIZ | SaaS Business | $499 | Monthly |
| QSLC-ENT-CORE | Enterprise Core | $120,000 | Annual |
| QSLC-ENT-SCALE | Enterprise Scale | $250,000 | Annual |
| QSLC-ENT-SOV | Sovereign Platform | $500,000 | Annual |
| QSLC-PILOT | Executive Pilot | $10,000 | One-time |
| QSLC-TMPL | Starter Command Center Template | $49 | One-time |
| QSLC-HOST | Self-Hosted License | $499 | One-time |
| QSLC-BUILD | Custom Build | $1,200 starting price | One-time / scoped |
| QSLC-VAULT | EVE-1010 Digital Vault | $59.99 | One-time |
| QSLC-BOOK-01 … QSLC-BOOK-07 | Seven digital books | $6.99–$12.99 | One-time |

Important: the $49 one-time template is different from the $49/month Starter SaaS subscription. Enterprise products are quote/invoice sales even though recurring annual Price objects exist. Do not imply an enterprise subscription is active without a signed contract, paid invoice, and verified access.

## 4. What the customer and bank statements show

- Card/customer statement descriptor currently uses the merchant identity `QSOVEREIGN` / `QUANTUM SOVEREIGN`; product-level descriptors are present for Starter, Pro, and Business.
- Bank payout descriptor is a settlement descriptor, not a tier label. A bank payout is an aggregate settlement and will not reliably identify each underlying subscription.
- Reconcile each tier using Stripe charge/payment, invoice line, Price ID, customer/subscription ID, balance transaction, payout ID, and the internal code above.
- Stripe documents a 10-character NACHA company-entry description limit for US ACH payout descriptors; bank display can vary or truncate.

## 5. Transfer calculation and hold

- Mathematical amount required to bring the current Stripe available balance from **-$667.92** to **$0.00**: **$667.92**, assuming no additional fees, refunds, disputes, or balance movements.
- This is **not** a transfer instruction and is not evidence of available personal funds.
- Connected Finance snapshots: Bluevine business checking •4141 **$0.02**; Chime personal checking •4955 **-$5.00**; Chime savings •1003 **$2.73**. Provider source timestamps are missing/unknown, so these are snapshots, not guaranteed current balances.
- The actual safe owner transfer is **NOT CALCULABLE** until fresh available balances and all near-term business/personal commitments are reconciled.
- Do not move personal money or route sales to a personal account as a workaround. Resolve the errored business destination first. If an owner funds QSLC later, classify it as an owner contribution or shareholder loan as advised by the bookkeeper/CPA—not as sales revenue.

## 6. Coinbase, Cash App and PSI

- Coinbase and Cash App are not linked in the current Finance account inventory; live balances, stock holdings, crypto positions, transactions and recurring buys are therefore unknown.
- Cash App stock/Bitcoin and Coinbase crypto are investment assets, not QSLC customer revenue. Keep personal investment activity separate from QSLC operating cash.
- PSI is not a verified tradable coin or priced asset in the evidence available for this read-back. Before any valuation or public price claim, require the chain, verified contract address, custody wallet, supply/vesting data, independent price source, liquidity evidence and legal review. Do not promise appreciation, yield, revenue rights or liquidity.
- No recurring investment amount or auto-buy is approved. Only consider investing after current operating obligations, payroll/tax reserves and cash availability are established.

## 7. Production readiness gates

1. Verify that •4141 is a valid QSLC-owned business payout account and clear its Stripe errored status.
2. Confirm the business bank account is the Stripe default external account; then make an approved low-value live payout and confirm the matching posted bank credit.
3. Configure the desired automatic payout schedule only after the business destination passes.
4. Keep customer paid access gated until the production webhook secret, Worker route, signature verification, idempotent event handling, entitlement KV write, and read-back verification all pass.
5. Run test-mode subscription checkout for each monthly tier; verify invoice, subscription status, payment success, webhook receipt, entitlement grant, cancellation and refund behavior.
6. Reconcile gross charges, refunds, disputes, taxes, Stripe fees, net balance transactions, payouts and bank credits.
7. Connect Coinbase and Cash App separately before reporting investment values.
8. Verify PSI token identity and custody before including it in any asset or valuation ledger.

## 8. Status labels

Use only: **UNVERIFIED / CALCULATED / VERIFIED / SETTLED / APPROVED / REJECTED**.  
A Stripe capability flag or active Price object is not proof of a customer subscription, successful payout, settled bank credit, or delivered entitlement.

## Sources

- Stripe live account, balance, products, prices, subscriptions and payouts API reads on 2026-11-27.
- Connected Finance account inventory and balance snapshots retrieved 2026-11-27; balance freshness unknown.
- QSLC repository docs: `docs/EVE-FULFILLMENT-ENTITLEMENT-GATEWAY.md` and prior production readback dated 2026-11-25.
- Public product pages: `https://gateway.qslc-hei.com/` and `https://qslc-hei.com/calculator`.
