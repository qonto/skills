# Rules, rates and thresholds (with sources)

Values come from Ma Ptite Paperasse's reviewed parameter files (one file per domain, keyed by year, each entry with its official source and the date it was checked) and from the official pages linked below. A year marked "not in the MPP file" means MPP holds no reviewed value for that year: say so to the user instead of filling the gap.

Reading rule of the MPP files: an entry applies from its year onwards, key by key, until a later year redefines it. That is why a 2026 value also reads for 2027 when 2027 does not redefine it.

## Decision tree

1. **Is the seller established in France, or did it bill French VAT with a FR VAT number?**
   Yes: domestic purchase. Deduct the French VAT shown on the invoice (line 20, or 19 for an asset). No reverse charge. Source: service-public F37527, "Vendeur ayant un numéro de TVA intracommunautaire français" (the seller identified in France bills VAT-inclusive and collects the tax itself).
   Check the FR number: a French VAT number is FR + a 2-digit key + the 9-digit SIREN, and the key equals (12 + 3 x (SIREN mod 97)) mod 97. MPP validates every FR number this way before allowing a deduction; a number that fails the check is not proof of French VAT. VIES (link below) confirms the number is active.
2. **Did it bill another country's VAT** (for example IE, NL, LU, DE)? That VAT is never deductible on the French return, even when the invoice is in euros. See Trap 2.
3. **No VAT on the invoice, seller outside France. Is it a service or goods?**
   - **Service**, general B2B rule: the place of supply is where the customer is established, so France (CGI art. 259-1°), and the customer owes the tax (CGI art. 283-2). Same treatment whether the seller is in the EU or outside it. Lines: A3, rate line, 20. Sources: CA3 notice 2026 (line A3: "prestations de services fournies par un prestataire non établi en France et imposables en France sur le fondement des articles 259-1° et 283-2 du CGI"), service-public F37527.
   - Service under a special place-of-supply rule: hotel or any service tied to a building abroad, passenger transport, restaurant, short-term rental of a vehicle taken abroad, access to an event abroad. Taxed where it happens: no French reverse charge. Source: service-public F37527, "Cas particuliers".
   - **Goods shipped from another EU state to France**: intra-EU acquisition. Lines: B2, rate line, 17, 20 or 19. Source: CA3 notice 2026, lines B2 and 17.
   - **Goods imported from outside the EU**: import VAT is self-assessed on the CA3 by VAT-registered importers (mandatory since 1 January 2022, MPP VAT reference). Lines: A4, I1 to I6, 20 or 19, and 24. Data pre-filled in the professional space on the 14th of the month; a CA3 that carries an import is due on the 24th. Sources: CA3 notice 2026 (lines A4, 24), DGFiP import VAT notice.
   - **Goods or services located in France, sold by a supplier not established in France** to a customer identified in France (CGI art. 283-1, second paragraph; art. 259 A services): line B4. Rare for a small company. Source: CA3 notice 2026, line B4.
4. **Can the company deduct it?** Full deduction is the default for a company that only makes taxable sales. Exceptions below.

## Trap 1: the vendor billed French VAT

Several US groups bill French business customers through a French branch or a French company and charge French VAT. Then there is nothing to self-assess: deduct the French VAT shown on the invoice. Taking the VAT figure from the invoice, not from the bank amount, matters when the invoice is in a foreign currency: MPP uses the euro VAT amount printed on the invoice, never a home-made conversion. Examples with a public source are in `vendors.md` (AWS, Google Cloud and Workspace).

The proof is the supplier invoice (seller VAT number starting with FR, tax shown in `taxes[]`), never the `vat_amount`, `vat_rate` or `vat_details` of the Qonto transaction: those are Qonto estimates or user entries. For example, a 600 EUR foreign ads debit can carry a `vat_amount` of 100 at 20 % (the amount divided by 1.2), and a foreign invoice showing no tax can sit next to a debit with a small `vat_amount`.

