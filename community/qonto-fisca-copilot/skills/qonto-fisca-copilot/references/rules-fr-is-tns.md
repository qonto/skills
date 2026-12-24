# 🇫🇷 France — regime: **IS + TNS** — SARL / EURL à l'IS, gérant majoritaire (TNS)

> **Not tax, legal or financial advice.** This file is a sourced catalogue of rules the skill
> may *surface*. It never tells the user what to pay, distribute or invest, nor when; every item
> is an angle to discuss with a qualified accountant or tax advisor, who decides.
>
> Country+regime pack loaded when `legal_country == "FR"` **and** `regime_fiscal == "IS"`
> **and** `regime_social == "TNS"` (the most common société case). Sibling packs:
> `rules-fr-micro.md` (auto-entrepreneur), `rules-fr-ir-reel.md` (EURL-IR/EI), and
> `rules-fr-is-assimile.md` (SASU/SAS). See the SKILL.md regime router.
> Knowledge base for the `qonto-fisca-copilot` skill. Sourced (BOFIP,
> impots.gouv.fr, URSSAF). **Every suggestion must be presented as "to be confirmed
> with the accountant."** Confidence: `high` / `medium` / `⚠️ to verify`.
> 2027 values where enacted, otherwise 2026 values carried over (each item says which) —
> figures change, keep the sources.
> Note: rule descriptions keep French legal terminology (URSSAF, TVA, autoliquidation,
> barème kilométrique, CESU…) as terms of art; the structure and instructions are in English.
>
> **Scope / regime:** this baseline covers **société à l'IS + gérant TNS** (SARL / EURL à
> l'IS). Other regimes (micro / auto-entrepreneur, IS + assimilé-salarié for SASU/SAS,
> IR-réel for EURL/EI) are handled by the SKILL.md **regime router** — a rule applies only
> if its scope matches the profile's `regime_fiscal` / `regime_social`. In particular, for
> **micro**, the expense-deduction & VAT-reclaim nudges below do **not** apply.
>
> Fact-checked 24 December 2026 (2027 values where enacted) — see Verification notes and the
> **Changelog — 2027 update** at the bottom. Advisory; confirm with your accountant.
> Integrated impacts: director training tax credit **abolished**; mileage barème
> **not revalued** (2025 carried over); **26%** abatement on the TNS contribution base
> **in force**; CESU ceilings updated + eligibility caveat (employer status). Exceptional
> IS contribution: only turnover > €1.5bn (out of scope). VAT / autoliquidation / gifts /
> meals / hotel: unchanged. CIR standard rate **30%** up to €100M (5% above) — confirmed
> unchanged; LF 2025-127 tightened the CIR *base*, not the headline rate.
>
> **LF 2027 status (24 Dec 2026):** PLF 2027 definitively adopted by Parliament on 18 Dec 2026 (texte n° 413, three 49.3), referred to the Conseil constitutionnel on 21 Dec 2026 (n° 2026-919 DC), **not yet promulgated / published in the JO** as of 24 Dec 2026 → under the two-source rule every LF 2027 / LFSS 2027 measure is tagged `⚠️ pending (voted 18 Dec 2026, not promulgated)` until the promulgated text is read — a voted bill, even read on senat.fr, is **not** "adopted" for this pack. Same status for the LFSS 2027 (adopted 18 Dec 2026, three left-wing referrals on 21 Dec 2026). Sources: https://www.legifiscal.fr/actualites-fiscales/4798-budget-2027-definitivement-adopte-dernieres-motions-rejetees-calendrier-complet-plf.html · https://hayot-expertise.fr/blog/loi-de-finances-2027-mesures-cles-pme
> *Independent check 24 Dec 2026:* six referrals (PM + 3 groups of deputies + 2 of senators) confirmed by https://www.legifiscal.fr/actualites-fiscales/4801-loi-finances-2027-6-saisines-conseil-constitutionnel-indemnites-rupture-premiere-ligne.html ; the Conseil constitutionnel's latest published decision is n° 2026-916 DC of 17 Dec 2026 and https://www.conseil-constitutionnel.fr/decision/2026/2026919DC.htm returns 404 → no decision, no promulgation. LF 2027 content below was checked against the Sénat texts (n° 155 initial, T.A. n° 40 Sénat 1st reading, n° 283 nouvelle lecture = texte n° 413): https://www.senat.fr/leg/pjl26-283.html · https://www.senat.fr/leg/tas26-040.html
> **Already enacted for 2027 (no LF 2027 needed):** PASS 2027 = **€48 900** (arrêté 18 Nov 2026,
> JO 28 Nov 2026) · régime simplifié de TVA **abolished 1 Jan 2027** (LF 2025 art. 38) · e-invoicing
> **emission** for PME/micro **1 Sep 2027** · CII: **2027 is the last year** of eligible expenses.
> Not yet published for 2027: barème kilométrique, forfait repas, CESU ceiling, 10 % abattement
> min/max for 2026 income, CCA rate for 31 Dec 2026 closings → kept at 2026 values, `⚠️ to verify`.

---

## Contents

- **🔔 Transaction-triggered nudges (N1–N10)** — reflexes tied to a specific spend
  (reverse-charge VAT, mileage, hotel VAT, receipt required, gifts ≤73€, <500€, fuel,
  associate current account, accounting/bank fees).
- **🎯 Standalone niches to activate (C1–C17)** — rights independent of any transaction
  (CESU, JEI, CIR/CII, home-office redevance, PER, CCA interest, mécénat, IS 15% band,
  CFE exemption, immediate deduction, trésorerie, etc.).
- **📅 Deadlines** — SARL à l'IS, monthly normal VAT regime.
- **⚠️ To verify** — items to present as "to confirm", not quote firmly (incl. abolished
  schemes).

---

## 🔔 TRANSACTION-TRIGGERED NUDGES

### N1 — Autoliquidation TVA sur services étrangers  · confidence: high
- **Trigger**: débit vers un prestataire hors France — UE (ex. Anthropic
  Ireland) ou hors-UE (Vercel US, Google US), ou `local_currency` ≠ EUR.
- **Nudge**: « Prestation de service étrangère → autoliquide la TVA : à porter
  sur ta CA3 (TVA collectée **et** déductible, neutre si 100 % déductible).
  Beaucoup de solos l'oublient. »
- **Rule**: reverse charge, art. 259-1 CGI ; mention « TVA non applicable –
  art. 259-1 du CGI » côté fournisseur.
- **Source**: https://www.impots.gouv.fr/international-professionnel/tva-entreprise-hors-ue

