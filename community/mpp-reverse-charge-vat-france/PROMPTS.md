# Example prompts: mpp-reverse-charge-vat-france

Invoke with `/mpp-reverse-charge-vat-france <your request>`, or just ask in plain language: the skill's description triggers it.

## Getting started
- "Which of my foreign subscriptions need reverse-charge VAT this month?"
- "Quelles lignes de la CA3 pour l'autoliquidation d'octobre ?"
- "J'ai payé Google Ads et un abonnement américain sans TVA, je déclare quoi ?"

## Going further
- "Check my AWS and Google Cloud invoices: is there French VAT on them or do I self-assess?"
- "Un fournisseur m'a facturé de la TVA irlandaise, est-ce que je peux la déduire ?"
- "I bought parts from a German supplier and imported goods from China this quarter: what goes in B2, A4 and the I lines?"
- "List every foreign purchase of September with its seller VAT number and the CA3 line it goes to"
- "Which of these foreign purchases are not deductible (gifts, travel)?"

## Chain it
- "Now prepare the full CA3 for the month" : continue with `qonto-vat-return`, adding the reverse-charge lines from this skill
- "Find the missing invoices before I file" : run `qonto-receipt-hunter`
