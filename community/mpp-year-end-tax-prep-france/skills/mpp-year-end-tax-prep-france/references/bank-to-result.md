# From Qonto data to an estimated result

Qonto shows money moving. A company's taxable result is built from invoices, accruals and inventory entries. This file says how to get from the first to a fair estimate of the second, and what to admit when you cannot.

## 1. Window

- Fiscal year start (from the user) to today, then a projection from today to the closing date.
- Pull each account separately: `list_transactions` requires `bank_account_id`. `per_page` 50 at most. Follow `meta.next_page` until it is null. Busy accounts: three-month windows (`settled_at_from`, `settled_at_to`). Deduplicate by transaction ID. Never pass `includes`.
- A page of 50 is about 60,000 characters of JSON. Do not try to add up hundreds of transactions by reading them: run `scripts/aggregate_transactions.py` on the saved pages (see SKILL.md, step 3), or keep a running total per month and counterparty as each page arrives.
- Near the start and end of the year, card spend settles one or two days late: use `emitted_at` to put it in the right year.
- Savings and reserve accounts: include their interest as revenue, exclude transfers to and from them.

## 2. Classify each movement

| Movement | Treatment in the estimate |
|---|---|
| Customer payment, marketplace or payment processor payout | Revenue. For payouts net of fees, add the fees back as expenses when the payout detail shows them, otherwise say revenue is net of fees. App stores (Apple, Google Play) pay about a month after the sale: at the year boundaries, the first payout of the year belongs partly to last year and the first payout after closing partly to this year. |
| Transfer between the company's own accounts | Ignore on both sides. See "Internal transfers" below: Qonto files the receiving side as income. |
| Capital contribution, current account deposit by a shareholder, loan received | Ignore (balance sheet, not revenue). Note the current account deposits: they feed the current account lever and the loss-year reimbursements. |
| VAT or tax refund from the tax office | Ignore. |
| Refund from a supplier | Reduce the matching expense. |
| Supplier, subscription, rent, insurance, fees, card spend | Expense. |
| Salaries and social contributions (URSSAF, retirement funds) | Expense. Director pay identified separately when possible (transfers to the director, payroll lines). |
| VAT paid to the tax office (DGFiP, "TVA") | Ignore (not a charge for a VAT-registered company). |
| Corporate tax instalments or balance (DGFiP, "IS") | Ignore (the tax itself is what we estimate). Keep the total paid: it reduces what is left to pay. |
| CFE and other local business taxes | Expense. |
| Loan repayment | Interest part is an expense, principal is not. If the split is unknown, say so and count only an estimated interest. |
| Repayment of a shareholder current account, dividends paid | Ignore. |
| Purchase of equipment, vehicle, software licence over the low-value threshold | Not an expense of the year: list it for the equipment lever (depreciation). |
| Fines and penalties, personal spending through the company account | Not deductible: list them as add-backs, do not count them as expenses. |
| Unclear | Put in an "unclassified" bucket, show its total and its share of all debits. |

Qonto categories and labels help but are entered by people or guessed: trust the counterparty, the reference and the amount first.

### Internal transfers

On the receiving account, Qonto files a sweep from another account of the same company as `operation_type` "income", with the company's own name as `label` and "Virement interne" as `reference`. It looks like revenue. Treat a credit as internal, whatever its `operation_type`, when:
- the counterparty IBAN is one of the company's own accounts (from `list_bank_accounts`), or
- the reference says "Virement interne" (or the label is the company's own name and a matching debit exists on another account).

Otherwise every sweep between two accounts of the same company counts twice as revenue, which can easily exceed the year's real sales on a small company.

### Credits that are not revenue

Before classifying a credit as revenue, scan its `reference` and `label` for: PRET, CCA, COMPTE COURANT, APPORT, CAPITAL, EMPRUNT, and DGFIP or IMPOTS (with or without REMB). Any match goes to "financing or tax, to check with the user", not to revenue.

Do not trust `cashflow_category` (or the Qonto category) to separate revenue from financing. A shareholder loan can come back tagged as a grant ("Subventions et aides") and be counted as income.

### Refunds and earlier-year invoices

A card refund or a Qonto fee credit note (`operation_type` card or qonto_fee on a credit) reduces the matching expense, never revenue: the script files them under "refund".

A supplier invoice dated in the previous fiscal year but paid this year belongs to last year's expenses (it should sit in last year's supplier debts): take it out of this year's expenses and list it. Typical case: December invoices from a freelancer paid in January or later.

