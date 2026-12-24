# 🇫🇷 France — Micro / auto-entrepreneur — tax rules

> **Not tax, legal or financial advice.** This file is a sourced catalogue of rules the skill
> may *surface*. It never tells the user what to pay, distribute or invest, nor when; every item
> is an angle to discuss with a qualified accountant or tax advisor, who decides.
>
> Country+regime file loaded when `regime_fiscal == "micro"` (auto-entrepreneur, micro-EI,
> micro-EURL). Fact-checked 24 December 2026 (2027 values where enacted) — see Verification
> notes and the **Changelog — 2027 update** at the bottom. Advisory; confirm with your accountant.
> Rule descriptions keep French legal terms; structure is English.
>
> **LF 2027 status (24 Dec 2026):** PLF 2027 definitively adopted by Parliament on 18 Dec 2026 (texte n° 413, three 49.3), referred to the Conseil constitutionnel on 21 Dec 2026 (n° 2026-919 DC), **not yet promulgated / published in the JO** as of 24 Dec 2026 → under the two-source rule every LF 2027 / LFSS 2027 measure is tagged `⚠️ pending (voted 18 Dec 2026, not promulgated)` until the promulgated text is read — a voted bill, even read on senat.fr, is **not** "adopted" for this pack. Same status for the LFSS 2027 (adopted 18 Dec 2026). Sources: https://www.legifiscal.fr/actualites-fiscales/4798-budget-2027-definitivement-adopte-dernieres-motions-rejetees-calendrier-complet-plf.html · https://hayot-expertise.fr/blog/loi-de-finances-2027-mesures-cles-pme
> *Independent check 24 Dec 2026:* referral confirmed (6 saisines, legifiscal 4801); no Conseil constitutionnel decision (latest published: n° 2026-916 DC of 17 Dec 2026; /decision/2026/2026919DC.htm → 404), no JO publication. LF 2027 content checked on the Sénat texts n° 155 / T.A. 40 / n° 283 (= texte n° 413): https://www.senat.fr/leg/pjl26-283.html
> For micro the 2027 picture is **stable**: ceilings, abattements, VFL rates, micro-social rates and
> franchise-TVA thresholds are all **unchanged** for 2027; what changes is **ACRE (25 % from
> 1 Jul 2026)**, the **VFL income ceiling** (corrected below) and **e-invoicing emission (1 Sep 2027)**.
>
> ⚠️ **Flat-abatement regime.** In micro, deemed expenses are a fixed % of turnover — the
> founder **cannot** deduct actual costs. So the baseline (`rules-fr-is-tns.md`) expense &
> VAT-reclaim nudges **do NOT apply**. Use the packs below instead.

## Contents

- **🔴 Do NOT propose** — inapplicable to micro (say so plainly).
- **🔔 Micro nudges** — the few that DO apply (VAT reverse-charge, thresholds, e-invoicing).
- **🎯 Micro items to activate** — VFL, ACRE, CFE relief.
- **📅 Thresholds & figures (2026 → 2027)**.
- **⚠️ To verify**.

---

## 🔴 DO NOT PROPOSE (inapplicable to micro)

Say plainly: *"You're on the micro regime — your expenses are already covered by the
{71/50/34}% abatement, so per-expense deductions don't apply."*

- **Frais réels of any kind** — mileage (km), business meals, equipment <500€, fuel,
  home office, supplies. The abattement replaces them; **0 % actual deduction**.
  → https://entreprendre.service-public.gouv.fr/vosdroits/F23267
- **Amortissement** (depreciation of equipment/vehicles) — not allowed.
- **Deficit** — no loss carry-forward/offset.
- **VAT reclaim / recoverable VAT** — under franchise en base, no input VAT is deductible
  and no VAT is charged (mention *"TVA non applicable, art. 293 B du CGI"*).
  → https://bofip.impots.gouv.fr/bofip/1079-PGP.html
- **IS-only niches** — 15 % IS band, JEI (IS exemption), CIR/CII, dividends 10 % threshold,
  redevance domicile as a company charge — a micro is not an IS company.

## 🔔 MICRO NUDGES (the ones that DO apply)

### M1 — 🔥 Reverse-charge VAT on foreign services — **applies EVEN under franchise en base**
- **Trigger**: paying a foreign service provider (Anthropic Ireland, Vercel US, AWS, Google…).
- **Nudge**: *"Even VAT-exempt (franchise en base), you MUST self-liquidate (autoliquidation)
  the VAT on services bought from abroad — **any amount** for intra-EU/foreign services —
  get an intra-community VAT number and declare it (CA3). Most auto-entrepreneurs miss this."*