### N2 — Frais kilométriques (déplacement)  · confidence: high
- **Trigger**: restaurant / RDV / achat dont le marchand est éloigné du
  siège (adresse du justificatif, sinon recherche du nom marchand nettoyé après
  confirmation explicite — voir étape 4 du SKILL.md ; sinon demander « c'était où ? »).
- **Nudge**: « Déplacement à {ville} (~{km} A/R). Note tes frais kilométriques :
  indemnités non chargées, déductibles. Barème selon la puissance de ton véhicule. »
- **Rule / barème**: ✅ **non revalorisé par la LF 2026 → barème 2025 reconduit
  pour 2026.** Voitures ≤ 5 000 km : 3 CV 0,529 · 4 CV 0,606 · 5 CV 0,636 · 6 CV 0,665 ·
  7 CV+ 0,697 €/km (arrêté du 27 mars 2023, BOI-BAREME-000001 version du 20/07/2023 — ✅ vérifié
  24/12/2026 sur le BOFiP ; +20 % véhicule 100 % électrique).
  Nécessite la puissance fiscale (CV) — **demander une fois**.
- **⚠️ 2027 (to verify — 2027 not confirmed)**: barème pour les revenus 2026 **non publié** au
  24/12/2026 (le seul tableau BOFiP reste celui de l'arrêté du 27/03/2023). Le plancher « +10 % »
  voté à l'Assemblée le 15/10/2026 (amdt I-3650) est **tombé** avec le rejet de la 1re partie du
  PLF le 04/11/2026 ; ✅ vérifié 24/12/2026 : ni le texte n° 155, ni le T.A. Sénat n° 40, ni le
  texte de nouvelle lecture n° 283 (= texte définitif n° 413) ne contiennent de disposition
  « barème kilométrique ». Le Gouvernement a dit préférer une revalorisation **par arrêté début
  2027**. Tant qu'aucun arrêté n'est paru, citer le barème 2023 et le signaler comme provisoire.
- **Sources**: https://bofip.impots.gouv.fr/bofip/2185-PGP.html/identifiant=BOI-BAREME-000001-20230720
  (barème kilométrique) · https://bofip.impots.gouv.fr/bofip/14933-PGP.html/ACTU-2026-00009 (⚠️ cette
  actualité porte sur le barème **carburant** 2025, pas sur le barème kilométrique) ·
  https://www.legifiscal.fr/actualites-fiscales/4691-plf-2027-bareme-kilometrique-gele-2023-pourrait-revalorise-10.html ·
  https://www.legifiscal.fr/actualites-fiscales/4784-plf-2027-change-vraiment-texte-493-rapport-projet-initial.html

### N3 — Repas d'affaires / repas en déplacement  · confidence: high
- **Trigger**: transaction restaurant / brasserie / traiteur.
- **Nudge**: « Repas d'affaires ? Note le **nom des convives** sur le
  justificatif (sinon déduction contestable). Repas seul en déplacement : la
  fraction au-delà de 5,50 € est déductible, plafond ~21,40 €/repas. »
- **Rule (2026)**: ✅ forfait repas domicile 5,50 € TTC ; plafond 21,40 € TTC ;
  différence déductible ≈ 15,90 €/repas. Repas d'affaires : déductible si intérêt
  pro documenté, montant raisonnable.
- **⚠️ 2027 (to verify — 2027 not confirmed)**: les valeurs 2027 (avantage nourriture BOSS /
  BOFiP frais de repas) ne sont **pas publiées** au 24/12/2026 (publication habituelle
  janvier–février). Garder 5,50 € / 21,40 € en les signalant comme valeurs 2026 (✅ valeurs 2026
  vérifiées 24/12/2026 : BOI-BNC-BASE-40-60-60 du 18/02/2026, exemple 21,40 − 5,50 = 15,90 €).
- **Sources**: https://bofip.impots.gouv.fr/bofip/4628-PGP.html/identifiant=BOI-BNC-BASE-40-60-60-20260218 ·
  https://bofip.impots.gouv.fr/bofip/14932-PGP.html/ACTU-2026-00008 ·
  https://bofip.impots.gouv.fr/bofip/474-PGP.html

### N4 — TVA hôtel non récupérable  · confidence: high
- **Trigger**: transaction hôtel / hébergement (label, `clean_counterparty`
  type B&B, Booking, Airbnb…).
- **Nudge**: « TVA sur l'hébergement du dirigeant = **non récupérable** — ne la
  déclare pas en TVA déductible (le repas d'hôtel, lui, suit la règle repas). »
- **Rule**: ✅ TVA 10 % sur l'hôtel, non déductible pour le logement du dirigeant/
  personnel (art. 206 ann. II CGI ; BOI-TVA-DED-30-30-10).
- **Source**: https://bofip.impots.gouv.fr/bofip/1190-PGP.html

### N5 — Facture obligatoire (ticket CB insuffisant)  · confidence: high
- **Trigger**: transaction pro avec `attachment_required: true` et
  `attachment_ids` vide (aucun justificatif).
- **Nudge**: « Réclame une **facture au nom de la société** : un ticket CB ne suffit
  pas pour déduire la TVA. Facture simplifiée acceptée si < 150 € HT. »
- **Source**: https://www.impots.gouv.fr/professionnel/questions/comment-deduire-la-tva-sur-mes-achats

### N6 — Cadeaux clients ≤ 73 € TTC  · confidence: high
- **Trigger**: achat de type cadeau / goodies.
- **Nudge**: « Cadeau client : TVA déductible tant que ≤ **73 € TTC par
  bénéficiaire et par an** ; surveille le cumul, au-delà la TVA n'est plus
  déductible. »
- **2027**: ✅ seuil **73 € TTC** toujours en vigueur (art. 28-00 A ann. IV CGI, inchangé depuis le
  01/01/2021) ; aucune révision 2027 trouvée au 24/12/2026 — `⚠️ to verify (2027 not confirmed)`.
- **Sources**: ✅ https://bofip.impots.gouv.fr/bofip/992-PGP.html ·
  https://www.entreprises.cci-paris-idf.fr/web/reglementation/developpement-entreprise/droit-fiscal/les-cadeaux-d-affaires-regime-fiscal (mise à jour 25/06/2026)

### N7 — TVA carburant  · confidence: medium
- **Trigger**: station-service / carburant (Total, Shell…).
- **Nudge**: « Garde la facture — TVA carburant récupérable (essence ~100 %,
  gazole ~80 % pour un véhicule exclu du droit à déduction). À confirmer selon
  l'affectation du véhicule. »
- **Source**: ✅ https://bofip.impots.gouv.fr/bofip/1194-PGP.html

### N8 — Remboursement de compte courant d'associé  · confidence: medium
- **Trigger**: virement SARL → gérant libellé « remboursement compte courant
  associé » ou similaire.
- **Nudge**: « Documente l'apport (PV/contrat, justification de trésorerie),
  sinon risque de **présomption de distribution** (taxée). Pour information, les
  **intérêts** éventuellement versés sur ce compte courant sont déductibles sous
  plafond (voir C7) — à voir avec le comptable, pas une recommandation. »
- **Source**: https://bofip.impots.gouv.fr/bofip/2429-PGP.html

### N9 — Honoraires & frais bancaires  · confidence: high
- **Trigger**: factures du cabinet comptable, de l'avocat, frais bancaires.
- **Nudge**: « Honoraires (comptable, avocat) et frais de tenue de compte =
  100 % déductibles. Rattache bien les factures. »
- **Source**: ✅ https://bofip.impots.gouv.fr/bofip/474-PGP.html

---

## 🎯 STANDALONE NICHES TO ACTIVATE

### C1 — CESU préfinancé (services à la personne)  · confidence: ⚠️ eligibility uncertain (solo)
- **What**: la société finance des services à domicile (ménage, garde,
  jardinage…), exonéré d'IR et de charges pour le bénéficiaire.
- **Ceilings (2026)**: ✅ exonération jusqu'à **2 591 €/an/bénéficiaire** (relevé au
  01/01/2026) ; déductibilité côté société limitée à **1 830 €/an/bénéficiaire**.
  (Deux plafonds distincts — ne pas les confondre.)
- **⚠️ 2027 (to verify — 2027 not confirmed)**: le plafond 2026 (2 591 €) vient de l'arrêté du
  23/12/2025 ; **aucun arrêté 2027 trouvé** au 24/12/2026 → garder 2 591 € / 1 830 € comme valeurs 2026.
  (Independent check 24/12/2026 : 2 591 € confirmé par economie.gouv.fr et MACSF citant l'arrêté du
  23/12/2025 ; l'arrêté lui-même n'a pas pu être ouvert sur Légifrance — anti-bot.)
- **Eligibility — evaluate against the profile**: ⚠️ exige la **qualité d'employeur**
  (`nombre_salaries` ≥ 1). Pour qu'un dirigeant/mandataire social soit attributaire de CESU
  préfinancé, la société doit être employeur. **Si la société est solo sans salarié →
  probablement PAS éligible** ; elle le deviendrait **en cas d'embauche**. Ne PAS le
  présenter comme un acquis ; à confirmer avec le comptable. *Vérifié 07/2026.*
- **Sources**: https://www.cesu.urssaf.fr/info/accueil/question-du-moment/comment-beneficier-de-mon-avantage.html ·
  https://www.economie.gouv.fr/particuliers/impots-et-fiscalite/gerer-mon-impot-sur-le-revenu/services-la-personne-ce-quil-faut-savoir-sur-le-statut-de-particulier-employeur

### C2 — Statut JEI (Jeune Entreprise Innovante)  · confidence: high (éligibilité à vérifier)
- **What**: le statut JEI et chaque exonération ont des conditions distinctes.
  L'exonération d'IS (100 % au premier exercice bénéficiaire, puis 50 % à l'exercice
  bénéficiaire suivant) est réservée aux entreprises **créées avant le 01/01/2024**.
  **Création à partir du 01/01/2024 → aucune exonération d'IS au titre de la JEI**,
  même si la société remplit les conditions du statut. CFE/taxe foncière : vérifier
  séparément les conditions et la délibération locale ; ne pas les présenter comme automatiques.
- **Conditions du statut — à vérifier toutes** : PME, **≥ 20 % de dépenses en R&D**
  (seuil relevé 2025, en vigueur 2026), détention du capital et activité nouvelle.
  Âge : **< 11 ans** pour une entreprise créée avant le 01/01/2023 ; **< 8 ans** sinon.
- **Eligibility — evaluate against the profile**: 🟡 vérifier `legal_registration_date`
  et les autres conditions avec le comptable. Tester séparément le seuil du **01/01/2024**
  pour l'exonération d'IS et vérifier qu'elle n'est pas déjà épuisée. Ne jamais affirmer
  l'éligibilité R&D ni chiffrer une exonération d'IS pour une entreprise créée depuis 2024.
- **Nouveautés LF 2026 (loi n° 2026-103, art. 23 & 40 — ✅ en vigueur)** : création de la **JEII**
  (jeune entreprise d'innovation à impact : 5–20 % de dépenses R&D **et** critères ESS) ouvrant
  une exonération d'impôt sur les bénéfices pour les exercices clos du 21/02/2026 au 31/12/2028 ;
  exonérations JEI de taxe foncière / CFE (sur délibération) **prorogées jusqu'au 31/12/2028**.
  → https://bofip.impots.gouv.fr/bofip/15020-PGP.html/ACTU-2026-00067
- **❌ 2027 — NOT in the final text (verified 24/12/2026)** : l'Assemblée avait voté (amdt I-1382) le
  retour du seuil R&D de 20 % à **15 %** pour les exercices ouverts 2027–2029 ; l'amendement est tombé
  avec le rejet du 04/11/2026 et **aucune modification de l'art. 44 sexies-0 A** ne figure dans le
  texte n° 155, le T.A. Sénat n° 40 ni le texte de nouvelle lecture n° 283 (= texte définitif n° 413).
  Le seuil reste **20 %** (JEI) / 5–20 % + ESS (JEII). Ne pas proposer le 15 %.
  → https://www.legifiscal.fr/actualites-fiscales/4707-jeunes-entreprises-innovantes-assemblee-assouplit-statut.html
- **Source**: ✅ https://bofip.impots.gouv.fr/bofip/5357-PGP.html
- **Conditions du statut / impôts locaux** : https://entreprendre.service-public.gouv.fr/vosdroits/F31188

### C3 — CIR / CII (crédit d'impôt recherche / innovation)  · confidence: high (R&D à qualifier)
- **What**: ✅ CIR **30 % des dépenses de R&D ≤ 100 M€** (5 % au-delà) — taux de droit
  commun **confirmé** (BOI-BIC-RICI-10-10-30-10, en vigueur 13/08/2025) ; CII 20 %
  (≤ 400 000 €/an) pour prototypes/nouveaux produits.
  ⚠️ La LF 2025-127 (art. 55-58) a resserré l'**assiette** (forfait fonctionnement
  43 %→40 %, exclusion du régime « jeunes docteurs » et de certains frais de brevets),
  **sans** toucher au taux de 30 %.
- **2027** : ✅ CIR 30 % **inchangé** (aucune mesure LF 2027). **CII : 2027 est la dernière année**
  de dépenses éligibles en l'état du droit (CGI art. 244 quater B : dépenses exposées jusqu'au
  31/12/2027 ; le texte LF 2027 ne le proroge pas — ✅ vérifié 24/12/2026 : aucune occurrence de
  « 244 quater B » dans les textes n° 155, T.A. 40 et n° 283) → dater chaque dépense d'innovation.
  → https://bofip.impots.gouv.fr/bofip/14709-PGP.html/ACTU-2025-00105 (LF 2025 art. 56 : CII prorogé jusqu'au
  31/12/2027, taux 30 % → 20 % pour les dépenses exposées dès le 01/01/2025) ·
  https://hayot-expertise.fr/blog/loi-de-finances-2027-mesures-cles-pme ·
  https://www.legifiscal.fr/actualites-fiscales/4638-plf-2027-statut-jei-cir-cii-maintenus.html
