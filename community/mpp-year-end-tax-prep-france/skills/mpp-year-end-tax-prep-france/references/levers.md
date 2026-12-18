# Levers before closing

Each lever: when it applies, what to do, how to size it, the deadline, the rule and its official source. Figures quoted in text come from `figures.md`; amounts at stake come from the calculators at run time.

Sizing rule for any deduction: `calculer_impot_societes` on the result before the lever, minus `calculer_impot_societes` on the result after it. For the pay mix, the difference of net in pocket returned by `comparer_salaire_dividendes`.

**Loss year** (estimated result zero or negative): corporate tax is 0, so every IS difference is 0 and a deduction only grows the loss carried forward. Skip lever 1 (no distributable profit) and lever 3 (costly, see below). Rank what is left by what it brings the director personally: lever 2 first (tax-free reimbursements), then cut-off and housekeeping. Never show "0 EUR saved" as a lever.

---

## 1. Director pay vs dividends

**Applies to**: every company in scope with a director who is also a shareholder, and a positive estimated result. In a loss year, skip it: `comparer_salaire_dividendes` returns zeros and no dividend can be paid.

**What it is**: pay is deductible from the company's result and bears social contributions; dividends are paid out of the profit left after corporate tax and bear the flat tax (PFU) or, on option, the income tax scale. The best split depends on the result, the legal form and the household. `comparer_salaire_dividendes` returns IS, contributions, income tax and net in pocket for each split, plus retirement quarters.

**What to do**: compare the current pay plan (from step 2) with the split the calculator finds best, and with a split close to it that keeps some salary (protection, retirement quarters; the tool shows them). If the user wants to change the pay for this year, the decision must be taken and dated before the closing date by the body named in the articles (president's pay in a SAS/SASU, managers' pay in a SARL/EURL), and the amount booked for this year.