- Goods from the EU: reverse-charge only above **€10 000/yr**.
- **Sources**: https://www.impots.gouv.fr/professionnel/prestations-entre-assujettis ·
  https://www.impots.gouv.fr/professionnel/questions/je-suis-micro-entrepreneur-ou-la-tete-dune-micro-entreprise-ai-je-des

### M2 — Approaching the micro CA ceiling
- **Trigger**: cumulative turnover nearing the ceiling.
- **Nudge**: *"Watch the micro ceiling — 2 consecutive years over and you switch to régime
  réel automatically."* Ceilings 2026 **and 2027** (triennial values valid 2026–2028): ✅ **€203 100**
  (vente/commerce/hébergement), ✅ **€83 600** (services BIC / BNC, including meublé de tourisme **classé**),
  ✅ **€15 000** (meublé de tourisme **non classé**, micro-**fiscal** threshold only — the auto-entrepreneur /
  micro-social status is closed to that activity since 2026, see Thresholds) — ✅ re-read 24 Dec 2026 on F23267
  (independent check).
- **Sources**: https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/toutes-les-actualites/2026--modification-des-seuils-de.html ·
  https://entreprendre.service-public.gouv.fr/vosdroits/F23267 (verified 13 May 2026) ·
  https://www.legisocial.fr/reperes-sociaux/cotisations-sociales-auto-entrepreneurs-2027.html

### M3 — Approaching the franchise-en-base VAT threshold
- **Nudge**: *"Cross the franchise threshold and you must charge VAT — immediately if you
  pass the higher limit mid-year."* 2026 **and 2027**: ✅ goods **€85 000** (majoré €93 500); ✅ services
  **€37 500** (majoré €41 250) — art. L. 233-9 CIBS.
- **Reform status**: the single **€25 000** threshold voted in LF 2025 was suspended, then **abrogated by
  loi n° 2025-1044 du 3 novembre 2025** (loi Midy); LF 2026 did not reinstate it (the €37 500 single-threshold
  article 25 of PLF 2026 was rejected by the Senate) and the LF 2027 text adopted on 18 Dec 2026 contains
  **no franchise-threshold measure** (✅ independent check 24 Dec 2026: no « 293 B » / « L. 233-9 » in
  the Sénat texts n° 155, T.A. 40, n° 283; F21746 (verified 1 Jan 2026) states the €25 000 threshold was
  abandoned). ✅ Closed for 2027.
- **Sources**: https://entreprendre.service-public.gouv.fr/vosdroits/F21746 ·
  https://www.vie-publique.fr/loi/298841-loi-midy-du-3-novembre-2025-tva-auto-entrepreneurs-abrogation-reforme ·
  https://www.legisocial.fr/reperes-sociaux/cotisations-sociales-auto-entrepreneurs-2027.html

### M4 — E-invoicing applies even to franchise (reception since 1 Sep 2026, emission 1 Sep 2027)
- **Nudge**: *"Even VAT-exempt, the e-invoicing reform applies — you must be able to **receive**
  electronic invoices since **1 September 2026**, and **issue** them (B2B, via a plateforme agréée) plus
  e-reporting from **1 September 2027**."*
- **2027 status**: ✅ calendar unchanged (loi n° 2023-1322 art. 91 III: « à compter du 1er septembre 2027 … un décret peut
  fixer une date ultérieure, qui ne peut être postérieure au 1er décembre 2027 »). A decree may defer the PME/micro
  emission deadline to **1 Dec 2027 at the latest** — none issued as of 24 Dec 2026. The Assembly amendment
  exempting micro/PME (I-3426, 3 Nov 2026) **fell** with the rejection of the PLF 2027 first part on 4 Nov 2026
  and is absent from the final text. ✅ Independent check 24 Dec 2026: impots.gouv.fr (22 Sep 2026) confirms
  e-reporting for PME/micro from 1 Sep 2027.
- **Sources**: https://www.impots.gouv.fr/professionnel/questions/franchise-en-base-micro-entrepreneur-ou-auto-entrepreneur-suis-je-concerne ·
  https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000048727444 (LF 2024 art. 91) ·
  https://www.impots.gouv.fr/je-passe-la-facturation-electronique (reception effective since 1 Sep 2026) ·
  https://www.legifiscal.fr/actualites-fiscales/4718-facturation-electronique-assemblee-vote-moratoire-pme-absence-portail-public.html ·
  https://hayot-expertise.fr/blog/loi-de-finances-2027-mesures-cles-pme

## 🎯 MICRO ITEMS TO ACTIVATE

