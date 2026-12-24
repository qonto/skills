# 🇫🇷 France — regime: **IR réel + TNS** — EURL à l'IR / EI au réel

> **Not tax, legal or financial advice.** This file is a sourced catalogue of rules the skill
> may *surface*. It never tells the user what to pay, distribute or invest, nor when; every item
> is an angle to discuss with a qualified accountant or tax advisor, who decides.
>
> Loaded when `regime_fiscal == "IR-réel"` **and** `regime_social == "TNS"`.
> Fact-checked 24 December 2026 (2027 values where enacted) — see Verification notes and the
> **Changelog — 2027 update** at the bottom. Advisory; confirm with your accountant.
>
> **LF 2027 status (24 Dec 2026):** PLF 2027 definitively adopted by Parliament on 18 Dec 2026 (texte n° 413, three 49.3), referred to the Conseil constitutionnel on 21 Dec 2026 (n° 2026-919 DC), **not yet promulgated / published in the JO** as of 24 Dec 2026 → under the two-source rule every LF 2027 / LFSS 2027 measure is tagged `⚠️ pending (voted 18 Dec 2026, not promulgated)` until the promulgated text is read — a voted bill, even read on senat.fr, is **not** "adopted" for this pack. Same status for the LFSS 2027 (adopted 18 Dec 2026). Sources: https://www.legifiscal.fr/actualites-fiscales/4798-budget-2027-definitivement-adopte-dernieres-motions-rejetees-calendrier-complet-plf.html · https://hayot-expertise.fr/blog/loi-de-finances-2027-mesures-cles-pme
> *Independent check 24 Dec 2026:* referral confirmed (6 saisines, legifiscal 4801); no Conseil constitutionnel decision (latest published: n° 2026-916 DC of 17 Dec 2026; /decision/2026/2026919DC.htm → 404), no JO publication. LF 2027 content checked on the Sénat texts n° 155 / T.A. 40 / n° 283 (= texte n° 413): https://www.senat.fr/leg/pjl26-283.html
>
> At the **réel**, actual expenses **are** deductible, so the baseline transaction nudges apply.
> But the business is **à l'IR** (transparent: profit = the entrepreneur's taxable income), so
> the **IS / dividends layer drops**. **Reuse `rules-fr-is-tns.md` for the nudges & TNS niches**;
> this pack overrides the corporate layer.

## ✅ KEEP from `rules-fr-is-tns.md`
- Transaction nudges: **frais km, business meals, <500€ immediate deduction, fuel VAT,
  gifts ≤73€, reverse-charge VAT (autoliquidation), hotel VAT, invoice-required**.
- TNS niches: **26 % social abatement, Madelin, PER (TNS ceiling), CFE, JEI/CIR (réel), mécénat**.
- ⚠️ **Key structural note:** in EURL-IR / EI, expenses are deducted on the **BIC/BNC result**,
  and the **gérant/entrepreneur's own "rémunération" is NOT a deductible charge** (it's a share
  of profit) — unlike à l'IS. Don't treat owner draws as deductible.

## 🔴 DROP (do NOT apply at the IR)
- **IS 15 % reduced band** — there is no IS. → https://bofip.impots.gouv.fr/bofip/2062-PGP.html
- **Dividends & the 10 % threshold** — no dividend mechanism at the IR; profit is taxed
  directly at the entrepreneur's IR rate whether withdrawn or not.
- **C10 — article 62 remuneration: 10 % forfait vs frais réels** — do not inherit this
  rule for EURL-IR / EI. Owner draws are not article 62 remuneration; see R2.

## 🎯 ADD (IR-réel / TNS / EI specifics)

### R1 — 26 % TNS social abatement · confidence: high · ✅ confirmed
- 2026 reform: social base = income minus a **26 % flat abatement** (replaces the old
  cotisation-deduction model). Applies to the EURL-IR gérant / EI (TNS).
- **2027**: ✅ still in force; no TNS-contribution measure identified in the LFSS 2027 adopted on
  18 Dec 2026 (⚠️ not promulgated; ✅ independent check 24 Dec 2026: no « L. 131-6 » in Sénat texts
  n° 138 / n° 281; 26 % confirmed on urssaf.fr). Contribution brackets follow **PASS 2027 = €48,900**
  (arrêté 18 Nov 2026, JO 28 Nov 2026 — ✅ service-public A15386) — use the URSSAF simulator for the
  exact 2027 rates.