## Trap 2: the vendor billed foreign VAT

Typical cause: the company's French VAT number is missing or not validated in the vendor's billing settings, so the vendor treats it as a consumer.
- The foreign VAT is not deductible on the French CA3 (MPP rule, applied in the app: VAT of another member state is never reported as deductible).
- Fix it at the source: enter the VAT number in the vendor account, ask for a credit note and a corrected invoice without VAT. Past invoices are usually not reissued automatically.
- If the vendor will not correct it, the foreign VAT can only be claimed back from that country through the EU refund procedure, filed online from the French professional space. Source: impots.gouv.fr, "Dois-je envoyer les factures lors de ma demande de remboursement de TVA dans l'UE ?".
- Whether French reverse charge is still due on such an invoice (the place of supply is France whatever the vendor wrongly charged) is for the accountant to settle: mark the line "to confirm with your accountant", and do not add a French deduction for the foreign VAT.

## Trap 3: never divide a foreign invoice by 1.2

An invoice without VAT is a net amount. The base is the full amount. The VAT to self-assess is base x rate, added on top, and deducted at the same time.

## Currency

- MPP's practice: the base in euros is the EUR amount debited for the invoice (without Qonto's FX fee), because that is what the company paid for that service.
- The legal conversion rate for VAT is set by the rules on the taxable amount; for the DES and the EU goods statements the customs guidance uses the ECB rate published by the Banque de France on the chargeability date, or the customs method held for the whole year (MPP DES template, from douane.gouv.fr). The difference with the bank rate is usually small. When the invoice was not paid through Qonto, or the gap matters, flag it for the accountant.
- Never convert a foreign-currency invoice yourself to match a debit: compare implied rates (invoice amount divided by EUR debited) across debits in the same currency instead.

## Which period

- **Intra-EU acquisitions of goods**: VAT chargeable at the latest on the 15th of the month after the triggering event (usually the transfer of ownership), or on the invoice date if the invoice is issued between the event and that 15th. Source: CA3 notice 2026, line B2, NOTA.
- **Deduction**: on the return of the month (or quarter) in which the tax became chargeable. Source: CA3 notice 2026, lines 19 and 20. For reverse charge, the VAT due and the VAT deducted therefore sit on the same return.
- **Imports**: the month of the customs release (bon à enlever), MPP CA3 template.
- **Services bought from abroad**: monthly subscriptions paid as they are used are reported in the month of the service and payment, which is how MPP books them. For a plan prepaid for a year, or an invoice paid long after the service, state the month used and flag it for the accountant.
- **Bank dates**: this skill selects debits on Qonto's `emitted_at` (the payment date). A card payment made on the last day of a month can settle on the first day of the next; it stays in the month it was paid, and the answer lists it with both dates so the books and the return agree.
- Never put two months on one CA3 (MPP CA3 template), except the catch-up return the 2027 rules require after crossing the quarterly limit.

## Rates (France métropolitaine)

| Rate | 2025 | 2026 | 2027 | Source |
|---|---|---|---|---|
| Normal | not in the MPP file | 20 % | 20 % (2026 value, not redefined) | MPP `parametres-nationaux.json`, key `tva.metropole`; CGI art. 278 and following; printed on the 3310-CA3 2026 (line 08 "Taux normal 20 %") |
| Intermediate | not in the MPP file | 10 % | 10 % | same; line 9B "Taux réduit 10 %" |
| Reduced | not in the MPP file | 5.5 % | 5.5 % | same; line 09 "Taux réduit 5,5 %" |
| Super-reduced | not in the MPP file | 2.1 % | 2.1 % | same; line T6 |

For a 2025 period, read the rates printed on the 2025 form (the line labels carry them). The MPP file holds no separate 2025 entry for rates.

## Thresholds and amounts used by this skill