### MC1 — Versement forfaitaire libératoire (VFL) — confidence: high
- Optional: pay income tax as a flat % of turnover instead of the barème: ✅ **1 %** (commerce),
  ✅ **1,7 %** (BIC services), ✅ **2,2 %** (BNC). Worth it if your marginal IR rate is higher.
- **Rates 2027**: ✅ unchanged 1 % / 1,7 % / 2,2 % (CGI art. 151-0).
- **Condition — ✅ CORRECTED 24 Dec 2026**: household RFR of year **N-2** must not exceed the upper limit of
  the 2nd IR bracket of year N-1. **Option for 2026 (RFR 2024): €29 315 per share** — couple €58 630;
  couple +1 child €73 287,50; couple +2 children €87 945 (service-public, verified 13 May 2026). The
  pack's earlier "€29 579 (2026)" was wrong for 2026. **Option for 2027 (RFR 2025): €29 579 per share**
  (upper limit of the 2nd bracket of the 2026 barème on 2025 income) — ✅ **confirmed 24 Dec 2026
  (independent check)** by the URSSAF auto-entrepreneur page: "revenu fiscal de référence N-2 (29 315 €
  en 2024 et 29 579 € en 2025 à compter du 1er janvier 2027)". Family multiples for 2027 (×2, ×2.5, ×3):
  €59 158 / €73 947,50 / €88 737 — ✅ second official source: impots.gouv.fr FAQ (modified 14 Oct 2026): "option au
  titre de 2027 si le RFR 2025 n'excède pas 29 579 € pour une part (59 158 € couple, 88 737 € 3 parts)". Deadline to
  opt for 2028: **30 Sep 2027**.
- **Sources**: https://entreprendre.service-public.gouv.fr/vosdroits/F23267 ·
  https://www.impots.gouv.fr/professionnel/questions/en-tant-que-micro-entrepreneur-sous-quelles-conditions-puis-je-opter-pour-l ·
  https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html ·
  https://www.legisocial.fr/reperes-sociaux/cotisations-sociales-auto-entrepreneurs-2027.html

### MC2 — ACRE (start of activity) — ✅ reformed 1 Jul 2026
- Partial exemption of micro-social contributions during the first 12 months. ✅ **For micro-entreprises
  created or taken over from 1 July 2026 the exemption drops from 50 % to 25 %** (LFSS 2026 art. 23 +
  décret n° 2026-69 du 6 Feb 2026); the **request must be filed with URSSAF within 60 days** of the start
  of activity. Creations before 1 Jul 2026 keep the 50 % rate for their 12-month window. Check eligibility
  (not already ACRE in the last 3 years, etc.). ✅ Independent check 24 Dec 2026: A18795 (11 Feb 2026) and
  urssaf.fr both confirm 25 %, the 1 Jan 2026 / 1 Jul 2026 dates and the 60-day request.
- **Sources**: https://www.urssaf.fr/accueil/exoneration-acre-createur.html ·
  https://entreprendre.service-public.gouv.fr/actualites/A18795

### MC3 — CFE relief
- ✅ **Exempt the creation year**; and ✅ exempt from the **minimum CFE if CA ≤ €5 000/yr**
  (measured on reference year N-2).
- **Source**: https://entreprendre.service-public.gouv.fr/vosdroits/F23999

### MC4 — Know your abattement
- Deemed expenses = ✅ **71 %** (vente/commerce), ✅ **50 %** (services BIC), ✅ **34 %** (BNC),
  ✅ minimum €305. That IS your deduction — nothing to itemize.
- **Source**: https://entreprendre.service-public.gouv.fr/vosdroits/F23267

## 📅 THRESHOLDS & FIGURES (2026 → 2027: all unchanged unless noted)