- **Sources**: https://www.urssaf.fr/accueil/independant/comprendre-payer-cotisations/reforme-cotisations-independants.html ·
  https://www.service-public.gouv.fr/entreprendre/actualites/A15386

### R2 — Owner draws: no article 62 remuneration allowance · confidence: high
- In EURL-IR / EI au réel, the owner's draw is a share of business profit, not
  remuneration taxed under article 62 CGI. **Do not apply the 10 % remuneration
  allowance**, and do not inherit baseline C10. Actual eligible business expenses
  belong in the BIC/BNC result; no additional deduction arises from withdrawing money.
- The cited source covers article 62 remuneration, including EURL opting for **IS**;
  it does not grant this allowance to an EURL remaining at IR or an EI au réel.
- **Source**: https://www.impots.gouv.fr/particulier/questions/je-suis-gerant-dune-societe-puis-je-beneficier-des-frais-reels

### R3 — CSG-CRDS partly deductible · confidence: ⚠️ reform 2026 — do not quote a firm rate
- Part of the CSG paid on TNS activity income is **deductible** from taxable income.
  ⚠️ **The exact deductible fraction is unsettled for 2026**: the classic activity-income figure is
  CSG déductible **6.8 %** (of 9.2 % CSG; + 2.4 % non-deductible + 0.5 % CRDS), but the **2026 social-base
  reform** (unified assiette, 26 % abatement) changes how CSG-CRDS is computed for TNS. Do **not** assert
  a firm rate — confirm with URSSAF/accountant. (Human check 10 July 2026: the automated pass's "5.1 %"
  could not be confirmed on an official source and has been reverted to this ⚠️ note.)
- **Sources**: https://bofip.impots.gouv.fr/bofip/5658-PGP.html ·
  https://www.urssaf.fr/accueil/independant/comprendre-payer-cotisations/reforme-cotisations-independants.html

### R4 — CVAE · confidence: high · ✅ confirmed
- Register at **€152 500** turnover; **no payment below €500 000**. (Same rule as a société.)
- **2027**: ✅ maximum rate **0.28 %**, nil below €500 000 turnover (LF 2025 n° 2025-127 art. 62
  schedule; no LF 2027 change identified). ✅ Independent check 24 Dec 2026 on BOI-CVAE-LIQ-10 (19 Nov
  2025) §30/§60: 0.28 % for 2026 **and 2027**, then 0.19 % (2028), 0.09 % (2029), abolition 2030.
- **Sources**: https://bofip.impots.gouv.fr/bofip/839-PGP.html (BOI-CVAE-LIQ-10 updated 2025-11-19) ·
  https://hayot-expertise.fr/blog/loi-de-finances-2027-mesures-cles-pme

### R5 — IS option (EURL / EI) · confidence: high · ✅ confirmed
- An EURL-IR (or an EI) can **opt for IS**: **3-month** filing window, **5-year** revocation
  lock then irrevocable. If opted → switch to the **`rules-fr-is-tns.md`** pack (or
  `rules-fr-is-assimile.md` if the manager becomes assimilé).
- **Sources**: https://www.impots.gouv.fr/professionnel/questions/je-cree-une-eurl-de-quels-impots-serai-je-redevable ·
  https://bofip.impots.gouv.fr/bofip/822-PGP.html (BOI-IS-CHAMP-40)

### R6 — EI: automatic asset protection (2022 reform) · confidence: high · ✅ confirmed
- For an **EI**, professional and personal assets are **separated by law** since 15/02/2022 —
  personal property is protected from professional creditors (no EIRL needed).
- **Source**: https://www.impots.gouv.fr/professionnel/questions/quest-ce-que-le-statut-unique-de-lentrepreneur-individuel

### R7 — Micro <-> réel thresholds · confidence: high · ✅ confirmed
- Above **€203 100** (commerce) / **€83 600** (services/BNC) for **2 consecutive years** →
  the micro option is lost (réel becomes mandatory). Below, a switch to micro may be simpler.
  Valid for 2026, 2027, and 2028 (✅ unchanged for 2027, service-public page verified 13 May 2026;
  ✅ re-read 24 Dec 2026, independent check).
