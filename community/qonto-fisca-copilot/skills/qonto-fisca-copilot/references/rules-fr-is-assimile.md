# 🇫🇷 France — regime: **IS + assimilé-salarié** — SASU / SAS (président)

> **Not tax, legal or financial advice.** This file is a sourced catalogue of rules the skill
> may *surface*. It never tells the user what to pay, distribute or invest, nor when; every item
> is an angle to discuss with a qualified accountant or tax advisor, who decides.
>
> Loaded when `regime_fiscal == "IS"` **and** `regime_social == "assimilé-salarié"`.
> Fact-checked 24 December 2026 (2027 values where enacted) — see Verification notes and the
> **Changelog — 2027 update** at the bottom. Advisory — end every suggestion with "confirm with your accountant".
>
> **LF 2027 status (24 Dec 2026):** PLF 2027 definitively adopted by Parliament on 18 Dec 2026 (texte n° 413, three 49.3), referred to the Conseil constitutionnel on 21 Dec 2026 (n° 2026-919 DC), **not yet promulgated / published in the JO** as of 24 Dec 2026 → under the two-source rule every LF 2027 / LFSS 2027 measure is tagged `⚠️ pending (voted 18 Dec 2026, not promulgated)` until the promulgated text is read — a voted bill, even read on senat.fr, is **not** "adopted" for this pack. Same status for the LFSS 2027 (adopted 18 Dec 2026). Sources: https://www.legifiscal.fr/actualites-fiscales/4798-budget-2027-definitivement-adopte-dernieres-motions-rejetees-calendrier-complet-plf.html · https://hayot-expertise.fr/blog/loi-de-finances-2027-mesures-cles-pme
> *Independent check 24 Dec 2026:* referral confirmed (6 saisines, legifiscal 4801); no Conseil constitutionnel decision (latest published: n° 2026-916 DC of 17 Dec 2026; /decision/2026/2026919DC.htm → 404), no JO publication. LF 2027 content checked on the Sénat texts n° 155 / T.A. 40 / n° 283 (= texte n° 413): https://www.senat.fr/leg/pjl26-283.html
>
> **Reuse `rules-fr-is-tns.md` for the company-level rules** — a SASU/SAS is à l'IS, so its
> **transaction nudges (N1–N10)** and **IS niches** (15 % band, JEI, CIR/CII, CFE, mécénat,
> home-office redevance, immediate deduction, etc.) are **identical**. This pack only
> **overrides the SOCIAL / rémunération block**, where the président (assimilé-salarié)
> differs sharply from a gérant TNS.

## ✅ KEEP from `rules-fr-is-tns.md`
- All transaction nudges **N1–N10** (reverse-charge VAT, hotel VAT, meals, mileage, <500€,
  gifts ≤73€, fuel, invoice-required, associate current account, honoraires) — deducted at
  the **company** level.
- IS niches: **IS 15 % band**, **JEI**, **CIR/CII**, **CFE**, **mécénat**, redevance domicile.

## 🔴 DROP (do NOT apply to an assimilé-salarié)
- **Madelin** — TNS-only. A président assimilé uses salaried-style cover (mutuelle/prévoyance
  collective), not a Madelin contract.
- **26 % TNS abatement** on the social base — the président pays **salaried** contributions,
  not TNS ones. → https://www.urssaf.fr/accueil/independant/comprendre-payer-cotisations/reforme-cotisations-independants.html
- **The dividend "10 % of capital" threshold** — that is a **SARL-gérant-majoritaire-TNS**
  rule; it does **not** apply to SASU/SAS. Use A3 instead.

## 🎯 ADD (assimilé-specific)