| Item | 2025 | 2026 | 2027 | Source |
|---|---|---|---|---|
| Gifts of very low value: deductible only up to this unit value, VAT included, per beneficiary per year | not in the MPP file | 73 EUR | 73 EUR (2026 value) | MPP key `tva.seuil_cadeaux`; CGI annexe II art. 206, IV-2-3° and annexe IV art. 28-00 A |
| Fuel, passenger car: share of VAT deductible | not in the MPP file | 80 % | 80 % | MPP key `tva.deductibilite_carburant_tourisme` |
| Fuel, utility vehicle | not in the MPP file | 100 % | 100 % | MPP key `tva.deductibilite_carburant_utilitaire` |
| Cross-border B2C distance sales and electronic services, EU-wide threshold (sales side, mention only) | not in the MPP file | 10 000 EUR | 10 000 EUR | MPP key `tva.oss_b2c`; impots.gouv.fr OSS page |
| Quarterly CA3 allowed | not in the MPP file | annual VAT due under 4 000 EUR | rule replaced, see next line | MPP key `tva.seuil_trimestriel`; CA3 notice 2026 |
| Quarterly CA3 by right (from 2027) | n/a | n/a | turnover plus reverse-charged acquisitions up to 1 000 000 EUR the previous calendar year and 1 100 000 EUR in the current year, else monthly | MPP keys `tva.ca3_trimestrielle_borne`, `tva.ca3_trimestrielle_limite_annee_en_cours`; loi n° 2025-127 art. 38 (CGI art. 287 rewritten) |
| Fine for reverse-charge VAT not declared although deductible | 5 % of the undeclared deductible amount | same | check the 2027 notice | CGI art. 1788 A-4, quoted in the CA3 notice 2026 |
| Franchise en base thresholds (out of scope, for orientation only) | services 37 500 / 41 250, sales 85 000 / 93 500 EUR | same | same | MPP keys `tva.franchise_*` |

Note on 2027 and the quarterly rule: reverse-charged purchases count in the turnover tested against the 2027 limits. A company with large foreign purchases can cross them sooner than its sales alone suggest.

## Non-deductible and partly deductible items

The VAT on these is still self-assessed when reverse charge applies; it is just not deducted (or only in part):
- **Gifts**: goods given free of charge are excluded from deduction (CGI annexe II art. 206, IV-2-3°), except goods of very low value, whose unit value does not exceed the amount set by CGI annexe IV art. 28-00 A: 73 EUR VAT included per beneficiary per year in the MPP file for 2026 (key `tva.seuil_cadeaux`). Source: BOI-TVA-DED-30-30-50.
- **Passenger transport** and services ancillary to it (CGI annexe II art. 206, IV-2-5°), with exceptions for public passenger transport companies and permanent staff transport contracts. Source: BOI-TVA-DED-30-30-30.
- **Passenger vehicles** (CGI annexe II art. 206, IV-2-6°; BOI-TVA-DED-30-30-20) and fuel per the shares above (BOI-TVA-DED-30-30-40).
- **Housing or lodging** of managers or staff. Source: BOI-TVA-DED-30-30-10.
- **Partial taxpayers**: deduction times the deduction coefficient (CGI annexe II art. 205 to 207, BOI-TVA-DED-20-10, both cited by the CA3 notice 2026); coefficient reported in 22A when not 100 %.

## Regimes and periods

- **Réel normal**: monthly CA3; quarterly allowed in 2026 under the 4 000 EUR rule; from 2027 the quarterly-by-right rule above.
- **Réel simplifié**: abolished from 1 January 2027 (loi n° 2025-127 du 14 février 2025, art. 38). Until then, a company under the simplified regime that imports goods or makes intra-EU acquisitions files CA3 returns, not a CA12 (CGI art. 287, 3 ter; BOI-TVA-DECLA-20-20-30-10 § 425, cited in the MPP CA3 template). A simplified-regime company that only buys services from abroad reports them on its 2026 CA12: line AC (base and tax), deduction line 20, line 23 if capitalised (MPP CA12 2026 template, from the 3517-S-SD notice).
- **Recoding**: VAT rules move from the CGI to the CIBS on 1 January 2027, with the same rules and new numbers (ordonnances n° 2025-1247 and n° 2026-671). Article numbers quoted here are the CGI numbers valid for operations up to 31 December 2026. For 2027 returns, read the 2027 form and notice: line labels may cite the new numbers.