- **Source**: https://entreprendre.service-public.gouv.fr/vosdroits/F23267

### R8 — TVA : fin du régime simplifié (CA12) au 1er janvier 2027 · confidence: high · ✅ adopted
- An EI / EURL-IR previously under the **régime simplifié d'imposition** (annual CA12 + July/Dec
  instalments) is switched **automatically** by the DGFiP to the **réel normal** from 1 Jan 2027
  (LF 2025 art. 38): **quarterly CA3** if turnover N-1 ≤ €1 M (€1.1 M in-year), monthly above or on
  option; last CA12 for FY closed 31 Dec 2026 due **4 May 2027**; no July/Dec 2027 instalments for
  calendar-year firms. The franchise en base is unaffected; farmers (RSA) are excluded. The
  **profit** regime (réel simplifié BIC/BNC) is not touched.
- **E-invoicing**: reception mandatory since **1 Sep 2026**; **emission + e-reporting from 1 Sep 2027**
  for PME/micro (loi 2023-1322 art. 91 III: a decree may defer to 1 Dec 2027 at the latest — none issued as of
  24 Dec 2026; Légifrance JORFARTI000048727444 · impots.gouv.fr « Je passe à la facturation électronique »).
- ✅ Independent check 24 Dec 2026: every figure above (1 M€ / 1,1 M€, CA3 trimestrielle/mensuelle, CA12
  4 May 2027, no July/Dec 2027 instalments for calendar-year firms, e-reporting 1 Sep 2027) re-read on
  the impots.gouv.fr page (published 22 Sep 2026).
- **Source**: https://www.impots.gouv.fr/actualite/le-regime-simplifie-dimposition-la-tva-est-supprime-compter-du-1er-janvier-2027

## ⚠️ To verify
- Exact **mileage barème** and **PER (TNS) ceiling** (see the baseline `rules-fr-is-tns.md`): as of
  24 Dec 2026 the 2027 barème is **not published** (2023 arrêté still the only BOFiP table; the +10 %
  floor voted at the Assembly fell on 4 Nov 2026); the PER ceiling follows the PASS N-1 rule — **€37,680 for 2026
  contributions, €38,448 for 2027 contributions** (impots.gouv.fr + BOI-IR-BASE-20-50-20 § 80 — ✅ verified 24 Dec
  2026, independent check); €39,120 only in 2028.
- **ACRE** for an EI / EURL-IR created from **1 Jan 2026**: exemption capped at **25 %**, request within
  60 days (LFSS 2026 art. 23, décret n° 2026-69 du 6 Feb 2026).
  → https://entreprendre.service-public.gouv.fr/actualites/A18795

## Verification notes (10 July 2026)

**Summary (incl. human Opus pass 10 July 2026):**
- Figures checked: 7 quantitative/legal claims (R1–R7)
- Confirmed on official sources: 6
- Corrected: 0 (see below)
- Unconfirmed / softened: 1 (R3 CSG)

**⚠️ Correction proposed by the automated (haiku) pass — REVERTED:**
- The automated pass changed R3 CSG deductible from 6.8% to "5.1% (total 7.5%)". The human (Opus)
  pass could **not** confirm "5.1%" on any official source, and the 2026 assiette reform makes the
  TNS activity-income figure unsettled → R3 is now marked **⚠️ (no firm rate)**. Neither 6.8% nor 5.1%
  is asserted; the classic 6.8% is noted as the *replacement-income* figure.

**Official sources consulted:**
- https://www.urssaf.fr/accueil/independant/comprendre-payer-cotisations/reforme-cotisations-independants.html (26% abatement, TNS reform)
- https://www.impots.gouv.fr/particulier/questions/je-suis-gerant-dune-societe-puis-je-beneficier-des-frais-reels (article 62 remuneration scope; not EURL-IR/EI owner draws)
- https://bofip.impots.gouv.fr/bofip/5658-PGP.html (CSG deductibility for earned income)
- https://bofip.impots.gouv.fr/bofip/839-PGP.html (CVAE thresholds, updated 2025-11-19)
- https://bofip.impots.gouv.fr/bofip/822-PGP.html (IS option terms)
- https://www.impots.gouv.fr/professionnel/questions/quest-ce-que-le-statut-unique-de-lentrepreneur-individuel (EI asset protection since 2022-02-15)
- https://entreprendre.service-public.gouv.fr/vosdroits/F23267 (micro thresholds for 2026–2028)

