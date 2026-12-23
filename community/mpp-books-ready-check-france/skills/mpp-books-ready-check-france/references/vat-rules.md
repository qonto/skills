# VAT rules used by the skill

Only what the skill needs to split a bank line and to say whether VAT is deductible. Anything more specific (partial
deduction ratio, sector regimes, margin schemes) is out of scope: flag the line and leave it to the accountant.

## Rates (France)

| Territory | 2025 | 2026 | 2027 |
|---|---|---|---|
| Mainland France | 20 / 10 / 5.5 / 2.1 % | 20 / 10 / 5.5 / 2.1 % | 20 / 10 / 5.5 / 2.1 % (no change known in November 2026, check before use) |
| Overseas departments (Guadeloupe, Martinique, Réunion) | 8.5 / 2.1 / 1.75 / 1.05 % | 8.5 / 2.1 / 1.75 / 1.05 % | same, check before use |
| Corsica | 20 / 13 / 10 / 2.1 / 0.9 % | 20 / 13 / 10 / 2.1 / 0.9 % | same, check before use |

Normal rate 20 %, intermediate 10 %, reduced 5.5 %, super-reduced 2.1 % in mainland France. What falls under each
rate is set by law item by item; the skill does not decide it, it reads the rate on the invoice or in Qonto.

Use the rates as a check: a Qonto `vat_rate` or an invoice rate that is not in the row of the company's territory is
a data error to flag, not a rate to book.

Sources: CGI art. 278 and following; BOFiP BOI-TVA-LIQ-10,
https://bofip.impots.gouv.fr/bofip/1380-PGP.html/identifiant=BOI-TVA-LIQ-10-20230823 ; service-public, franchise and
rates, https://entreprendre.service-public.gouv.fr/vosdroits/F21746 .

From 1 January 2027 the VAT articles of the CGI move to the Code des impositions sur les biens et services (CIBS),
without changing the rules (ordinances 2025-1247 and 2026-671). For a period in 2027, cite CIBS numbers only after
reading them on Légifrance; for 2026 and before, the CGI references below are the right ones.

## Converting an amount including VAT

VAT = total x rate / (1 + rate), rounded to the cent; amount excluding VAT = total minus VAT. BOFiP BOI-TVA-LIQ-10
gives the same conversion coefficients (0.833 at 20 %, 0.909 at 10 %, 0.947 at 5.5 %, 0.979 at 2.1 %).

## When VAT is deductible

Deductible VAT requires a compliant invoice in the company's name (CGI art. 271, II-1-a; the mandatory mentions are
listed by service-public, https://entreprendre.service-public.gouv.fr/vosdroits/F31808 ). Consequences for the skill:

- No receipt, or receipt declared lost (`attachment_lost` true): no VAT line. The whole amount goes to the expense.
  This rule wins over any VAT figure Qonto shows on the transaction.
- Invoice in the name of the manager or another person: no VAT line, and a gap row "ask the supplier for an invoice
  in the company's name". The expense itself can still be deductible for income tax if it is in the company's
  interest and justified.
- Invoice in the company's name that shows VAT, but the expense account is unsure (line kept in 471000): the VAT can
  still be split to 445660. The right to deduct depends on the invoice, not on the account chosen.

Overview of deduction rules: service-public, https://entreprendre.service-public.gouv.fr/vosdroits/F23569 .

## Qonto's VAT figures are estimates

`vat_amount` and `vat_rate` on a transaction are computed or guessed by Qonto (a `vat_rate` of 20 means 20 %). They
are not read from a document. For example, a 600 EUR foreign ads payment can show
100 EUR at 20 %, and small foreign SaaS debits a few euros, although these suppliers charge no French VAT. So:

- never book deductible VAT from them, only from a supplier invoice;
- a VAT amount on a foreign or foreign-currency supplier is a data artefact, and the line is a reverse charge
  candidate instead;
- they can be shown as "Qonto estimate" next to the skill's own estimate of the VAT at stake, nothing more.

## Exclusions and limits the skill applies

From CGI annex II art. 206, IV-2, as summarised by service-public F23569 and the BOFiP pages below. On these lines
the VAT stays in the expense account, never in 445660.

| Case | Treatment | Source |
|---|---|---|
| Passenger transport (train, flight, taxi, ride-hailing) | VAT not deductible | F23569 ; CGI ann. II art. 206, IV-2 |
| Accommodation provided to managers or staff (hotel nights on trips included) | VAT not deductible | F23569 ; CGI ann. II art. 206, IV-2 |
| Gifts | VAT deductible only up to 73 EUR including VAT per item and per beneficiary per year (threshold for 2026) | F23569 ; CGI ann. II art. 206, IV-2 |
| Passenger cars and mixed-use vehicles owned by the company, their parts | VAT not deductible (transport and rental companies and driving schools excepted) | BOI-TVA-DED-30-30-20, https://bofip.impots.gouv.fr/bofip/1192-PGP.html/identifiant=BOI-TVA-DED-30-30-20-20250702 |
| Fuel | Deduction depends on the vehicle: 80 % for a passenger car, 100 % for a utility vehicle (2026) | BOI-TVA-DED-30-30-40, https://bofip.impots.gouv.fr/bofip/1194-PGP.html/identifiant=BOI-TVA-DED-30-30-40-20210224 |
| Goods or services used more than 90 % for non-business purposes | VAT not deductible | F23569 |

Business meals in a restaurant are not on this list: the VAT is deductible with a compliant invoice.