### A1 — ACRE for the president · confidence: high
- ✅ **25 % exoneration of social contributions in the first 12 months** (cap set by LFSS 2026 art. 23 +
  décret n° 2026-69 du 6 Feb 2026 for companies created from 1 Jan 2026; **request within 60 days** of
  start), income-capped on a degressive band between 75 % and 100 % of the PASS:
  **2027: ~€36,675–€48,900** (PASS 2027 = €48,900, arrêté 18 Nov 2026, JO 28 Nov 2026 — derived, the
  URSSAF page still shows the 2026 band); 2026: €36,045–€48,060 (✅ urssaf.fr, verified 24 Dec 2026).
  Unlike a gérant majoritaire TNS, the SASU/SAS president **is** eligible.
- **Sources**: https://www.urssaf.fr/accueil/exoneration-acre-createur.html ·
  https://entreprendre.service-public.gouv.fr/actualites/A18795 ·
  https://www.service-public.gouv.fr/entreprendre/actualites/A15386

### A2 — Social regime: assimilé-salarié · confidence: medium (rate ⚠️)
- ⚠️ **Contributions on gross salary (~42–45 % combined employee + employer)**,
  AGIRC-ARRCO complementary pension, **no unemployment insurance**. ⚠️ **No single flat 2026 rate —
  use the URSSAF simulator.** Heavier than TNS on salary, but full salaried cover.
- **Source**: https://mon-entreprise.urssaf.fr/documentation/dirigeant/assimil%C3%A9-salari%C3%A9

### A3 — Dividends: 40 % allowance, NO 10 % threshold · confidence: high
- ✅ **SASU/SAS dividends get the 40 % abattement** (if barème option) + ✅ **18.6 % CSG-CRDS** (as of 2026), and are
  **not** subject to the 10 %-of-capital social-charge threshold (the key advantage vs SARL-TNS).
- **2027**: no change to dividend taxation or to the social levies on capital income identified in the
  LF 2027 / LFSS 2027 texts adopted on 18 Dec 2026 (⚠️ not promulgated — re-check once published;
  ✅ independent check 24 Dec 2026: no change to CGI art. 200 A / 117 quater in the Sénat texts T.A. 40
  and n° 283 — the only L. 136-6 changes concern real-estate capital gains).
- **Sources**: https://bofip.impots.gouv.fr/bofip/2218-PGP.html ·
  https://www.legifiscal.fr/vie-affaires/plfss-2027-tableau-synthese-principales-mesures.html

### A4 — PER (assimilé) · confidence: ⚠️ ceiling depends on the reference year
- ✅ **Deductible up to 10 % of professional income, capped at 8× PASS** (a floor of 10 % of
  PASS applies for low income), 3-year carry-over.
- ✅ **Reference-year rule (BOI-IR-BASE-20-50-20 § 80: PASS of the year preceding the contribution; impots.gouv.fr
  "Épargne retraite", updated 7 Apr 2026: 2026 ceiling = 10 % of 2025 income, min €4,710 / max €37,680)** → the
  ceiling for year-N contributions = 10 % of N-1 professional income, capped at 8 × PASS N-1:
  contributions **2026**: max **€37,680** (PASS 2025 €47,100) · contributions **2027**: max **€38,448** (PASS 2026
  €48,060; floor €4,806) · contributions **2028**: max **€39,120** (PASS 2027 **€48,900**, arrêté 18 Nov 2026, JO
  28 Nov 2026). ✅ Independent check 24 Dec 2026: PASS N-1 rule confirmed on BOI-IR-BASE-20-50-20 § 80 (CGI
  ann. III art. 41 ZZ bis) and impots.gouv.fr (min €4,710 / max €37,680 for 2026). Unused ceiling carries over
  3 years → confirm the exact available amount with the accountant. (Human check 10 July 2026:
  the earlier "€41,136" was an old PASS value and wrong; the automated pass's flat "€37,680" is only
  correct for the 2025 PASS.)