**Watch**:
- SAS/SASU president: assimilated employee, contributions on pay, none on dividends (the tool's note: all-dividends builds no retirement and no protection).
- SARL/EURL majority or sole-shareholder manager (TNS): dividends and current account interest above 10 percent of the share capital, share premium and current account balances bear social contributions. Pass `capital_et_cca` so the tool applies it.
- Dividends are voted when the accounts are approved, after closing: give the approval deadline from `obligations_par_forme`. They are not a before-closing action, the split decision is.
- A bonus decided before closing but paid after it: ask `poser_une_question_a_marguerite` how to book it for this case before relying on it.

**Act before**: the closing date (pay decision), then the approval date (dividends).

**Rule and source**:
- Flat tax rates by year: https://entreprendre.service-public.gouv.fr/actualites/A18796
- Dividends taxation for shareholders: https://entreprendre.service-public.gouv.fr/vosdroits/F32963
- TNS 10 percent threshold: CSS art. L. 136-3, II 2° (see `figures.md`, source list of the distributions block).

---

## 2. Expenses the company forgot to record

**Applies to**: almost always. This is often the largest easy lever for a small company.

### 2a. Mileage allowance (indemnités kilométriques)

**When**: the director (or an employee) used a personal vehicle for business trips and the company has not reimbursed them. Never for a company-owned vehicle.

**What to do**: rebuild the trip log (date, purpose, from and to, kilometres) for the year, compute with `calculer_indemnites_kilometriques` (`annee` = year of the trips, fiscal horsepower capped at 7 CV for cars, `electrique` if 100 percent electric), and book the reimbursement as an expense of the year. Tolls and parking are reimbursed on top, on receipts. No VAT to recover on the allowance.

**Requires**: a real trip log (date, purpose, from and to, kilometres) and the vehicle registration document (carte grise) for the horsepower. No log, no allowance: a rebuilt log must match real trips (calendar, client visits, invoices), never invented ones.

**Size** it two ways, and show both:
- for the company: the IS difference (`calculer_impot_societes` before and after). Often small, and 0 in a loss year;
- for the director: the allowance itself, paid to him tax-free and without social contributions, because it reimburses real costs on justified trips (it is not pay). This is usually the figure that matters to a small company owner.

**Cash short?** The allowance can be booked at closing as owed to the director (expense report payable) or credited to his shareholder current account, and paid when the cash allows. It is still an expense of the year.

**Act before**: the closing date for the log and the expense report; payment can come later.

**Rule and source**: scale published by the tax administration, https://bofip.impots.gouv.fr/bofip/2185-PGP.html (BOI-BAREME-000001, scale frozen since the order of 27 March 2023).

### 2b. Expenses paid personally, supplier invoices not received

**What to do**: list business expenses the director paid with a personal card (expense report with receipts) and services already used but not invoiced yet (accountant, utilities, freelancers, subscriptions billed in arrears). Book them as expenses of the year (expense reports, invoices to receive). As for mileage, the reimbursement is tax-free for the director and can be booked as owed (or credited to the current account) when cash is short.

**Why before closing**: a charge belongs to the year it relates to. An expense forgotten in this year cannot simply be deducted next year: the only route is a corrective return for this year.

**Rule and source**: BOI-BIC-CHG-10-30-10, § 10 and § 80, https://bofip.impots.gouv.fr/bofip/1837-PGP.html

---

## 3. Shareholder current account interest

**Applies to**: a shareholder lent money to the company (credit balance on the current account), the company does not pay interest on it yet, **and the estimated result is positive**.

**Skip when the result is zero or negative.** The interest saves no corporate tax (there is none), and the shareholder pays the flat tax on it: money leaves the company and part of it goes to the tax office for nothing. Say so in the "also checked" line.

**Warn when corporate tax is at the reduced rate.** At the reduced rate, each euro of interest saves the reduced rate of corporate tax, while the shareholder pays the flat tax on it, which is higher (rates in `figures.md`). Paid as interest rather than left in the company, the money is taxed more overall. It can still make sense if the shareholder wants cash out without a dividend, or compared with a dividend taken anyway: state the comparison, do not recommend it as a saving.

**What it is**: interest paid to a shareholder is deductible within a maximum rate that depends on the closing date (table published by the tax administration for twelve-month years), and only if the share capital is fully paid up. The shareholder is taxed on the interest received (flat tax by default). So compared with leaving the cash in the company, it costs the shareholder tax; compared with taking the same money as dividends, it saves the corporate tax on it.

**What to do**:
- `calculer_taux_compte_courant_associe` with `date_cloture`, `date_ouverture` and `solde_moyen`. It returns the maximum rate and the deductible interest cap.
- If the tool says the rate for this closing date is not published yet: say so, do not use another band. The rate is published after the period closes; the interest can be computed and booked once it is out, before the accounts are finalised.
- Put the interest in writing (a current account agreement or a shareholders' decision stating the rate). In a SAS, an agreement with the president or with a shareholder holding more than 10 percent of the voting rights is a regulated agreement (C. com. art. L. 227-10); in a SARL, one with a manager or a shareholder (art. L. 223-19). Ask `poser_une_question_a_marguerite` if the procedure is unclear for this company.
- SARL/EURL TNS: the interest counts in the 10 percent threshold of lever 1.

**Size**: the IS difference on the interest (two `calculer_impot_societes` calls), then the flat tax the shareholder pays on it (`calculer_dividendes` is not the right tool for interest: state the flat tax rate from `figures.md`, labelled indicative). Show the net: IS saved minus flat tax paid. When it is negative, say the lever costs money.

**Rate not out yet**: for a closing on 31 December 2026, the band that contains it (31/12/2026 to 30/01/2027) is published only after the period, around February 2027. The tool refuses it until then: say so, and give the last published bands from `figures.md` for an order of magnitude only.

**Act before**: the agreement before closing if possible; the amount once the rate is published.

**Rule and source**: CGI art. 39, 1-3°; BOI-BIC-CHG-50-50-30, https://bofip.impots.gouv.fr/bofip/5505-PGP.html/identifiant=BOI-BIC-CHG-50-50-30-20261125

---

## 4. Equipment: expense or capitalise

**Applies to**: purchases of equipment, furniture or software found in step 3.

**What it is**: an item whose unit value is at most the low-value threshold excluding VAT (see `figures.md`) can be expensed in full in the year of purchase (administrative tolerance). Above it, the item is an asset: only depreciation from the date it is put into service is deductible this year.

**What to do**:
- For each item above the threshold, `calculer_amortissement` (`lineaire`, value HT, usual duration, `date_mise_en_service`, `date_cloture`). Show this year's charge: an asset bought in the last weeks gives a small deduction this year.
- For items at or under the threshold, check they were not capitalised by mistake.
- Passenger cars: depreciation is deductible only up to a cap set by CO2 emissions (see `figures.md`); the excess is added back.

**Size**: this year's depreciation or expense, then the IS difference.

**Warning to state**: buying something you do not need to save tax always costs more than it saves. The saving is at most the corporate tax rate on the price.

**Act before**: the closing date (put into service before it).

**Rule and source**: low-value items, BOI-BIC-CHG-20-30-10 § 20 to 40, https://bofip.impots.gouv.fr/bofip/2109-PGP.html ; passenger cars, CGI art. 39-4 and BOI-BIC-AMT-20-40-50, https://bofip.impots.gouv.fr/bofip/4582-PGP.html/identifiant=BOI-BIC-AMT-20-40-50-20191218

---

## 5. Doubtful client invoices

**Applies to**: unpaid client invoices well past due, with a dispute, a reminder left unanswered, or a client in insolvency proceedings.

**What it is**: a provision (dépréciation) for a probable loss on a receivable is deductible if the loss is probable at closing and documented (formal reminders, dispute, proceedings). It is computed on the amount excluding VAT.

**What to do**: list unpaid invoices by age from `list_client_invoices`. For the doubtful ones, send or keep the formal reminder before closing, then book the provision for the probable loss.

**Size**: provision amount, then the IS difference.

**Act before**: the closing date (the evidence must exist at closing).

**Rule and source**: CGI art. 39, 1-5°. No link in our verified source list: route the detailed conditions to `poser_une_question_a_marguerite`.

---

## 6. Conditions of the reduced corporate tax rate

**Applies to**: every company in scope with a positive result.

**What it is**: the reduced rate applies to the first slice of profit (see `figures.md`) if turnover is under the cap, the share capital is fully paid up, and at least 75 percent of it is held by individuals (directly or through companies that meet the same conditions).

**What to do**: check the three conditions with the user's answers. If capital is not fully paid up, say the reduced rate is at risk and ask `poser_une_question_a_marguerite` when the condition is assessed for this company. Run `calculer_impot_societes` with and without `detention_pp` to show what is at stake.

**Rule and source**: CGI art. 219, I-b, https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000046868562

---

## 7. Cut-off items (corrections, not savings)

These change the estimate; they are not choices. Present them as "what the full accounts will add or remove", so the user is not surprised.

- **Prepaid subscriptions and insurance** (charges constatées d'avance): the share covering months after closing is removed from this year's expenses. Raises the result.
- **Platform sales paid after closing** (Apple, Google Play, marketplaces): the sales of the last weeks of the year are paid about a month later. They are revenue of this year; the payout received early in this year for last year's sales is not.
- **Unpaid client invoices**: revenue of the year of delivery or completion, paid or not. Raises the result compared with the bank view. Source: CGI art. 38, 2 bis, https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051203585 ; BOI-BIC-BASE-20-10, https://bofip.impots.gouv.fr/bofip/6391-PGP.html
- **Revenue invoiced in advance** (produits constatés d'avance): the share for work done after closing moves to next year. Lowers the result.
- **Unpaid supplier invoices and invoices to receive**: expenses of the year (lever 2b). Lower the result.

---

## 8. Housekeeping before closing

One line each, only if relevant:

- **Fees paid to third parties (DAS2)**: fees, commissions and similar amounts paid to one beneficiary above the yearly threshold (see `figures.md`) must be declared, the whole amount. List the beneficiaries from Qonto. Source: https://bofip.impots.gouv.fr/bofip/8661-PGP.html/identifiant=BOI-BIC-DECLA-30-70-20-20250212
- **VAT from 1 January 2027**: the simplified VAT regime (annual CA12 return and half-yearly instalments) is abolished on 1 January 2027 (loi n° 2025-127, art. 38). Returns become monthly CA3, or quarterly CA3 when turnover is under the threshold in `figures.md`. A company on the simplified regime should plan its 2027 calendar now. Source: https://entreprendre.service-public.gouv.fr/vosdroits/F23566
- **Corporate tax instalments**: none are due when the previous year's corporate tax is under the threshold in `figures.md`; otherwise check what was paid against the estimate, the balance is due after closing.
- **Receipts**: every expense in the estimate needs its receipt. Give the total (and count) of debits without an attachment from step 4, not names: an expense without a receipt can be rejected in an audit. Fix it before closing, while suppliers still answer.