When the skill cannot tell the vehicle type, it books fuel VAT at the passenger car share, flags the line, and says
so: the safe side is the one an audit would take.

## VAT-exempt natures

Some invoices normally carry no VAT. A Qonto `vat_amount` on them is a data error to flag.

- Insurance premiums (CGI art. 261 C, 2°).
- Rent of bare premises, unless the landlord opted for VAT (CGI art. 261 D, 2° and art. 260, 2°). The invoice says
  which.
- Many banking fees (CGI art. 261 C, 1°), though some bank and payment fees are taxed. Read Qonto's invoice, never
  assume either way.

## When sales VAT is due

- Services: when the price is collected, unless the company opted for VAT on debits.
- Goods: at delivery.
- Deposits: on collection for services, and since 1 January 2023 also for goods.

A bank pre-journal sees collections, so it is exact for services taxed on receipt. For goods and for debits, VAT due
on unpaid invoices is missing from the file; say so in the report. Source: service-public,
https://entreprendre.service-public.gouv.fr/vosdroits/F31412 .

## Marketplace and app store payouts

A payout from the Apple App Store, Google Play, Amazon or a similar platform is not a sale by the company to the end
customer, and Qonto's VAT figure on it is not VAT the company collected. When a platform sells in its own name (a commissionaire), the platform is treated as the seller to the end customer
and accounts for that VAT; the company's supply is to the platform.

- CGI art. 256 V 1°: an intermediary acting in its own name is « réputé avoir personnellement acquis et livré le bien,
  ou reçu et fourni les services considérés ».
  https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069577/LEGISCTA000006179644/2026-11-29
- EU Implementing Regulation 282/2011, art. 9 bis: for electronic services sold through a portal « tel qu'une
  plateforme de téléchargement pour des applications », the platform is presumed to act in its own name. The
  presumption can be rebutted when contracts and invoices explicitly name the developer as the supplier, so the
  platform's own terms decide. https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=CELEX:02011R0282-20250414
- The company's supply to a platform entity established in another EU country is a business-to-business service
  located where that customer is established (CGI art. 259 1°), so no French VAT; the customer self-assesses it
  (VAT Directive art. 196). https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069577/LEGISCTA000006179645/2026-11-29
  and https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=CELEX:02006L0112-20250414
- Platform pages: Apple names the entity that pays developers in euros (Apple Distribution International Limited,
  https://developer.apple.com/help/app-store-connect/reference/reporting/apple-legal-entities); Google states it
  determines, charges and remits VAT in the EU (https://support.google.com/googleplay/android-developer/answer/138000).
- From 1 January 2027 the CGI VAT articles move to the CIBS (ordonnance n° 2025-1247): check the numbering after
  that date.

For the skill: the payout goes to the clearing account 467000 (sub-account per platform), no 445710 line, VAT
treatment "to confirm" in the gaps table. The platform's sales report and its self-billed statements decide the
real treatment, and the accountant books it.

## Reverse charge (autoliquidation)

The buyer, not the supplier, accounts for the VAT when:

- a business service is bought from a supplier established in another EU country (service-public,
  https://entreprendre.service-public.gouv.fr/vosdroits/F37527 ) or outside the EU, and the place of supply is France;
- goods are bought from another EU country (intra-community acquisition);
- construction work is subcontracted (service-public,
  https://entreprendre.service-public.gouv.fr/vosdroits/F31983 ).

Who is liable: BOFiP BOI-TVA-DECLA-10-10-20,
https://bofip.impots.gouv.fr/bofip/3218-PGP.html/identifiant=BOI-TVA-DECLA-10-10-20-20210421 .

Booking: VAT owed and VAT deductible are two separate questions.

- VAT owed, credit 445200 at the French rate of the operation: due whatever the buyer's regime. A business under
  franchise en base « doit payer la TVA » on services it buys from another EU country, whatever their amount
  (service-public F21746, https://entreprendre.service-public.gouv.fr/vosdroits/F21746 ).
- VAT deductible, debit 445660 (or 445620 for an asset), same amount: only for a buyer that deducts VAT in full.
  Under franchise en base the buyer « ne peut pas déduire la TVA sur ses achats » (same page; CGI art. 293 B and
  293 E); the VAT owed then increases the cost and is debited to the expense account. Buyer's position unknown, or
  partial deduction: debit 471000 and ask.

With full deduction the pair is neutral, but both lines must also appear on the VAT return. The skill writes the VAT
owed only when the service is clearly at the normal rate; otherwise it flags the line.

Goods bought from another EU country by a business under franchise en base: no self-assessment while its EU
acquisitions stay under 10,000 EUR excluding VAT over the previous or current year (the seller charges its own VAT);
above, the buyer self-assesses (F21746). The skill flags these lines and books no pair. Always "to confirm with your
accountant": the supplier's country, the buyer's VAT number on the invoice and the nature decide, and a bank line shows
none of them for sure.

## Out of scope, flag only

Partial deduction ratios, margin schemes, imports, OSS sales to consumers in other EU countries, sector regimes. If
the organization looks concerned (sales to private customers in other EU countries, a VAT-exempt activity), say so and
do not book VAT lines on the affected side.

Franchise en base is handled in part: no 445710 on sales, no 445660 on purchases (the VAT stays in the expense), and
on reverse-charge services the VAT owed is still credited to 445200 with its cost in the expense (see "Reverse
charge" above). Everything else about it (thresholds, loss of the franchise) is for the accountant.