- **Sources**: https://bofip.impots.gouv.fr/bofip/1124-PGP.html/identifiant=BOI-IR-BASE-20-50-20-20260217 ·
  https://www.impots.gouv.fr/particulier/epargne-retraite · PASS 2027: https://www.service-public.gouv.fr/entreprendre/actualites/A15386 ·
  https://www.legisocial.fr/actualites-sociales/8273-plafond-securite-sociale-2027-4-075-mois-impacts-paie.html

### A5 — Salary vs dividends: how each is taxed · confidence: high
- ℹ️ **Salary is deductible from the IS result** (but ⚠️ ~42–45 % social charges); **dividends bear no
  social charges** (PFU/IR + 40 % allowance) but **aren't deductible**. **Information only** — the skill
  states the two tax treatments and does not recommend a split, an amount or a timing; that choice
  belongs to the president and their accountant (retirement rights, cash needs and risk all matter).
- **Source**: https://bofip.impots.gouv.fr/bofip/2065-PGP.html

### A6 — Indemnités de rupture / cessation forcée du mandat · confidence: ⚠️ pending (voted 18 Dec 2026, not promulgated)
- ℹ️ LF 2027 (art. 2) and LFSS 2027 (art. 6), both voted 18 Dec 2026 and **not promulgated (⚠️ pending)**,
  would replace the per-case exemption limits with a **single ceiling of 1 PASS** (€48,060 in 2026,
  €48,900 in 2027) for income tax and social contributions on termination indemnities, including the
  **forced cessation of a mandataire social's functions**; full social subjection above 5 PASS for
  mandataires (10 PASS for other beneficiaries). The LFSS targets ruptures taking effect from 1 Jan 2027;
  the LF text has no specific date, so it would reach indemnities paid in 2026 — **this retroactivity is
  precisely the point the Prime Minister referred to the Conseil constitutionnel on 21 Dec 2026** (only
  art. 2 in his saisine). **Information only** — any negotiated exit must be costed by the accountant on
  the text actually published.