- **Micro ceilings**: ✅ €203 100 (commerce) · ✅ €83 600 (services/BNC **and meublé de tourisme classé**) · ✅ €15 000 (meublé de tourisme **non classé**). ✅ CORRECTED 24 Dec 2026 (independent check): the earlier wording ("€15 000 classified only; unclassified excluded") was inverted — F23267 (verified 13 May 2026) gives €83 600 for classé and €15 000 for non classé for the micro-**fiscal** regime (micro-BIC, 30 % abattement). ⚠️ Nuance (independent check 24 Dec 2026): on the **micro-social** side the URSSAF auto-entrepreneur page (« L'essentiel du statut », table « Synthèse des changements fiscaux ») states for 2026 that short-term rental of a meublé de tourisme **non classé** « ne peut plus être exercée sous le statut auto-entrepreneur » (classé: 6 %; chambres d'hôtes: 21,2 %). So: micro-BIC still possible for IR up to €15 000, but not under the auto-entrepreneur status → send to the accountant.
- **Franchise TVA**: ✅ goods €85 000 / €93 500 · ✅ services €37 500 / €41 250.
- **Abattements**: ✅ 71 % / 50 % / 34 % (min €305).
- **VFL**: ✅ 1 % / 1,7 % / 2,2 % of turnover.
- **Micro-social contributions** (on **turnover**, not profit):
  - ✅ Commerce: 12.3 % (13.3 % if opting for VFL)
  - ✅ BIC services: 21.2 % (22.9 % with VFL)
  - ✅ BNC services (liberal): 25.6 % (27.8 % with VFL) · Cipav liberal professions 23.2 % · meublé de
    tourisme classé 6 %
  - **2027**: ✅ rates unchanged (art. D. 613-4 CSS) → https://www.legisocial.fr/reperes-sociaux/cotisations-sociales-auto-entrepreneurs-2027.html
    (✅ independent check 24 Dec 2026: 12,3 / 21,2 / 25,6 / 23,2 % and 6 % meublé classé re-read on
    autoentrepreneur.urssaf.fr « L'essentiel du statut »)
- **ACRE**: 25 % exemption for micro created from 1 Jul 2026 (50 % before) — see MC2.
- **E-invoicing**: reception since 1 Sep 2026 · emission + e-reporting 1 Sep 2027 — see M4.

## ⚠️ TO VERIFY

- ✅ Exact **micro-social rates** per activity for 2026 — CONFIRMED (12.3% / 21.2% / 25.6%).
- ✅ **VFL household RFR ceiling** — CORRECTED 24 Dec 2026: **€29 315** per share for the 2026 option
  (RFR 2024); **€29 579** for the 2027 option (RFR 2025) — ✅ confirmed by autoentrepreneur.urssaf.fr
  (independent check 24 Dec 2026).
- Any **minimum-turnover / affiliation** rule for auto-entrepreneur status.
- ✅ Franchise-TVA thresholds (€85k/€93.5k goods; €37.5k/€41.25k services) confirmed in force post-2025 reform.

---

## Verification notes (10 July 2026)

**Figures checked**: 21 quantitative claims verified against official French tax sources
(impots.gouv.fr, urssaf.fr, entreprendre.service-public.gouv.fr).

**Confirmed on authoritative sources**: 18 figures
- Micro ceilings (€203 100, €83 600, €15 000)
- Abattement rates (71%, 50%, 34%) and minimum (€305)
- VFL rates (1%, 1.7%, 2.2%)
- Franchise TVA thresholds (all four figures)
- VFL household RFR ceilings (€29 579 per share + couples/children scale)
- Micro-social contribution rates (12.3%, 21.2%, 25.6% + VFL variants 13.3%, 22.9%, 27.8%)
- CFE exemptions (creation year, €5 000/yr minimum threshold)

**Corrected figures**: 1
- Micro-social contributions: Original text said "~22% commerce · ~25.6% services · ~26.1% BNC" 
  → Corrected to: Commerce 12.3% (13.3% with VFL), BIC services 21.2% (22.9% with VFL), 
  BNC services 25.6% (27.8% with VFL). Source: https://entreprendre.service-public.gouv.fr/vosdroits/F36232

**Unconfirmed claims**: 2
- "Any minimum-turnover / affiliation rule for auto-entrepreneur status" — no specific 
  contradiction found; may need accountant review.
- Specific article reference "art. 293 B du CGI" for VAT non-applicability — cited correctly 
  but not independently verified in this fact-check.

**Residual risk**: 
- VFL RFR ceiling figures are for 2026 option (based on 2024 RFR). Verify with your accountant 
  that 2024 RFR figures are current in your situation; thresholds may change year-on-year.
- Meublé tourisme regime changed significantly at 1 Jan 2026 (unclassified now excluded from the **auto-entrepreneur / micro-social** status per URSSAF; the micro-fiscal €15 000 threshold remains on F23267); 
  confirm your property classification with tax authority if affected.
- BNC contribution rate (25.6%) applies to unregulated liberal activities; regulated activities 
  under Cipav have different rates (23.2%). Verify your activity category.
- Micro-social rate changes on 1 Jan 2026 included shifts in CSG/CRDS composition; actual 
  take-home impact may vary. Confirm with your accountant for your specific case.

## Changelog — 2027 update (24 Dec 2026)

| Item | 2026 → 2027 | Status | Source |
|---|---|---|---|
| Header | LF 2027 / LFSS 2027 status banner (adopted 18 Dec 2026, not promulgated) — verified 24 Dec 2026 (independent check): no CC decision, no JO | pending (voted 18 Dec 2026, not promulgated) | assemblee-nationale.fr dossier PLF 2027 · legifiscal.fr/actualites-fiscales/4798 · 4801 · conseil-constitutionnel.fr |
| M2 ceilings | €203 100 / €83 600 / €15 000 unchanged (2026–2028) — verified 24 Dec 2026 (independent check); Thresholds section corrected (€15 000 = non classé, classé = €83 600); 2026–2028 ceilings re-read on BOI-BAREME-000044 (19 Aug 2026) and impots.gouv.fr FAQ (14 Oct 2026) | unchanged / corrected | BOI-BAREME-000044 · impots.gouv.fr · F23267 · legisocial 2027 |
| M3 franchise TVA | €85 000/93 500 · €37 500/41 250 unchanged; €25 000 single threshold abrogated (loi 2025-1044), no LF 2027 measure — verified 24 Dec 2026 (independent check) on F21746 and Sénat LF texts | unchanged / closed | F21746 · vie-publique.fr loi Midy · senat.fr |
| M4 e-invoicing | reception since 1 Sep 2026; emission 1 Sep 2027 (decree deferral max 1 Dec 2027); PME exemption amendment fell 4 Nov 2026 — verified 24 Dec 2026 on impots.gouv.fr (22 Sep 2026 + e-invoicing page 1 Sep 2026) and Légifrance art. 91 III (quoted text) | adopted (loi 2023-1322 art. 91 III) | impots.gouv.fr · Légifrance JORFARTI000048727444 · legifiscal 4718 · hayot-expertise.fr |
| MC1 VFL | rates unchanged; **RFR ceiling corrected: €29 315 (2026 option)**; €29 579 for 2027 option — verified 24 Dec 2026 (independent check): both values on F23267 and autoentrepreneur.urssaf.fr; 2027 value upgraded from "derived" to confirmed, also on impots.gouv.fr FAQ (14 Oct 2026) | adopted (2026) / adopted (2027) | F23267 · autoentrepreneur.urssaf.fr · impots.gouv.fr FAQ VFL |
| MC2 ACRE | 50 % → **25 %** for micro created from 1 Jul 2026; 60-day request — verified 24 Dec 2026 on F11677 (1 Jul 2026), A18795, economie.gouv.fr (6 Mar 2026), urssaf.fr | adopted (LFSS 2026 art. 23, décret 2026-69) | entreprendre.service-public F11677 · A18795 · economie.gouv.fr · urssaf.fr |
| Figures | micro-social 12.3 / 21.2 / 25.6 % (Cipav 23.2 %, meublé classé 6 %) unchanged for 2027 — verified 24 Dec 2026 on autoentrepreneur.urssaf.fr + economie.gouv.fr (6 Mar 2026) + F36232 | unchanged | autoentrepreneur.urssaf.fr · economie.gouv.fr · F36232 · legisocial 2027 (art. D. 613-4 CSS) |

**Re-confirmed unchanged on an official page (two-source pass, 24 Dec 2026):** micro ceilings 2026–2028
(BOI-BAREME-000044, impots.gouv.fr FAQ); franchise TVA thresholds (F21746, 1 Jan 2026); micro-social rates
(autoentrepreneur.urssaf.fr, economie.gouv.fr, F36232); VFL rates and both RFR ceilings (impots.gouv.fr FAQ 14 Oct 2026,
autoentrepreneur.urssaf.fr, F23267); ACRE 25 % / 60 days (F11677, urssaf.fr); CFE creation-year and CA ≤ €5 000
exemptions + 2026 minimum-base brackets €250–€7 769 (F23999, 26 Mar 2026); e-invoicing (impots.gouv.fr + Légifrance).
**Not confirmed for 2027:** CFE minimum-base brackets 2027 (2026 brackets re-confirmed, 2027 not published). Note:
micro-social for **meublés de tourisme non classés** is closed since 1 Jan 2026 (impots.gouv.fr FAQ; ✅ independent check 24 Dec 2026: confirmed by autoentrepreneur.urssaf.fr « Synthèse des changements fiscaux », 2026 row: « Ne peut plus être exercée sous le statut auto-entrepreneur »; consistent with F23267, which only sets the micro-**fiscal** €15 000 threshold) — the 6 % rate
applies to *classés* only.
**Already wrong for 2026:** MC1 VFL RFR ceiling was €29 315 per share, not €29 579 (fixed); Thresholds
section had the meublé de tourisme rule inverted (fixed 24 Dec 2026, independent check).