- **Eligibility — evaluate against the profile**: 🟡 ouvert quelle que soit l'APE, **si** la R&D /
  innovation est **réelle et documentée** (la qualification R&D est subjective — ne pas l'affirmer).
- **Sources**: ✅ https://bofip.impots.gouv.fr/bofip/6483-PGP.html/identifiant=BOI-BIC-RICI-10-10-30-10-20250813 ·
  https://bofip.impots.gouv.fr/bofip/14709-PGP.html/ACTU-2025-00105 (loi n° 2025-127 du 14/02/2025)

### C4 — Redevance d'occupation du domicile  · confidence: high
- **What**: la SARL verse un loyer au gérant pour le bureau à domicile
  (déductible à l'IS ; revenu foncier côté gérant).
- **Amount**: ✅ proportionné à l'usage pro réel (surface, exclusivité).
- **For this profile**: 🟡 siège = domicile → pertinent, nécessite un accord écrit.
- **Source**: ✅ https://bofip.impots.gouv.fr/bofip/1688-PGP.html

### C5 — Frais de bureau à domicile (quote-part)  · confidence: high
- **What**: quote-part loyer / EDF / chauffage / internet / assurance,
  au prorata (m² bureau ÷ m² logement).
- **For this profile**: ✅ télétravail structurel.
- **Source**: https://bofip.impots.gouv.fr/bofip/7671-PGP.html

### C6 — PER individuel  · confidence: high
- **What**: cotisations déductibles du revenu professionnel.
- **Ceiling**: ✅ 10 % du bénéfice pro dans la limite de 8 PASS (+ 15 % de la fraction entre 1 et
  8 PASS pour le volet TNS/Madelin). ✅ **Règle de l'année de référence** (BOI-IR-BASE-20-50-20 § 80 :
  « retenir le PASS de l'année civile précédant celle du versement » ; impots.gouv « Épargne retraite »,
  màj 07/04/2026 : plafond 2026 = 10 % des revenus 2025, min 4 710 € / max 37 680 €) : le plafond des
  versements de l'année N se calcule sur le PASS N-1. → versements **2026** : max **37 680 €** (PASS 2025
  47 100 €) ; versements **2027** : max **38 448 €** (PASS 2026 48 060 €, plancher 4 806 €) ; le **PASS 2027 =
  48 900 €** (arrêté du 18/11/2026, NOR CPPS2630731A, JO 28/11/2026 ; 2026 : 48 060 €) ne sert qu'aux
  versements **2028** (max 39 120 €). ✅ **CORRECTED 24 Dec 2026** : la version antérieure du pack donnait
  « ~38 448 € (2026) » — faux pour 2026 (c'est le plafond 2027). ✅ Independent check 24 Dec 2026 : règle
  PASS N-1 confirmée sur BOI-IR-BASE-20-50-20 § 80 (« retenir le PASS de l'année civile précédant celle du
  versement », CGI ann. III art. 41 ZZ bis) et § 100 (revenus N-1) ; impots.gouv « Épargne retraite »
  (07/04/2026) : plafond N = 10 % des revenus N-1, min 4 710 € / max 37 680 € sur le PASS de « cette même
  année » (N-1). Arithmétique vérifiée : 0,1 × 8 × 47 100 / 48 060 / 48 900 = 37 680 / 38 448 / 39 120 €.
- **For this profile**: ✅ TNS.
- **Sources**: ✅ https://www.impots.gouv.fr/particulier/epargne-retraite (plafond 2026 : min 4 710 € / max 37 680 €) ·
  https://bofip.impots.gouv.fr/bofip/1124-PGP.html/identifiant=BOI-IR-BASE-20-50-20-20260217 (§ 80, PASS N-1) ·
  PASS 2027 : https://www.service-public.gouv.fr/entreprendre/actualites/A15386 ·
  https://www.legisocial.fr/actualites-sociales/8273-plafond-securite-sociale-2027-4-075-mois-impacts-paie.html (arrêté 18/11/2026, JO 28/11/2026)

### C7 — Intérêts sur compte courant d'associé  · confidence: high
- **What**: la SARL déduit les intérêts versés au gérant sur ses avances.
- **Taux max déductible (clôtures 2026)** : ✅ 4,55 % (31/12/2025) · 4,33 % (clôtures du 30/06 au
  29/09/2026) · 4,40 % / 4,43 % / 4,45 % pour les clôtures du 30/09 au 30/12/2026 (BOFiP
  BOI-BIC-CHG-50-50-30, versions du 05/08/2026 et du 25/11/2026 — ✅ vérifié 24/12/2026 ; taux
  trimestriels T4 2025 4,30 %, T1 2026 4,31 %, T2 2026 4,35 %, T3 2026 4,63 %).
  **⚠️ Clôture au 31/12/2026 : taux publié fin janvier – mi-février 2027** ; taux 2027 inconnus
  au 24/12/2026 — `⚠️ to verify`.
- **For this profile**: ✅ il a un compte courant d'associé.
- **Sources**: ✅ https://bofip.impots.gouv.fr/bofip/5505-PGP.html ·
  https://www.legifiscal.fr/actualites-fiscales/4750-comptes-courants-associes-taux-maximum-deduction-interets-clotures-4e-trimestre-2026.html

### C8 — Mécénat (art. 238 bis)  · confidence: high
- **What**: ✅ **60 %** de réduction d'IS sur les dons à organismes d'intérêt
  général (plafond 20 000 € ou 0,5 % du CA, report 5 ans).
- **For this profile**: ✅.
- **Source**: ✅ https://bofip.impots.gouv.fr/bofip/6495-PGP.html

### C9 — Madelin santé/prévoyance · RC pro · homme-clé · presse pro · syndicat  · confidence: high
- **What**: primes et cotisations pro déductibles (assurance RC pro,
  prévoyance/santé Madelin, abonnements presse métier, cotisation SYNTEC…).
- **For this profile**: ✅ (au réel justifié).
- **Sources**: https://bofip.impots.gouv.fr/bofip/803-PGP.html ·
  https://www.impots.gouv.fr/particulier/questions/je-verse-une-cotisation-syndicale-comment-puis-je-la-deduire

### C10 — Déduction forfaitaire 10 % vs frais réels  · confidence: high
- **What**: le gérant (art. 62 CGI) choisit chaque année entre l'abattement
  10 % et ses frais réels justifiés. Revenus 2025 (déclarés 2026) : ✅ min **509 €** / max
  **14 555 €** (BOI-BAREME-000035 §70, version du 17/02/2026 — ✅ vérifié 24/12/2026 sur le BOFiP).
  Revenus 2026 (déclarés 2027) : ⚠️ **non publiés** au 24/12/2026 — le texte LF 2027 (n° 413, non
  promulgué) indexe le barème IR de **+2,2 %** (art. 2 : 11 600 → 11 855 €, 29 579 → 30 230 € ;
  ✅ vérifié sur le texte Sénat n° 283), les planchers/plafonds suivront → `⚠️ to verify (2027 not confirmed)`.
  → https://bofip.impots.gouv.fr/bofip/10855-PGP.html ·
  https://www.legifiscal.fr/actualites-fiscales/4427-revenus-2025-deduction-forfaitaire-traitements-salaires.html
- **For this profile**: ✅ à simuler chaque année (télétravail + déplacements peuvent faire
  pencher vers le réel).
- **Source**: ✅ https://www.impots.gouv.fr/particulier/questions/comment-puis-je-beneficier-de-la-deduction-forfaitaire-de-10

---

### C11 — IS à taux réduit 15 %  · confidence: high
- **What**: ✅ 15 % d'IS sur les **42 500 € premiers de bénéfice** (25 % au-delà).
- **Condition**: ✅ SARL à l'IS, CA < 10 M€, capital ≥ 75 % détenu par des personnes
  physiques. **Automatique** sur la 2065.
- **2027**: ✅ **inchangé** (CGI art. 219 ; aucune mesure LF 2027). La contribution exceptionnelle
  des grandes entreprises est prorogée (CA ≥ 1,5 Md€ — hors scope).
- **Sources**: ✅ https://bofip.impots.gouv.fr/bofip/2062-PGP.html ·
  https://hayot-expertise.fr/blog/loi-de-finances-2027-mesures-cles-pme

### C12 — CFE : exonération création & base minimale  · confidence: high
- **What**: ✅ exonération de CFE **l'année de création** ; ✅ exonération de la
  cotisation minimale si **CA ≤ 5 000 €**.
- **Condition**: ✅ entreprise nouvelle ; déposer le Cerfa 1447-C-SD avant fin de
  l'année de création.
- **Source**: ✅ https://www.impots.gouv.fr/professionnel/questions/devrai-je-acquitter-une-cfe-lannee-de-la-creation-de-mon-entreprise

### C13 — Amortissement des frais de constitution  · confidence: high
- **What**: ✅ étaler les frais de création (notaire, INPI, annonce légale)
  sur **2 à 5 ans** plutôt que tout déduire l'année 1.
- **Condition**: ✅ frais de constitution portés à l'actif ; société récente.
- **Source**: ✅ https://bofip.impots.gouv.fr/bofip/1808-PGP.html

### C14 — Exonération de TVA sur la formation professionnelle  · confidence: high (conditionnel)
- **What**: ✅ TVA à **0 %** sur les prestations de formation professionnelle
  continue (art. 261-4-4° CGI), via l'**attestation 3511-SD**.
- **Condition**: ✅ `activite_formation` + **NDA obtenu** puis attestation. ⚠️ Effet de
  bord : la TVA d'amont sur la part formation devient **non déductible** → si activité
  **mixte** (conseil TVA 20 % + formation exonérée), appliquer un **prorata de
  déduction** de TVA.
- **Source**: ✅ https://bofip.impots.gouv.fr/bofip/943-PGP.html · https://www.service-public.fr/professionnels-entreprises/vosdroits/R19113

### C15 — Fiscalité des placements de trésorerie d'entreprise  · confidence: medium
- **What**: ℹ️ si la société détient des placements (compte à terme, contrat de
  capitalisation), les produits suivent des règles d'imposition propres (report possible
  jusqu'au dénouement pour certains contrats). **Information only** — the skill does not
  recommend placing cash, nor which product: that is an investment decision for the
  gérant with their accountant or financial advisor.
- **Condition**: ✅ placements existants ou envisagés par le gérant lui-même.
- **Source**: ✅ https://bofip.impots.gouv.fr/bofip/4421-PGP.html

### C16 — Abandon de créance en compte courant (retour à meilleure fortune)  · confidence: medium
- **What**: ℹ️ un abandon de créance en compte courant d'associé peut être assorti d'une
  clause de retour à meilleure fortune — mécanisme juridique à connaître, **pas une
  recommandation** : structuring is for the accountant and a lawyer.
- **Condition**: ✅ `contrats/compte courant d'associé actif` ; montage avec le comptable.
- **Source**: ✅ https://bofip.impots.gouv.fr/bofip/4601-PGP.html

### C17 — Déductibilité de la rémunération du gérant  · confidence: high
- **What**: ℹ️ la rémunération du gérant TNS (y compris un complément décidé avant
  clôture) est une **charge déductible du résultat IS** si elle correspond à un travail
  effectif et n'est pas excessive. **Information only** — the skill does not suggest an
  amount or a timing; the level of remuneration is a decision for the gérant and the
  accountant (social charges, retirement rights and cash position all weigh on it).
- **Condition**: ✅ régime dirigeant TNS ; travail effectif ; rémunération non exagérée.
- **Source**: ✅ https://bofip.impots.gouv.fr/bofip/4397-PGP.html

### N10 — Achat < 500 € HT : déduction immédiate  · confidence: high
- **Trigger**: facture d'équipement / mobilier / logiciel de valeur unitaire
  **< 500 € HT**.
- **Nudge**: « Déductible **immédiatement** (pas d'amortissement à étaler). »
- **Source**: ✅ https://bofip.impots.gouv.fr/bofip/2109-PGP.html

## 📅 DEADLINES — SARL à l'IS, monthly normal VAT regime

- **CA3 TVA** : chaque mois, dépôt/paiement entre le **15 et le 24** du mois suivant. ✅
  → https://impots.gouv.fr/le-regime-reel-normal-dates-limites-de-transmission-des-ca3
- **Acomptes IS** : ✅ **15 mars / 15 juin / 15 sept / 15 déc**.
  → https://impots.gouv.fr/professionnel/calendrier-fiscal
- **Déclaration de résultats (2065 + liasse)** : ✅ ~**4-19 mai** (exercice clos 31/12).
- **CFE** : ✅ solde **décembre**.
- **DAS2** : ✅ **31 janvier** — seulement si honoraires versés à des tiers ; sinon néant.
- **⚠️ Si la société était au régime simplifié de TVA (CA12)** : ✅ **RSI TVA supprimé au
  1er janvier 2027** (LF 2025 art. 38). Bascule automatique vers le réel normal : CA3
  **trimestrielle** si CA N-1 ≤ 1 M€ (1,1 M€ en cours d'année), sinon mensuelle ; dernière CA12
  (exercice clos 31/12/2026) au plus tard le **4 mai 2027** ; aucun acompte juillet/décembre 2027
  pour les exercices civils. Les exploitants agricoles (RSA) ne sont pas concernés.
  → https://www.impots.gouv.fr/actualite/le-regime-simplifie-dimposition-la-tva-est-supprime-compter-du-1er-janvier-2027
- **Facturation électronique** : ✅ réception obligatoire **depuis le 1er septembre 2026** ; émission
  + e-reporting pour PME/micro au **1er septembre 2027** (report possible par décret au plus tard
  au 1er décembre 2027 — aucun décret au 24/12/2026 ; l'amendement d'exclusion des PME voté à
  l'Assemblée le 03/11/2026 est tombé avec le rejet du PLF le 04/11). E-reporting : mensuel au
  réel normal trimestriel, par décade au réel normal mensuel.
  → Loi n° 2023-1322 (LF 2024) art. 91, III : https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000048727444
  (« à compter du 1er septembre 2027 … Un décret peut fixer une date ultérieure, qui ne peut être postérieure au
  1er décembre 2027 ») · https://www.impots.gouv.fr/je-passe-la-facturation-electronique (réception effective
  depuis le 01/09/2026, page màj 01/09/2026) ·
  https://www.impots.gouv.fr/actualite/le-regime-simplifie-dimposition-la-tva-est-supprime-compter-du-1er-janvier-2027 ·
  https://www.legifiscal.fr/actualites-fiscales/4718-facturation-electronique-assemblee-vote-moratoire-pme-absence-portail-public.html

---

## ⚠️ TO VERIFY — do not quote firm figures

- **ACRE & exonérations de début d'activité** : sources **contradictoires** sur
  l'éligibilité d'un **gérant majoritaire TNS** (certaines l'excluent, d'autres non ;
  ACRE = exonération partielle ~12 mois, sur demande). La fenêtre dépend de la **date de
  création** (`legal_registration_date` → ~12 mois après). **Ne pas affirmer** : renvoyer à une
  vérification URSSAF/comptable. Source : https://www.urssaf.fr/accueil/exoneration-acre-createur.html
  ✅ **Réforme LFSS 2026 (art. 23) + décret n° 2026-69 du 06/02/2026** : exonération ACRE
  **plafonnée à 25 %** pour les créations/reprises à compter du **01/01/2026** (EI, sociétés) et du
  **01/07/2026** (micro) ; **demande obligatoire** auprès de l'URSSAF au plus tard le **60e jour**
  suivant le début d'activité. → https://entreprendre.service-public.gouv.fr/actualites/A18795
- **Chèques-vacances ANCV en solo** : même piège que le CESU — l'octroi au dirigeant
  suppose (selon les sources) la **qualité d'employeur**. Éligibilité d'un gérant TNS
  **sans salarié** incertaine → à confirmer, ne pas présenter comme acquis.
- **Zonage CFE (QPV / bassin urbain à dynamiser, ZFU, ZRR…)** : exonérations possibles mais
  elles **dépendent de l'adresse exacte du siège** → à vérifier auprès de la commune / des
  impôts locaux avant toute affirmation. Ne jamais supposer un zonage. ⚠️ **pending** — LF 2027 (art. 26,
  texte n° 413 voté le 18/12/2026, non promulgué) prorogerait les zonages BUD / ZRCV / ZDP jusqu'à fin 2027 (✅ contenu
  vérifié 24/12/2026 sur le T.A. Sénat n° 40, art. 26 adopté conforme en nouvelle lecture : CGI
  art. 44 sexdecies et 1463 A/1463 B « 2026 » → « 2027 », art. 44 septdecies durée 8 → 9 ans,
  art. 111-II LF 2020 (ZRCV) « 2026 » → « 2027 »).
- **Crédit d'impôt formation du dirigeant (art. 244 quater M CGI)** : ❌ **SUPPRIMÉ
  — NE JAMAIS LE PROPOSER.** Ne s'appliquait qu'aux heures de formation réalisées
  jusqu'au **31/12/2024** ; non reconduit pour 2025, puis **abrogé par la loi de
  finances 2026** (loi n° 2026-103 du 19/02/2026, art. 17). Si l'utilisateur y
  croit encore, le détromper. *Vérifié 07/2026.* (Les frais de formation restent,
  eux, des charges déductibles normales — c'est seulement le crédit d'impôt qui
  disparaît.)
  Source : https://bofip.impots.gouv.fr/bofip/14982-PGP.html/ACTU-2026-00044
- **Forfait télétravail 2,70 €/jour** : réservé aux **salariés**. Pour un gérant
  TNS c'est frais réels, pas ce forfait. Ne pas proposer le forfait comme tel.
- **PEE / PERCO / intéressement** : ❌ impossible en solo sans salarié.
- **CESU ceiling (C1)**: ✅ chiffre 2026 confirmé (2 591 € exonération; 1 830 € déductibilité).
- **Titres-restaurant pour dirigeant TNS solo** : éligibilité non tranchée → à vérifier.
- **Réforme 2026** : ✅ abattement forfaitaire **26 %** appliqué automatiquement par
  l'URSSAF sur l'assiette des cotisations TNS (info à afficher, rien à « activer »).
  **2027** : ✅ toujours en vigueur ; aucune mesure propre aux cotisations TNS identifiée dans la
  LFSS 2027 (⚠️ texte adopté le 18/12/2026, non promulgué ; ✅ vérifié 24/12/2026 : aucune occurrence
  de « L. 131-6 » ni « dividendes » dans les textes Sénat n° 138 et n° 281). Taux 2027 indexés sur le PASS 2027
  (48 900 €) — utiliser le simulateur URSSAF.
  → https://www.urssaf.fr/accueil/independant/comprendre-payer-cotisations/reforme-cotisations-independants.html ·
  https://www.legifiscal.fr/vie-affaires/plfss-2027-tableau-synthese-principales-mesures.html

---

## Verification notes (10 July 2026)

**Summary of fact-checking run against official French tax authorities (impots.gouv.fr, BOFIP, URSSAF, service-public.fr):**

- **Figures checked**: 42 quantitative claims and legal requirements
- **Confirmed on official sources**: 40
- **Corrected**: 0 (see below)
- **Unconfirmed (soft wording applied)**: 1

**⚠️ Correction proposed by the automated pass — REJECTED as wrong:**

1. **CIR rate (C3)**: the automated (haiku) fact-check proposed changing the CIR rate
   from 30% to **20%**. This was **incorrect and has been reverted** by a human check on
   10 July 2026: the standard CIR rate remains **30 %** on R&D expenses ≤ €100M (5 % above),
   per BOI-BIC-RICI-10-10-30-10 (in force 13/08/2025). The LF 2025-127 tightened the CIR
   *base* (forfait 43→40 %, dropped "jeunes docteurs"/patent items), not the headline rate.
   *Lesson: automated corrections must themselves be human-verified before trust.*

**Items confirmed against official sources:**

- Meal expense limits (5.50 € home, 21.40 € ceiling) → BOFIP ACTU-2026-00008
- CESU ceilings (2,591 € exemption, 1,830 € deductibility) → URSSAF Particuliers 2026
- IS reduced rate (15% on first 42,500 €, 25% above) → BOFIP 2062-PGP
- CFE exemptions (creation year, CA ≤ 5,000 €) → impots.gouv.fr official guidance
- Immediate deduction threshold (500 € HT) → BOFIP 2109-PGP
- Mécénat reduction (60%, up to 20,000 € or 0.5% CA) → BOFIP 6495-PGP
- Current account interest rates (4.44–4.55% early 2026) → BOFIP 5505-PGP ACTU-2026-00002
- PER ceiling (10% of professional income, ~38,448 €) → impots.gouv.fr/particulier/epargne-retraite — ⚠️ corrected 24 Dec 2026: 2026 ceiling is 37 680 € (PASS N-1 rule), 38 448 € applies to 2027 contributions (see C6)
- JEI criteria → see C2; status eligibility and profit-tax exemption must be checked separately.
- Formation tax credit abolition → Law n° 2026-103, article 17 (BOFIP ACTU-2026-00044)
- Mileage rates not revalued for 2026 → BOFIP ACTU-2026-00009
- 26% TNS abatement in force → URSSAF Réforme de l'assiette sociale 2026
- Deadline dates (CA3, acomptes IS, 2065, CFE, DAS2) → impots.gouv.fr calendrier fiscal

**Unconfirmed (marked with ⚠️, wording softened):**

- Forfait 10% abattement max amount (14,555 €) — the minimum 509 € is confirmed; max figure could not be verified on a single authoritative source. Applied cautionary tag and soft wording.

**Residual risks requiring human accountant verification:**

1. Mileage rate exact figures by power class (3 CV, 4 CV, 5–7 CV) — source pages reference rate tables but did not display the full numerical schedules in fetched content. File notes state rates are "carried over from 2025" which aligns with BOFIP guidance, but the specific euro amounts per km by power class should be confirmed against the current barème on impots.gouv.fr/simulateur-bareme-kilometrique or directly in BOI-BAREME-000003.
2. Forfait 10% abattement ceiling (14,555 €) — while minimum 509 € is confirmed, the maximum needs verification against latest 2026 indexed amounts.
3. ACRE eligibility for TNS gérant majoritaire — source guidance contains contradictory language; confirm with URSSAF directly.
4. Chèques-vacances (ANCV) for solo TNS — eligibility conditional on employer status; not confirmed for solo profiles.
5. Formation TVA exoneration (C14) — conditions are confirmed, but application to mixed-activity firms (prorata deduction) should be discussed with accountant.
6. JEI and CIR/CII eligibility (C2, C3) — while the rules are confirmed, the R&D activity classification is subjective and requires documentation review.

**Advisory:** This file is a baseline reference pack and should always be reviewed by a tax professional before relying on any single rule. Figures for 2026 are indexed annually and may shift; confirm applicable rates with official simulators or your accountant for the exact tax year in question.

**Security review correction (7 October 2026):** C2 previously used a 2025 creation
cutoff for the JEI profit-tax exemption. BOI-BIC-CHAMP-80-20-20-20 §1 excludes companies
created from 1 January 2024. Status, profit-tax exemption and local-tax relief now have
separate eligibility checks; the July verification notes did not establish that distinction.

## Changelog — 2027 update (24 Dec 2026)

Legend (two-source rule, 24 Dec 2026): **adopted** = published official text or official notice read, cited with
≥ 1 official + 1 independent source · **unchanged** = 2026 value positively re-confirmed on an official page ·
**pending** = not yet published for 2027, or only *voted* (LF/LFSS 2027 voted 18 Dec 2026, awaiting Conseil
constitutionnel + JO; content read on senat.fr texts but not promulgated) — 2026 value kept, `⚠️ to verify`.

| Item | 2026 → 2027 | Status | Source |
|---|---|---|---|
| Header | LF 2027 / LFSS 2027 status banner added — verified 24 Dec 2026 (independent check): 6 referrals n° 2026-919 DC, no CC decision, no JO publication | pending (voted 18 Dec 2026, not promulgated) | assemblee-nationale.fr dossier PLF 2027 · legifiscal.fr/actualites-fiscales/4798 · 4801 · conseil-constitutionnel.fr · senat.fr pjl26-283 |
| N2 barème km | 2023 barème carried over; 2027 barème not published; +10 % floor fell on 4 Nov 2026 — verified 24 Dec 2026 (independent check): BOI-BAREME-000001 v. 20/07/2023 is the live table; no barème provision in texts 155 / T.A. 40 / 283; source URL corrected (ACTU-2026-00009 is the fuel barème) | pending | BOI-BAREME-000001 · legifiscal 4691 · 4784 |
| N3 repas | 5,50 € / 21,40 € kept — 2026 values verified 24 Dec 2026 (independent check) on BOI-BNC-BASE-40-60-60 (18 Feb 2026) | pending | BOI-BNC-BASE-40-60-60 · culture-rh.com (17 Dec 2026: 2027 values awaited) |
| N6 cadeaux | 73 € TTC kept — verified 24 Dec 2026 (independent check) on BOI-BIC-CHG-40-60-10 | unchanged / 2027 not confirmed | BOFiP 992-PGP · CCI Paris IdF (25 Jun 2026) |
| C1 CESU | 2 591 € / 1 830 € kept — 2 591 € confirmed 24 Dec 2026 via economie.gouv.fr (10 Apr 2026) + edenred.fr / MACSF (arrêté itself not opened) | pending (no 2027 arrêté found) | economie.gouv.fr · arrêté 23 Dec 2025 (2026 value) |
| C2 JEI | JEII (LF 2026 art. 23) + local-tax exemptions to 31 Dec 2028 — verified 24 Dec 2026 (independent check) on BOFiP ACTU-2026-00067; 15 % R&D threshold **corrected: absent from the final text** (no art. 44 sexies-0 A change in texts 155 / T.A. 40 / 283) | adopted (LF 2026) / not adopted (LF 2027) | bofip ACTU-2026-00067 · senat.fr tas26-040, pjl26-283 |
| C3 CIR/CII | CIR 30 % unchanged; CII 20 %, last year of eligible expenses = 2027 — verified 24 Dec 2026: BOFiP ACTU-2025-00105 (LF 2025 art. 56) + no « 244 quater B » in LF 2027 texts | adopted (LF 2025 art. 56) | BOFiP ACTU-2025-00105 · BOI-BIC-RICI-10-10-30-10 · hayot-expertise.fr · legifiscal 4638 · senat.fr |
| C6 PER | **corrected**: ceiling of year N = 10 % × 8 × PASS N-1 → 2026 contributions max 37 680 € (pack wrongly said 38 448 €); 2027 contributions max 38 448 €; 39 120 € only for 2028 (PASS 2027 48 900 €, A15386 updated 2 Dec 2026, +1,74 %) — verified 24 Dec 2026 (independent check) on BOI-IR-BASE-20-50-20 § 80/§ 100 and impots.gouv.fr | adopted (PASS arrêté 18 Nov 2026, JO 28 Nov 2026) | impots.gouv.fr/particulier/epargne-retraite (7 Apr 2026) · BOI-IR-BASE-20-50-20 § 80 · A15386 · legisocial 8273 |
| C7 CCA | Q4 2026 closings 4,40–4,45 %; 31 Dec 2026 rate due Jan–Feb 2027 — verified 24 Dec 2026 (independent check) on BOFiP (also 4,33 % for closings 30 Jun–29 Sep 2026, wording clarified) | adopted (BOFiP 25 Nov 2026) / pending | BOI-BIC-CHG-50-50-30 · legifiscal 4750 |
| C10 abattement 10 % | 509 € / 14 555 € confirmed for 2025 income; 2026-income values not published (barème +2,2 % in LF 2027) — verified 24 Dec 2026 (independent check) on BOI-BAREME-000035 §70 and Sénat text 283 art. 2 | adopted (2025 income) / pending | BOI-BAREME-000035 · legifiscal 4427 |
| C11 IS 15 % | 42 500 € band unchanged — verified 24 Dec 2026 (independent check): no art. 219 change in LF 2027 texts | unchanged | CGI art. 219 · hayot-expertise.fr |
| Deadlines | RSI TVA abolished 1 Jan 2027 (CA3 quarterly/monthly, last CA12 4 May 2027); e-invoicing reception since 1 Sep 2026, emission 1 Sep 2027 (decree deferral max 1 Dec 2027, none issued) — verified 24 Dec 2026 on impots.gouv.fr actualité 22 Sep 2026 + Légifrance art. 91 III (quoted text) + impots.gouv.fr e-invoicing page (1 Sep 2026) | adopted (LF 2025 art. 38; loi 2023-1322 art. 91 III) | impots.gouv.fr actualité 22 Sep 2026 · Légifrance JORFARTI000048727444 · impots.gouv.fr « Je passe à la facturation électronique » · hayot-expertise.fr · legifiscal 4718 |
| To verify — ACRE | 25 % cap from 1 Jan 2026 (sociétés/EI) and 1 Jul 2026 (micro); 60-day request — verified 24 Dec 2026 on urssaf.fr ACRE page (7 Dec 2026), F11677 (1 Jul 2026), A18795, economie.gouv.fr (6 Mar 2026) (band 36 045–48 060 € for 2026) | adopted (LFSS 2026 art. 23, décret 2026-69) | urssaf.fr/exoneration-acre-createur · entreprendre.service-public F11677 · A18795 · economie.gouv.fr |
| To verify — zonages | BUD/ZRCV/ZDP prorogued to end 2027 — verified 24 Dec 2026 (independent check) on T.A. Sénat n° 40 art. 26 (conforme in nouvelle lecture) | pending (LF 2027 art. 26 voted 18 Dec 2026, not promulgated) | senat.fr tas26-040 · legifiscal PLF 2027 synthesis table |
| To verify — 26 % TNS abatement | in force 2027; no TNS measure in LFSS 2027 — verified 24 Dec 2026 on urssaf.fr, entreprendre.service-public F23890 (8 Oct 2026) and Sénat texts 138 / 281 | unchanged | urssaf.fr · F23890 · senat.fr · legifiscal PLFSS 2027 synthesis |

**Not confirmed for 2027 (2026 values kept):** barème kilométrique, forfait repas, CESU ceilings, 10 %
abattement min/max for 2026 income, CCA rate for 31 Dec 2026 closings, 73 € gift threshold (no revision found).
**Already wrong for 2026 (fixed 24 Dec 2026):** C6 PER — the pack said "~38 448 € (2026)"; the 2026 ceiling is
**37 680 €** (10 % × 8 × PASS 2025), per impots.gouv.fr « Épargne retraite » and BOI-IR-BASE-20-50-20 § 80; 38 448 €
is the 2027 ceiling. Items re-confirmed correct: 15 % IS band, 500 € immediate deduction, mécénat 60 %, CFE rules,
26 % abatement, CIR 30 %.
**Re-confirmed unchanged on an official page (two-source pass, 24 Dec 2026):** IS 15 % / 42 500 € (BOI-IS-LIQ-20-10);
CIR 30 % (BOI-BIC-RICI-10-10-30-10); CII 20 % to 31 Dec 2027 (BOFiP ACTU-2025-00105); 500 € (BOI-BIC-CHG-20-30-10);
mécénat 60 % (BOI-BIC-RICI-20-30-20); 73 € (BOI-BIC-CHG-40-60-10); repas 5,50 / 21,40 € 2026 (BOI-BNC-BASE-40-60-60 +
BOI-BAREME-000035); abattement 10 % 509 / 14 555 € on 2025 income (BOI-BAREME-000035 § 70); barème km 2023 table
(BOI-BAREME-000001); CESU 2 591 € 2026 (economie.gouv.fr); CFE creation-year exemption (impots.gouv.fr 16 Jun 2026);
26 % abatement (F23890); JEI/JEII + local-tax exemptions to 2028 (BOFiP ACTU-2026-00067, F31188 1 Dec 2026); ACRE 25 % /
60 days (urssaf.fr, F11677); RSI TVA abolition (impots.gouv.fr); e-invoicing (impots.gouv.fr + Légifrance art. 91);
PASS 2027 48 900 € (A15386 + legisocial/JO ref.); dividends 18,6 % (F2329).
**Could not re-confirm (blocked or unpublished):** Légifrance pages (JO arrêté PASS 2027, LF 2024 art. 91) are
bot-blocked — art. 91 was verified through the search engine's quoted extract, not by opening the page; urssaf.fr
PASS page still shows 2026 only; CESU arrêté 2026 not opened; 2027 values of barème km, repas, CESU, abattement 10 %
(2026 income) and CCA 31 Dec 2026 are simply not published yet.
**Independent check 24 Dec 2026 — corrections:** C2 15 % JEI threshold downgraded from "unconfirmed" to
"absent from the final text"; N2 source URL (ACTU-2026-00009 = fuel barème) replaced by BOI-BAREME-000001;
C7 "T3 2026" clarified as closings 30 Jun–29 Sep 2026. Secondary URLs (legifiscal 4691/4784/4707/4638/4750/
4427/4718, PLFSS synthesis, hayot-expertise, CCI Paris IdF, legisocial, vie-publique) all reachable (HTTP 200).