### Missing receipts

Debits with an empty `attachment_ids` that normally need a receipt (purchases, subscriptions, card spend, supplier transfers) go into a "without receipt" total. Leave out salaries, social contributions, taxes, internal transfers, loan repayments and bank fees. An expense without a receipt can be rejected in a tax audit: report the total as a risk, and point to it in the housekeeping lever.

## 3. VAT

- Do not rely on the transaction `vat_amount`. Qonto often fills it with a default 20 % guess when nobody entered the real figure. It often shows 20 % "VAT" on Apple and Google Play payouts (the store sells to the end customer as a commissionaire; the developer's proceeds carry no French VAT) and on software bought from outside the EU (reverse charge, no VAT on the invoice).
- Use the tax amounts on invoices when you have them (client invoices from Qonto, supplier invoices the user confirms).
- Otherwise give a range: amounts as paid (VAT included, or no VAT at all for app store payouts and foreign suppliers) and amounts minus 20 %. Say which bound the corporate tax figure uses.
- Under the VAT franchise (franchise en base), amounts are what they are: no VAT to remove.

## 4. Invoices: what the bank does not show yet

- **Client invoices of the year still unpaid** at closing are revenue of the year: the rule is delivery or completion, not payment. Add them. Credit notes reduce them.
- **Supplier invoices of the year not paid yet**: expenses of the year. Add them.
- **Invoices not received yet** for services already used (accountant, utilities, freelancers): ask the user, or estimate from the recurring monthly amount, labelled as an estimate.
- **Revenue invoiced in advance** for work done next year: remove the part that belongs to next year.
- **Annual subscriptions or insurance paid ahead**: only the share of the months inside the fiscal year is an expense. Remove the rest. Pro rata on days: amount x days after closing / days covered.

Match invoices to transactions before adding them, so nothing is counted twice: an invoice already paid is already in the bank view. Do not page through paid supplier invoices for this reason.

Many small companies do not invoice from Qonto: `list_client_invoices` then returns nothing. That does not mean nothing is unpaid. Ask the user for the total invoiced and still unpaid, and for platform sales of the last weeks that will be paid after closing.

## 5. Projection to closing

- Recurring flows (same counterparty, regular interval, amount within a narrow band) are projected month by month to the closing date.
- Revenue is projected only from what is known: unpaid invoices due before closing, a recurring monthly pattern the user confirms, or a figure the user gives. Never project growth.
- One-off items the user announced (a big sale, an asset purchase) are added line by line.
- Label the projection clearly. If the year is less than three months old, give the year-to-date result and say a full-year figure would be a guess.

## 6. What a bank view never contains

Say these in one short list, and ask only for those that would change the answer:

- depreciation of assets bought in earlier years;
- stock at closing for a company that sells goods;
- provisions and doubtful receivables;
- accrued interest, paid holidays and bonuses owed to staff;
- non-deductible expenses to add back (fines, part of passenger car depreciation above the cap, gifts over the limits);
- tax losses carried forward from earlier years;
- tax credits.

## 7. The bridge to show

Five lines, each with its amount and its basis:

1. Revenue HT seen in Qonto (and how VAT was handled).
2. Minus expenses HT seen in Qonto.
3. Plus or minus invoice adjustments (unpaid clients, unpaid suppliers, prepaid items).
4. Plus or minus the projection to closing.
5. Equals the estimated result before tax, as a range when needed.

Then the corporate tax from `calculer_impot_societes`, minus instalments already paid, equals what is left to pay or to be refunded (an estimate).