**Residual risk:**
- The 2026 social contribution reform (26% abatement replacing contribution deductions) is still being implemented. CSG deductibility may be affected by decree changes in April 2026 when the 2025 income declaration campaign opens. Recommend re-verification when Q2 2026 URSSAF/BOFIP guidance is published.
- PER (TNS) ceiling and mileage barème for 2026 remain unchecked; refer to `rules-fr-is-tns.md` for these figures.

**Security review correction (7 October 2026):** R2 previously granted an article 62
10% remuneration allowance in the IR-réel pack. The cited source limits that treatment
to qualifying remuneration, including EURL opting for IS. R2 now excludes owner draws,
and baseline C10 is explicitly dropped; the July claim of confirmation was incorrect.

## Changelog — 2027 update (24 Dec 2026)

| Item | 2026 → 2027 | Status | Source |
|---|---|---|---|
| Header | LF 2027 / LFSS 2027 status banner (adopted 18 Dec 2026, not promulgated) — verified 24 Dec 2026 (independent check): no CC decision, no JO | pending (voted 18 Dec 2026, not promulgated) | assemblee-nationale.fr dossier PLF 2027 · legifiscal.fr/actualites-fiscales/4798 · 4801 · conseil-constitutionnel.fr |
| R1 26 % abatement | in force 2027; PASS 2027 €48,900 — verified 24 Dec 2026 on urssaf.fr + entreprendre.service-public F23890 (8 Oct 2026); PASS on A15386 + legisocial 8273 | unchanged / adopted (PASS) | urssaf.fr · F23890 · A15386 · legisocial 8273 |
| R3 CSG | still ⚠️ no firm rate (no new official guidance found) | pending | — |
| R4 CVAE | 2027 max rate 0.28 %, nil < €500 k added — verified 24 Dec 2026 (independent check) on BOI-CVAE-LIQ-10 §60 | adopted (LF 2025 art. 62) | BOI-CVAE-LIQ-10 · hayot-expertise.fr |
| R7 micro thresholds | €203 100 / €83 600 unchanged (2026–2028) — verified 24 Dec 2026 on BOI-BAREME-000044 (19 Aug 2026) + impots.gouv.fr FAQ (14 Oct 2026) | unchanged | BOI-BAREME-000044 · impots.gouv.fr · F23267 |
| R8 (new) | RSI TVA abolished 1 Jan 2027 → CA3; last CA12 4 May 2027; e-invoicing 1 Sep 2027 — verified 24 Dec 2026 | adopted (LF 2025 art. 38; loi 2023-1322 art. 91 III) | impots.gouv.fr actualité 22 Sep 2026 · hayot-expertise.fr · Légifrance JORFARTI000048727444 |
| To verify | barème km 2027 not published; PER corrected to PASS N-1 rule (€37,680 for 2026, €38,448 for 2027); ACRE 25 % cap — verified 24 Dec 2026 (independent check): BOI-BAREME-000001 v. 20/07/2023 still live, no barème provision in LF 2027 texts; A18795 + urssaf.fr for ACRE | pending / adopted | BOI-BAREME-000001 · legifiscal 4691 · A18795 |

**Re-confirmed unchanged on an official page (24 Dec 2026):** 26 % abatement (F23890); CVAE 0,28 % (BOI-CVAE-LIQ-10);
micro thresholds (BOI-BAREME-000044); RSI TVA abolition (impots.gouv.fr); e-invoicing calendar (impots.gouv.fr + Légifrance).
**Not confirmed for 2027:** CSG deductible fraction (R3), barème kilométrique 2027, exact 2027 TNS contribution rates
(URSSAF simulator). **Already wrong for 2026 (fixed):** the "PER 2027 €39,120" line — the ceiling uses PASS N-1.
