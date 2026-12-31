# Figures you may quote, with their source

Use these only to explain a result in words. For any computation, call the calculator for the right year: it carries the same values and returns the ones it used. A year missing from a table means the value was not published or not checked for that year: say so, never carry a value over silently.

Values checked by Ma Ptite Paperasse on official sources in 2026 (dates per block below). Finance laws change them; the calculators are updated first.

## Corporate tax (impôt sur les sociétés)

| | 2025 | 2026 |
|---|---|---|
| Normal rate | 25 % | 25 % |
| Reduced rate (PME) | 15 % | 15 % |
| Profit taxed at the reduced rate | up to 42,500 EUR | up to 42,500 EUR |
| Turnover cap for the reduced rate | 10,000,000 EUR | 10,000,000 EUR |
| Share of capital held by individuals | at least 75 % | at least 75 % |
| No instalments if previous corporate tax is at most | 3,000 EUR | 3,000 EUR |

Reduced rate also requires a fully paid-up share capital. The cap stayed at 42,500 EUR for 2026: an amendment raising it was not kept in the final finance law (loi n° 2026-103 du 19/02/2026). No 2027 values yet.

Source: CGI art. 219, I-b, https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000046868562 ; instalments: CGI ann. III art. 359. Checked 2026-10-07.

## Flat tax on dividends and interest (PFU)

| | 2025 | 2026 |
|---|---|---|
| Total | 30 % | 31.4 % |
| of which income tax | 12.8 % | 12.8 % |
| of which social levies | 17.2 % | 18.6 % |

The 2026 increase comes from the CSG on capital income (LFSS 2026). Option for the income tax scale instead: `calculer_dividendes` with `tmi` compares both.

Source: https://entreprendre.service-public.gouv.fr/actualites/A18796 . Checked 2026-07-03.

## Dividends and interest of a TNS manager (SARL, EURL, SELARL)

The part of dividends and current account interest received by the majority manager (with spouse or partner and minor children) above **10 %** of the share capital, share premiums and current account balances bears social contributions. Applies to dividends paid in 2025 and 2026. Not to a SAS/SASU president.

Source: CSS art. L. 136-3, II 2° ; https://entreprendre.service-public.gouv.fr/vosdroits/F32963 . Checked 2026-09-15.

## Shareholder current account: maximum deductible rate

Rate of the band of closing dates that contains the closing date, for twelve-month years. Always use `calculer_taux_compte_courant_associe`: it reads the published table and refuses dates not published yet. For reference, a few published bands:

| Closing date | Max rate |
|---|---|
| 31/12/2024 to 30/01/2025 | 5.75 % |
| 30/06/2025 to 30/07/2025 | 5.16 % |
| 31/12/2025 to 30/01/2026 | 4.55 % |
| 30/06/2026 to 30/07/2026 | 4.33 % |
| 31/08/2026 to 29/09/2026 | 4.33 % |
| 30/09/2026 to 30/10/2026 | 4.40 % |
| 31/10/2026 to 29/11/2026 | 4.43 % |
| 30/11/2026 to 30/12/2026 | 4.45 % (last band published at the time of writing) |

Closing dates after the last published band have no rate yet: say so, the rate comes out after the period. A closing on 31/12/2026 falls in the band 31/12/2026 to 30/01/2027, expected around February 2027. Deduction also requires a fully paid-up share capital.

Source: CGI art. 39, 1-3° ; BOI-BIC-CHG-50-50-30, https://bofip.impots.gouv.fr/bofip/5505-PGP.html/identifiant=BOI-BIC-CHG-50-50-30-20261125 . Checked 2026-11-29.

## Mileage allowance scale, cars

Formula applied to the total yearly business distance d (km). Same values for trips in 2025 and 2026 (scale frozen since 2023). Fiscal horsepower capped at 7 CV. Fully electric vehicle: plus 20 %.

| Power | up to 5,000 km | 5,001 to 20,000 km | over 20,000 km |
|---|---|---|---|
| 3 CV and less | d x 0.529 | d x 0.316 + 1,065 | d x 0.37 |
| 4 CV | d x 0.606 | d x 0.34 + 1,330 | d x 0.407 |
| 5 CV | d x 0.636 | d x 0.357 + 1,395 | d x 0.427 |
| 6 CV | d x 0.665 | d x 0.374 + 1,457 | d x 0.447 |
| 7 CV and more | d x 0.697 | d x 0.394 + 1,515 | d x 0.47 |

Motorbikes and mopeds have their own scale: use `calculer_indemnites_kilometriques`.

Source: BOI-BAREME-000001, https://bofip.impots.gouv.fr/bofip/2185-PGP.html (order of 27 March 2023). Checked 2026-07-18.

## Low-value equipment

Equipment, furniture and software with a unit value of at most **500 EUR excluding VAT** can be expensed in the year of purchase (administrative tolerance). Value for 2026 in our table; the tolerance is not year-specific in the doctrine.

Source: BOI-BIC-CHG-20-30-10 § 20 to 40, https://bofip.impots.gouv.fr/bofip/2109-PGP.html . Checked 2026-10-19.

## Passenger cars: depreciation cap by CO2 (2026)

Depreciation (or the depreciation share of a lease) is deductible only on the purchase price including VAT up to:

| CO2 (WLTP), g/km | Cap |
|---|---|
| under 20 | 30,000 EUR |
| 20 to 49 | 20,300 EUR |
| 50 to 160 | 18,300 EUR |
| over 160 | 9,900 EUR |

Vehicles with NEDC values have other bands: ask `poser_une_question_a_marguerite`.

Source: CGI art. 39-4 ; BOI-BIC-AMT-20-40-50, https://bofip.impots.gouv.fr/bofip/4582-PGP.html/identifiant=BOI-BIC-AMT-20-40-50-20191218 . Checked 2026-09-13.

## Fees paid to third parties (DAS2)

| | 2024 | 2025 | 2026 |
|---|---|---|---|
| Declare if paid to one beneficiary in the year more than | 2,400 EUR | 2,400 EUR | 2,400 EUR |

Once over the threshold, the whole amount is declared.

Source: CGI art. 240 ; https://bofip.impots.gouv.fr/bofip/8661-PGP.html/identifiant=BOI-BIC-DECLA-30-70-20-20250212 . Checked 2026-07-03.

## VAT returns: 2026 and 2027

| | 2026 | 2027 |
|---|---|---|
| Simplified regime (annual CA12) | exists, if VAT due the year before is under 15,000 EUR | abolished on 1 January 2027 (loi n° 2025-127, art. 38) |
| Quarterly CA3 instead of monthly | if VAT due is under 4,000 EUR a year | of right if turnover is at most 1,000,000 EUR the previous calendar year and 1,100,000 EUR in the current year |

For a non-calendar fiscal year on the simplified regime on 31/12/2026, the regime ends for operations after the closing of the year that includes 31/12/2026.

Source: https://entreprendre.service-public.gouv.fr/vosdroits/F23566 (loi n° 2025-127, art. 38). Checked 2026-09-14 and 2026-10-27.

## Deadlines

Do not quote generic dates. Call `obligations_par_forme` with the legal form, `regime_fiscal: "IS"`, the closing date and the year after closing: it returns the tax return deadline (paper and online, online being mandatory for companies at corporate tax), the approval of accounts and the filing of accounts.
