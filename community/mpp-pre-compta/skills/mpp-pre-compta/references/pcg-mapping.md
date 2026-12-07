# PCG mapping: from a Qonto transaction to an account

Every account below exists in the Plan comptable général applicable to fiscal years opened from 1 January 2025 (ANC
regulation 2014-03 as amended by ANC regulation 2022-06, consolidated edition of 1 January 2026). Labels are the
official ones. Accounts are written on 6 digits by padding the official number with zeros (6226 becomes 622600), the
way most French software writes them. If the user's existing chart already uses another sub-account for the same
thing (their accountant's plan, a previous FEC), use theirs: inherit, never rewrite.

Sources:
- PCG, consolidated edition at 1 January 2026, ANC:
  https://www.anc.gouv.fr/files/anc/files/1_Normes_fran%C3%A7aises/recueil/2026/PCG--1er-janvier-2026.pdf
- ANC regulation 2022-06 (the reform that, among other things, moved penalties out of exceptional items and asset
  disposals into operating items):
  https://www.anc.gouv.fr/files/anc/files/1_Normes_fran%C3%A7aises/Reglements/2022/R2022_06/R2022_06.pdf

"Default VAT" is what to expect on a French invoice for that nature. It is a hint to estimate the VAT at stake on a
missing receipt and to sanity-check a Qonto `vat_rate`. The VAT actually booked always comes from the invoice or
from Qonto, never from this column. Deduction limits: `vat-rules.md`.

Accounts deliberately absent: closing-only accounts (depreciation 68, provisions and reversals 78, stock changes
603 and 71). No bank movement corresponds to them, so a bank pre-journal never uses them.

## Expenses (class 6)

| Nature, typical counterparties | Account | PCG 2026 label | Default VAT | Notes |
|---|---|---|---|---|
| Raw materials and components transformed into what is sold | 601000 | Achats stockés - Matières premières et fournitures | normal | Resold as is: 607000 |
| Packaging bought to ship or present goods | 602600 | Emballages | normal | Shipping itself: 624000 |
| Study or service bought that goes into what the company sells (freelancer on a client project) | 604000 | Achats d'études et prestations de services | normal | A whole job subcontracted: 611000 |
| Equipment or works bought to be built into a client job | 605000 | Achats de matériel, équipements et travaux | normal | Kept by the company: fixed asset |
| Electricity, gas, water, fuel | 606100 | Fournitures non stockables (eau, énergie, etc.) | normal (rate on the invoice) | Fuel: deduction depends on the vehicle, `vat-rules.md` |
| Small equipment and cleaning products, not capitalised | 606300 | Fournitures d'entretien et de petit équipement | normal | Repairs: 615500 |
| Office supplies (paper, ink) | 606400 | Fournitures administratives | normal | |
| Other consumables | 606800 | Autres matières et fournitures | normal | Last resort among 606x |
| Goods bought for resale as is | 607000 | Achats de marchandises | per product | Service businesses do not use it |
| Subcontracting a whole job | 611000 | Sous-traitance générale | normal | |
| Leasing with purchase option, equipment or vehicle | 612200 | Crédit-bail mobilier | normal | Property: 612500 |
| Office, workshop, coworking rent | 613200 | Locations immobilières | only if the invoice shows it | Many rents carry no VAT |
| Software subscription (SaaS), hosting, equipment or vehicle rental | 613500 | Locations mobilières | normal | Some firms use 615600 or 651000 for software; follow the existing plan |
| Service charges called by landlord or building manager | 614000 | Charges locatives et de copropriété | only if the invoice shows it | |
| Works on premises (painting, plumbing) | 615200 | Entretien et réparation sur biens immobiliers | normal | Improvements are capitalised |
| Repair of equipment or vehicles | 615500 | Entretien et réparation sur biens mobiliers | normal | |
| Maintenance contract, managed IT | 615600 | Maintenance | normal | |
| Insurance premiums | 616000 | Primes d'assurances | none | Insurance is VAT exempt; a separate insurance tax may appear on the notice |
| Professional publications, technical books | 618300 | Documentation technique | per product | General press: 618100 |
| Seminars, conferences, trade show tickets | 618500 | Frais de colloques, séminaires, conférences | normal | |
| Small items fitting nowhere else | 618000 | Divers | normal | Prefer a precise account |
| Temp agency, staff on loan | 621100 | Personnel intérimaire | normal | |
| Commission paid to a marketplace, agent or business finder | 622200 | Commissions et courtages sur ventes | normal | Payment processor fees: 627800 |
| Accountant, lawyer, consultant, statutory auditor | 622600 | Honoraires | normal | |
| Registry fees, bailiff, court costs | 622700 | Frais d'actes et de contentieux | per invoice | |
| Online ads, printing, sponsoring visibility | 623000 | Publicité, publications, relations publiques | normal | Foreign ad platforms: reverse charge, `vat-rules.md` |
| Client gifts | 623400 | Cadeaux à la clientèle | normal | Deduction capped, `vat-rules.md` |
| Tips, small donations | 623800 | Divers (pourboires, dons courants) | none | |
| Parcels and freight (Colissimo, carriers) | 624000 | Transports de biens et transports collectifs du personnel | normal | Inbound 624100, outbound 624200 if the plan splits them |
| Train, flight, taxi, ride-hailing, car rental for a trip | 625100 | Voyages et déplacements | reduced or normal | Passenger transport VAT excluded from deduction, `vat-rules.md` |
| Moving the company's premises | 625500 | Frais de déménagement | normal | |
| Hotel, parking, tolls during a mission | 625600 | Missions | per invoice | Accommodation for managers and staff: VAT excluded |
| Business meals, receptions | 625700 | Réceptions | intermediate | Deductible with a compliant invoice |
| Postage, registered mail, internet and phone plans | 626000 | Frais postaux et de télécommunications | normal | The PCG has one account for both |
| Bank fees, Qonto subscription and fees, card commissions | 627000 | Services bancaires et assimilés | per invoice | Qonto: one invoice for many fee lines, SKILL.md step 3.2 |
| Payment processor commissions (Stripe, SumUp, PayPal) | 627800 | Autres frais et commissions sur prestations de services | per invoice | Payouts are not sales, see balance sheet table |
| Professional body membership | 628100 | Concours divers (cotisations) | per invoice | |
| Tax on salaries | 631100 | Taxe sur les salaires | none | |
| Employer training contribution (called with social charges) | 633300 | Contribution unique des employeurs à la formation professionnelle | none | A training course bought is a service, not this |
| CFE, CVAE and other direct taxes | 635100 | Impôts directs (sauf impôts sur les bénéfices) | none | |
| Property tax | 635120 | Taxes foncières | none | |
| Registration duties, tax stamps | 635400 | Droits d'enregistrement et de timbre | none | |
| Other taxes (company vehicle taxes, sign tax) | 637800 | Taxes diverses | none | |
| Social contributions of a self-employed manager, called in their name | 646000 | Cotisations sociales personnelles de l'exploitant | none | Ask the legal form: an assimilated employee goes through payroll |
| Occupational health service | 647500 | Médecine du travail, pharmacie | none | |
| Works council, meal vouchers employer share, gift vouchers | 647000 | Autres cotisations sociales | none | 647200 / 647400 if the plan splits them |
| Brand or patent licence, franchise fee | 651000 | Redevances pour concessions, brevets, licences, marques, procédés, solutions informatiques, droits et valeurs similaires | normal | |
| Author's rights, image or music licence | 651600 | Droits d'auteur et de reproduction | per invoice | |
| Contract penalties, forfeits | 658100 | Pénalités sur marchés (et dédits payés sur achats et ventes) | none | |
| Tax and criminal fines, late payment surcharges | 658200 | Pénalités, amendes fiscales et pénales | none | Not deductible for tax (CGI art. 39, 2) |
| Interest on a bank loan, overdraft charges | 661100 | Intérêts des emprunts et dettes | none | Only with the loan schedule, SKILL.md step 3.5 |
| Exchange loss on a supplier or client invoice | 656000 | Pertes de change sur créances et dettes commerciales | none | Financial items: 666000 |
| Exchange loss on a currency account, loan or investment | 666000 | Pertes de change financières | none | |
| Corporate income tax instalments | see 444000 | | | The charge (695) is a closing entry |

## Revenue (class 7)

| Nature | Account | PCG 2026 label | Default VAT | Notes |
|---|---|---|---|---|
| Services invoiced (consulting, development, subscriptions sold) | 706000 | Prestations de services | normal | VAT due on receipt by default for services |
| Goods resold as is | 707000 | Ventes de marchandises | per product | VAT due at delivery, not at payment |
| Products made by the company | 701000 | Ventes de produits finis | per product | |
| Building works invoiced | 704000 | Travaux | per job | Subcontractors in construction: reverse charge |
| Re-invoiced costs, business finder fee received | 708000 | Produits des activités annexes | normal | |
| Sublet office, equipment rented out | 708300 | Locations diverses | per contract | |
| Shipping costs charged to clients | 708500 | Ports et frais accessoires facturés | same as the sale | |
| Operating grant | 741000 | Subventions d'exploitation | none | Investment grant: not here |
| Insurance indemnity, forfeit received | 758000 | Indemnités et autres produits | none | |
| Sale price of a fixed asset | 757000 | Produits des cessions d'immobilisations incorporelles et corporelles | per asset | Book value (657) is a closing entry |
| Dividends received by a holding | 761000 | Produits de participations | none | |
| Interest received on a loan to another company | 763000 | Revenus des autres créances | none | |
| Interest on a savings or term account | 768000 | Autres produits financiers | none | |
| Exchange gain on an invoice | 756000 | Gains de change sur créances et dettes commerciales | none | |
| Exchange gain on a currency account | 766000 | Gains de change financiers | none | |

## Balance sheet movements (classes 1 to 5)

None of these is income or expense. Confidence is medium at best when the counterparty makes it obvious (the tax
office, the social security collector), and the partner and capital lines always need the user's confirmation.

| Movement | Account | PCG 2026 label | Notes |
|---|---|---|---|
| The bank side of every line | 512000 | Banques | One sub-account per Qonto account if the user has several (512100, 512200...) |
| Transfer between two of the organization's accounts | 580000 | Virements internes | One entry per leg; nets to zero |
| VAT paid to the tax office (monthly or quarterly return) | 445510 | TVA à décaisser | |
| VAT credit refunded by the tax office | 445670 | Crédit de TVA à reporter | |
| Self-assessed VAT due on EU or foreign purchases | 445200 | TVA due intracommunautaire | Debit side depends on the right to deduct (445660, the expense, or 471000), SKILL.md step 3.4 |
| Deductible VAT on goods and services | 445660 | TVA sur autres biens et services | |
| Deductible VAT on fixed assets | 445620 | TVA sur immobilisations | |
| VAT collected | 445710 | TVA collectée | |
| Corporate income tax instalment or balance | 444000 | État - Impôts sur les bénéfices | |
| Net salary paid | 421000 | Personnel - Rémunérations dues | Payroll entry comes from payslips |
| Social security collector (Urssaf) for employees | 431000 | Sécurité sociale | |
| Pension, health insurance and other social bodies | 437000 | Autres organismes sociaux | |
| Income tax withheld at source paid to the tax office | 442100 | Prélèvements à la source (Impôt sur le revenu) | |
| Partner lends to or is repaid by the company | 455000 | Associés - Comptes courants | Never inferred from the label alone |
| Dividends paid | 457000 | Associés - Dividendes à payer | Requires the shareholders' decision; tax withheld is separate |
| Capital paid in | 101300 | Capital souscrit - appelé, versé | Never inferred from the label alone |
| Sole trader's personal draws or contributions | 108000 | Compte de l'exploitant | Sole traders only |
| Loan received | 164000 | Emprunts auprès des établissements de crédit si non-inscrits dans le compte 167 | Instalments: capital here, interest in 661100, needs the schedule |
| Deposit paid (rent, guarantee) | 275100 | Dépôts | Returned deposit: same account, credit |
| Cash withdrawal or deposit | 530000 | Caisse | Withdrawal: debit 530000, credit 512000 |
| Payment processor or marketplace payout (Stripe, PayPal, SumUp, Apple App Store, Google Play, Amazon) | 467000 | Divers comptes débiteurs et produits à recevoir | One sub-account per processor or platform (for example 467100 Stripe). Never a sale with French VAT, even under a "Chiffre d'affaires" category: sales are booked gross from the processor's or platform's report. App stores: no 445710 line, VAT "to confirm", `vat-rules.md` |
| Supplier, for shared invoices (step 3.2) | 401000 | Fournisseurs | Auxiliary account per supplier (QONTO) |
| Computer, phone, office equipment bought | 218300 | Matériel de bureau et matériel informatique | Asset or expense: accountant's call |
| Industrial machine, tools | 215400 | Matériels industriels | |
| Furniture | 218400 | Mobilier | |
| Vehicle | 218200 | Matériel de transport | Passenger car VAT not deductible |
| Unknown, waiting for an answer | 471000 | Comptes d'attente | Always with a question in the trace file |

## Qonto cashflow categories and labels as hints

Each transaction already carries its category as `cashflow_category` `{id, name}` (and `cashflow_subcategory`), with
the name the organization sees, usually French ("Chiffre d'affaires", "Logiciels", "Frais bancaires"). The category
list tool returns English names for the same categories, so do not rely on it: read the name on the transaction.
Labels come from `list_labels`. Names are set by each organization, so match words, not exact names: lower-case,
strip accents, and look for these words in either language. A hit raises a line to medium confidence at most, and
only if the counterparty does not contradict it. A counterparty rule always wins (an Apple or Stripe payout under
"Chiffre d'affaires" is still a payout, 467000).

| Words in the category or label (English / French) | Account |
|---|---|
| software, saas, subscription, hosting / logiciel, logiciels, abonnement, hebergement | 613500 |
| rent, office, coworking / loyer, bureau, locaux | 613200 |
| marketing, ads, advertising / publicite, communication | 623000 |
| travel, transport, train, flight, taxi / voyage, deplacement, avion | 625100 |
| hotel, parking, toll / hotel, stationnement, peage | 625600 |
| restaurant, meal, food (business) / restaurant, repas, reception | 625700 |
| fuel, energy, electricity / carburant, essence, energie, electricite | 606100 |
| telecom, phone, internet, mobile / telephone, telecommunications | 626000 |
| supplies, office supplies / fournitures | 606400 |
| equipment, hardware / materiel, equipement | 606300, or 218300 if durable (SKILL.md step 3.6) |
| legal, accounting, professional fees / comptable, comptabilite, avocat, honoraires, juridique | 622600 |
| insurance / assurance | 616000 |
| bank fees, qonto / frais bancaires, banque | 627000 |
| tax (excluding VAT and corporate tax) / impots, taxes | 635100 or 637800, by counterparty |
| vat / tva | 445510 (payment) or 445670 (refund) |
| salary, payroll / salaire, salaires, paie | 421000 |
| social charges / urssaf, charges sociales, cotisations | 431000 or 646000, by legal form |
| sales, revenue, client / ventes, chiffre d'affaires, encaissement | 706000 or 707000, by activity, unless the counterparty is a processor or marketplace (467000) |
| transfer, internal / virement interne, transfert | 580000 (check both legs, SKILL.md step 2.5) |

## Counterparty hints for common vendors

Hints, not rules: the entity that invoices depends on the customer's country and contract, and changes over time.
The supplier invoice record (seller name, `seller.vat_number`, country) is what decides; without it, the reverse
charge question stays open.

| Counterparty | Usual account | VAT hint |
|---|---|---|
| Google Cloud, Google Workspace | 613500 | Invoiced to French customers by Google Cloud France SARL, French VAT expected on the invoice |
| OVH, OVHcloud | 613500 | OVH SAS, French company, French VAT expected |
| Mistral AI | 613500 | Mistral AI, French SAS, French VAT expected |
| OpenAI, ElevenLabs | 613500 | Read the invoice: the selling entity varies, often outside France, so a possible reverse charge |
| Twilio | 613500, or 626000 for SMS and voice if the plan splits them | Read the invoice, same as above |
| TikTok, Meta (Facebook, Instagram ads) | 623000 | Read the invoice: usually an entity outside France with no French VAT, so a possible reverse charge |
| Qonto | 627000 | Monthly invoice shared by many fee lines, SKILL.md step 3.2; read the VAT on the invoice |
| Stripe fees | 627800 | Read the invoice; payouts themselves are 467000 |
| Apple App Store, Google Play payouts | 467000 | Platform acts as seller to the customer, no 445710 line, `vat-rules.md` |

## Confidence, summarised

- High: a readable invoice gives the nature, or an unambiguous counterparty (telecom operator, insurer, the tax office
  for a VAT payment).
- Medium: the counterparty or a Qonto category points to one account, with no invoice to confirm.
- Low: anything else. Low lines go to 471000, never to a guessed account.
