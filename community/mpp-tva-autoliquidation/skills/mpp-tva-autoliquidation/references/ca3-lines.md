# 3310-CA3 lines for reverse charge

Line codes, EDI codes and labels are those printed on the 2026 form (3310-CA3-SD, cerfa 10963*31) and explained in its notice (3310-NOT-CA3-SD). MPP keeps them in a structured file used by its own CA3 checks. For a 2025 period, check the 2025 form; for 2027, read the 2027 form when it is published (the move of VAT rules to the CIBS on 1 January 2027 may change article numbers in the labels).

Only use codes from this page. Codes like "01", "2A", "3B" or "03" do not exist on the 2026 CA3 (MPP's CA3 checker refuses them). Base and tax are rounded to the nearest euro.

## Cadre A: amounts without VAT

| Code | Official label (2026) | EDI | What goes there |
|---|---|---|---|
| A3 | Achats de prestations de services réalisés auprès d'un assujetti non établi en France (article 283-2 du code général des impôts) | 0044 | Base of services bought from a supplier not established in France, EU or non-EU, taxable in France (art. 259-1° and 283-2) |
| B2 | Acquisitions intracommunautaires | 0031 | Base of goods bought from a supplier in another EU state and shipped to France |
| B4 | Achats de biens ou de prestations de services réalisés auprès d'un assujetti non établi en France (article 283-1 du code général des impôts) | 0040 | Base of goods or services located in France bought from a non-established supplier, tax due by the buyer identified in France |
| A4 | Importations (autres que les produits pétroliers) | 0056 | Base of taxable imports (pre-filled on the 14th, correct it if needed) |
| B3 | Achats d'électricité, de gaz naturel, de chaleur ou de froid imposables en France | 0030 | Network energy bought from a supplier outside France (rare) |

A2 "Autres opérations imposables" (0981) also carries some domestic reverse charges (construction subcontracting 283-2 nonies, waste, emission allowances, electronic communications). Not foreign purchases: out of this skill's scope.

## Cadre B: VAT due

Reverse-charged operations declared in A2, A3, B2, B3, B4 add their base and tax to the line of their rate. Imports (A4) go to I1 to I6.

| Code | Official label | EDI | What goes there |
|---|---|---|---|
| 08 | Taux normal 20 % | 0207 | Base and tax at 20 % (domestic sales at 20 % plus reverse charges at 20 %) |
| 9B | Taux réduit 10 % | 0151 | Base and tax at 10 % |
| 09 | Taux réduit 5,5 % | 0105 | Base and tax at 5.5 % |
| I1 | Taux normal 20 % (importations) | 0210 | Import base and VAT at 20 % |
| I2 | Taux réduit 10 % (importations) | 0211 | idem at 10 % |
| I4 | Taux réduit 5,5 % (importations) | 0213 | idem at 5.5 % |
| I5 | Taux réduit 2,1 % (importations) | 0214 | idem at 2.1 % |
| 16 | Total de la TVA brute due (lignes 08 à 5B) | | Computed |
| 17 | Dont TVA sur acquisitions intracommunautaires | 0035 | The tax on the B2 base, already included in 16. Required whenever B2 is filled (notice: "doit être impérativement mentionnée") |

## Deductible VAT

| Code | Official label | EDI | What goes there |
|---|---|---|---|
| 19 | Biens constituant des immobilisations | 0703 | Deductible VAT on capitalised purchases (equipment, a machine, a licence booked as an asset) |
| 20 | Autres biens et services | 0702 | Deductible VAT on everything else, including reverse-charged VAT (A3, B2, B4, imports) |
| 22A | Coefficient de taxation unique applicable pour la période s'il est différent de 100 % | | Partial taxpayers only |
| 23 | Total TVA déductible (ligne 19 à 2C) | | Computed |
| 24 | Dont TVA déductible sur importations hors produits pétroliers | 0710 | The import part of 19 and 20 |

## Where each case goes (2026 form, metropolitan France, full deduction)

| Situation | Cadre A | VAT due | VAT deducted | Note |
|---|---|---|---|---|
| Software subscription billed without VAT by a US company, 500 EUR | A3 500 | 08: base 500, tax 100 | 20: 100 | Neutral when deduction is full |
| Service from an EU supplier (ads, consulting), 1 200 EUR | A3 1 200 | 08: base 1 200, tax 240 | 20: 240 | Same treatment EU or non-EU |
| Goods from a German supplier, shipped to France, 8 000 EUR | B2 8 000 | 08: base 8 000, tax 1 600; 17: 1 600 | 20: 1 600 | 17 is already inside 16 |
| Machine from an Italian supplier, capitalised, 20 000 EUR | B2 20 000 | 08: base 20 000, tax 4 000; 17: 4 000 | 19: 4 000 | Asset: line 19 |
| Goods imported from China, import base 3 000 EUR (customs value, duties and costs included) | A4 3 000 | I1: base 3 000, tax 600 | 20: 600; 24: 600 | Pre-filled on the 14th; return due on the 24th |
| Goods or services located in France from a non-established supplier (283-1), 900 EUR | B4 900 | 08: base 900, tax 180 | 20: 180 | |
| Gift goods from an EU supplier, above the low-value threshold, 1 000 EUR | B2 1 000 | 08: base 1 000, tax 200; 17: 200 | nothing | Self-assessed, not deductible: a cost of 200 |
| Invoice with French VAT from a vendor with a valid FR VAT number, 100 EUR + 20 EUR VAT | nothing | nothing | 20: 20 | Domestic purchase, no reverse charge |
| Invoice with Irish VAT billed by mistake | nothing (see Trap 2) | nothing | nothing | Not deductible in France; get a corrected invoice |
| Hotel in Spain, flight, taxi abroad | nothing | nothing | nothing | Taxed where it happens |

These rows reproduce MPP's CA3 template examples (built from the 2026 notice) plus the gift and foreign-VAT rows derived from the rules in `rules-and-sources.md`.

## Consistency rules (from the 2026 form and MPP's checks)

- Each rate line: tax = base x printed rate, to the euro.
- 16 = taxes of 08 to I6 + 15 + 5B; 17 cannot exceed 16. 23 = 19 + 20 + 21 + 22 + 2C; 24 cannot exceed 23.
- B2 without 17, or 17 without B2: inconsistent. A3 without tax on 08, 9B or 09: reverse charge forgotten.
- Self-assessed taxes (A2, A3, B2, B3, B4, imports) = credit of account 4452 for the period, and the same amount is found in 20 or 19 unless deduction is limited.
- Never a negative amount on a line.
- Declaring only the VAT due, or only the deduction, is wrong. Not declaring a VAT you owe but could deduct is fined 5 % of the undeclared deductible amount (CGI art. 1788 A-4, quoted in the 2026 notice), even though the operation is neutral.

## Bookkeeping entries (only if the user asks)

From MPP's VAT reference (PCG accounts). Service from a foreign supplier, 500 EUR:

```
Debit  604 or 6xx   Purchase (net amount)                 500.00
Debit  44566        VAT on other goods and services        100.00
   Credit 401       Supplier                               500.00
   Credit 4452      VAT due, intra-EU / reverse charge     100.00
```

Goods from the EU: same entry with 607 (goods for resale) or 60x; an asset uses 2xx and 44562. On settlement of the return, 4452 is debited with 44571, against 44566, 44562 and 44551 (VAT to pay).

## Sources

- CA3 form 2026: https://www.impots.gouv.fr/sites/default/files/formulaires/3310-ca3-sd/2026/3310-ca3-sd_5377.pdf
- CA3 notice 2026: https://www.impots.gouv.fr/sites/default/files/formulaires/3310-ca3-sd/2026/3310-ca3-sd_5426.pdf
- Import VAT notice: https://www.impots.gouv.fr/sites/default/files/media/1_metier/2_professionnel/EV/2_gestion/210_declarer_payer/tva_a_limportation_-_notice.pdf