- ✅ Independent check 24 Dec 2026: LF art. 2 (CGI 80 duodecies, "plafond défini à l'article L. 241-3 CSS
  en vigueur à la date de leur versement", no own application date in IV) read on Sénat text n° 283;
  LFSS art. 6 (CSS L. 136-1-1 III 5°, 1 PASS / 5 PASS / 10 PASS, "ruptures prenant effet à compter du
  1er janvier 2027") read on Sénat text n° 138, adopted *conforme* in nouvelle lecture (n° 281).
- **Sources**: https://www.senat.fr/leg/pjl26-283.html · https://www.senat.fr/leg/pjl26-138.html ·
  https://www.legifiscal.fr/actualites-fiscales/4801-loi-finances-2027-6-saisines-conseil-constitutionnel-indemnites-rupture-premiere-ligne.html ·
  https://www.legifiscal.fr/vie-affaires/plfss-2027-tableau-synthese-principales-mesures.html ·
  https://hayot-expertise.fr/blog/loi-de-finances-2027-mesures-cles-pme

## Verification notes (10 July 2026)

**Figures checked: 8** — includes a second human (Opus) pass on 10 July 2026.
- ✅ **Confirmed on official sources: 6**
  - ACRE exoneration rate (25%) and income thresholds (€36,045–€48,060, PASS 2026 = €48,060)
  - Dividend 40% allowance
  - CSG-CRDS rate on dividends (18.6% as of 2026)
  - PER deductibility mechanism (10% of professional income, capped at 8× PASS)
  - Salary deductibility from IS
  - Dividends not subject to social charges
  
- ⚠️ **To verify with accountant: 2**
  - Exact assimilé-salarié combined social contribution rate for 2026 (URSSAF confirms 42–45% but varies by situation; use simulator for precise figure)
  - **PER ceiling exact amount** — depends on the reference PASS (€38,448 on 2026 PASS vs €37,680 on 2025 PASS); do not quote a single figure.

- ✗→ **Corrected by the human pass: 1**
  - The automated (haiku) pass had "fixed" the PER ceiling to a flat **€37,680**; the human (Opus) pass
    found that is only the 2025-PASS value and softened it to a ⚠️ range (€37,680–€38,448). The original
    "€41,136" was an old (2022) PASS value and wrong.

**Residual risk:**
- ACRE eligibility and rate evolution in 2026 are subject to regulatory updates; confirm latest URSSAF guidance.
- Assimilé-salarié social contribution rates vary by specific contribution type; use official URSSAF simulator (mon-entreprise.urssaf.fr) for individual modeling.
- PER ceiling depends on the reference year and prior-year professional income — confirm the exact applicable amount with the accountant.

## Changelog — 2027 update (24 Dec 2026)

| Item | 2026 → 2027 | Status | Source |
|---|---|---|---|
| Header | LF 2027 / LFSS 2027 status banner (adopted 18 Dec 2026, not promulgated) — verified 24 Dec 2026 (independent check): no CC decision, no JO | pending (voted 18 Dec 2026, not promulgated) | assemblee-nationale.fr dossier PLF 2027 · legifiscal.fr/actualites-fiscales/4798 · 4801 · conseil-constitutionnel.fr |
| A1 ACRE | band €36,045–€48,060 → **€36,675–€48,900** (PASS 2027); 25 % cap + 60-day request sourced to décret 2026-69 — verified 24 Dec 2026 (independent check): PASS €48,900 on A15386, 25 % / 60 days / 2026 band on urssaf.fr (7 Dec 2026), F11677 (1 Jul 2026) and A18795; 2027 band is arithmetic (0.75 × PASS) | adopted (arrêté 18 Nov 2026; décret 6 Feb 2026) | service-public A15386 · legisocial 8273 · urssaf.fr · F11677 · A18795 |
| A3 dividends | 40 % abattement + 18.6 % CSG-CRDS unchanged; no 2027 measure found — verified 24 Dec 2026 (independent check) on Sénat LF texts (no art. 200 A / 117 quater change); 18,6 % re-confirmed on service-public F2329 (30 Jun 2026) | unchanged (⚠️ LFSS 2027 pending) | F2329 · senat.fr · legifiscal PLFSS 2027 synthesis |
| A4 PER | **corrected** to the PASS N-1 rule: 2026 contributions €37,680 · 2027 contributions €38,448 · 2028 €39,120 (PASS 2027 €48,900) — verified 24 Dec 2026 (independent check) on BOI-IR-BASE-20-50-20 § 80 | adopted (PASS 2027) | impots.gouv.fr/particulier/epargne-retraite · BOI-IR-BASE-20-50-20 § 80 · A15386 · legisocial 8273 |
| A6 (new) | single 1-PASS exemption ceiling on termination/forced-cessation indemnities — verified 24 Dec 2026 (independent check) on Sénat texts 283 (LF art. 2) and 138/281 (LFSS art. 6, conforme); amended: 10-PASS rule for non-mandataires, and the 2026 retroactivity of LF art. 2 is what the PM referred to the CC | pending (LF 2027 art. 2 / LFSS 2027 art. 6 voted 18 Dec 2026, not promulgated) | senat.fr · legifiscal 4801 · hayot-expertise.fr |

**Not confirmed for 2027:** exact assimilé-salarié combined contribution rate (use URSSAF simulator);
company-level figures inherited from `rules-fr-is-tns.md` (barème km, repas, CESU) remain `⚠️ to verify` there.
**Re-confirmed unchanged on an official page (24 Dec 2026):** dividends 40 % + 18,6 % (F2329); ACRE 25 % / 2026 band /
60 days (urssaf.fr, F11677); PER mechanism and 2026 ceiling €37,680 (impots.gouv.fr, BOFiP).
**Already wrong for 2026 — none in this pack's own figures;** A4 wording tightened to the PASS N-1 rule (the flat
€37,680 criticised in July 2026 was in fact the correct 2026 ceiling).