## EU statements (DES, goods)

- **Buyers file no DES.** The DES lists services sold to businesses in other EU states; it is the seller's obligation, monthly, by the 10th working day of the following month, from the first euro (MPP DES template; BOI-TVA-DECLA-20-20-40; douane.gouv.fr DES page).
- **Buying goods from the EU**: no EU statement for the buyer. The statistical survey EMEBI is due only by companies the customs selected by letter (MPP EMEBI template; service-public F39275).
- **Selling** services to EU businesses: DES, and line E2 on the CA3. Mention only.

## Sources (checked on 2026-11-29: HTTP 200 and matching title, except Légifrance, which refuses automated checks)

- CA3 form 2026 (cerfa 10963*31): https://www.impots.gouv.fr/sites/default/files/formulaires/3310-ca3-sd/2026/3310-ca3-sd_5377.pdf
- CA3 notice 2026: https://www.impots.gouv.fr/sites/default/files/formulaires/3310-ca3-sd/2026/3310-ca3-sd_5426.pdf
- CA3 form page: https://www.impots.gouv.fr/formulaire/3310-ca3-sd/tva-et-taxes-assimilees-regime-du-reel-normal-mini-reel
- DGFiP import VAT notice: https://www.impots.gouv.fr/sites/default/files/media/1_metier/2_professionnel/EV/2_gestion/210_declarer_payer/tva_a_limportation_-_notice.pdf
- Services between EU states, buyer and seller rules: https://entreprendre.service-public.gouv.fr/vosdroits/F37527
- EU VAT number: https://entreprendre.service-public.gouv.fr/vosdroits/F23570
- Customs formalities for intra-EU trade: https://entreprendre.service-public.gouv.fr/vosdroits/F39275
- Chargeability dates: https://entreprendre.service-public.gouv.fr/vosdroits/F31412
- Declaring and paying VAT: https://entreprendre.service-public.gouv.fr/vosdroits/F23566
- DES and EU statements (BOFiP): https://bofip.impots.gouv.fr/bofip/979-PGP.html/identifiant=BOI-TVA-DECLA-20-20-40-20220216
- Simplified regime and CA3 (BOFiP): https://bofip.impots.gouv.fr/bofip/2418-PGP.html/identifiant=BOI-TVA-DECLA-20-20-30-10-20230118
- DES (customs): https://www.douane.gouv.fr/fiche/la-declaration-europeenne-de-services-des
- EU refund of foreign VAT: https://www.impots.gouv.fr/professionnel/questions/dois-je-envoyer-les-factures-lors-de-ma-demande-de-remboursement-de-tva-dan
- OSS one-stop shop: https://www.impots.gouv.fr/professionnel/je-minscris-au-service-du-guichet-unique-de-tva
- VIES (check a VAT number): https://ec.europa.eu/taxation_customs/vies/
- Gifts (BOFiP): https://bofip.impots.gouv.fr/doctrine/BOI-TVA-DED-30-30-50
- Passenger transport (BOFiP): https://bofip.impots.gouv.fr/doctrine/BOI-TVA-DED-30-30-30
- Passenger vehicles (BOFiP): https://bofip.impots.gouv.fr/doctrine/BOI-TVA-DED-30-30-20
- Fuel (BOFiP): https://bofip.impots.gouv.fr/doctrine/BOI-TVA-DED-30-30-40
- Housing (BOFiP): https://bofip.impots.gouv.fr/doctrine/BOI-TVA-DED-30-30-10
- Loi n° 2025-127, art. 38 (end of the simplified regime, art. 287 rewritten): https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000051168586
