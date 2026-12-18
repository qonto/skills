# Common foreign vendors

A starting point, not a verdict. Billing entities change, and one group can bill different customers from different entities. **The seller name, address and VAT number printed on the invoice always win** over this page. In Qonto, "the invoice" means the supplier invoice data (`seller.name`, `seller.address.country_code`, `seller.vat_number`, `taxes[]`). If there is no supplier invoice for the debit, say which row you relied on and mark the line "invoice needed".

## Vendors with a public source

Checked on 2026-11-29 on the vendor's own help pages.

| Vendor (as seen in Qonto) | Who bills a French business customer | VAT on the invoice | Treatment | Source |
|---|---|---|---|---|
| AWS, Amazon Web Services | AWS Europe (Amazon Web Services EMEA SARL), through its branches in several countries including France (effective 1 July 2018 for France) | French VAT, unless a special status applies | Domestic purchase: deduct the French VAT shown (line 20). No reverse charge. Check the FR number on the invoice | https://aws.amazon.com/tax-help/european-union/ |
| Google Cloud, Google Workspace | Google Cloud France SARL (Paris) for customers with a legal address in France, since 1 November 2021. Some installment products were still invoiced by Google Ireland Ltd on its behalf until their period ended | Invoices show the address and tax ID of Google Cloud France SARL | Read the invoice: French VAT with a FR number means domestic purchase (line 20). An older invoice from Google Ireland Ltd without VAT means reverse charge (A3) | https://support.google.com/cloud/answer/10874838 |
| Google Ads | Google Ireland Ltd ("Your account is served by Google Ireland Ltd.") | Normally no VAT for an EU business that gave its VAT number | Reverse charge: A3, 08, 20 | https://support.google.com/google-ads/answer/2375370 |
| Stripe (fees) | Stripe supplies its services "from our establishment in Ireland" and does not charge VAT on its fees, except to account holders in a short list of jurisdictions that does not include France (it lists Ireland, Norway, Switzerland or Liechtenstein, United Arab Emirates) | No VAT | See "Stripe and payment fees" below | https://support.stripe.com/questions/global-taxation-of-stripe-fees |

## French sellers despite a foreign-looking name

These companies are established in France according to their own legal pages. A purchase from them is a domestic purchase, never reverse charge: deduct the French VAT the invoice shows, if any (line 20). Some items, such as bank fees, may carry no VAT at all. Still check the seller VAT number on the supplier invoice: a group can bill some products from another entity.

| Vendor (as seen in Qonto) | Legal entity per its own page | Source |
|---|---|---|
| Mistral AI (".ai" name) | "Mistral AI, a French limited joint-stock corporation", registered office 15 rue des Halles, 75001 Paris; the terms add that the contracting entity may be an affiliate named in an order form | https://legal.mistral.ai/terms/commercial-terms-of-service |
| OVH, OVHcloud | OVH SAS, RCS Lille Métropole 424 761 419, registered office 2 rue Kellermann, 59100 Roubaix | https://www.ovhcloud.com/fr/terms-and-conditions/ |
| Qonto (subscription, fees) | QONTO SA, RCS Paris 819 489 626, registered office 6 impasse Bonne Nouvelle, 75010 Paris, VAT number FR 10819489626 | https://legal.qonto.com/fr |

Checked on 2026-11-29. Qonto's FX fees on card payments (`qonto_fee`, `fx_card`) are left out of the base anyway (SKILL.md, step 3).

## Vendors to read on the invoice

No official page found that settles the billing entity for French customers. Do not assume: read the invoice.

| Vendor | What to look for | Usual outcome once the invoice is read |
|---|---|---|
| Twilio | Seller entity and country, tax shown. Usage is often billed monthly and paid by several card debits | Read the invoice. Split by invoice, never apply a whole invoice to each debit |
| TikTok Ads | Seller entity and country, tax shown, our VAT number printed or not | Read the invoice. Do not trust the debit's `vat_amount`: a 20 % figure on such a debit is typically the amount divided by 1.2 |
| ElevenLabs | Seller entity and country, tax shown | Read the invoice |
| Meta (Facebook, Instagram ads) | Seller name and country. Third-party sources report invoices from Meta Platforms Ireland Ltd for EU advertisers, without VAT once a valid VAT number is set in the ad account | EU seller, no VAT: A3. Foreign VAT shown: Trap 2 (VAT number missing in Payment Settings) |
| OpenAI (ChatGPT, API) | Seller: reports vary between OpenAI, L.L.C. (United States) and OpenAI Ireland Ltd | Either way a foreign seller of services without French VAT: A3. VAT ID is set in the billing preferences of the organisation |
| Other SaaS, design, dev and productivity tools (for example Microsoft, Adobe, Notion, Slack, Figma, Framer, GitHub, Atlassian, Zoom, Canva, Shopify, HubSpot, Mailchimp, LinkedIn ads, Apple, Anthropic) | Seller entity and its country; whether French VAT, foreign VAT or no VAT is shown; whether our VAT number is printed | French VAT with FR number: line 20. No VAT, foreign seller: A3. Foreign VAT: Trap 2 |

These rows are hints to confirm on the supplier invoice, nothing more. This page makes no claim about which entity bills Twilio, TikTok Ads, ElevenLabs, OpenAI, Meta or the other tools listed.

## Currency and names are hints, not verdicts

- A label in USD or CAD, or a debit with a foreign `local_currency`, says how the card was charged, not where the seller is established. A French seller can bill in dollars, a foreign seller can bill in euros.
- A name ending in ".ai", "Labs", "Inc" or written in English proves nothing either (see Mistral AI above).
- The seller country and VAT number on the supplier invoice decide.

## Stripe and payment fees

- Stripe usually takes its fees from the payouts, so no Stripe debit appears in Qonto: the incoming payout is net of fees. Ask for the monthly fee invoice or tax report from the Stripe dashboard to get the fee amount per month. Same for marketplaces that keep a commission before paying out.
- Open question, to confirm with the accountant: whether card payment processing fees are a taxable service to self-assess (A3) or a VAT-exempt payment service. Stripe's page only says to consult a tax advisor about self-accounting. Other Stripe products billed as software (Billing, Radar, Tax) are ordinary services bought from abroad. Never decide this silently: show the fee total separately with status "to confirm with your accountant".

## Patterns that are not reverse charge

- Hotel, restaurant, taxi, train or flight abroad, car rented abroad, trade fair or event abroad: taxed where it happens (service-public F37527, special cases). Not on the CA3. The foreign VAT on them is not deductible in France.
- A French subsidiary or branch of a foreign group that bills French VAT with a valid FR number: domestic purchase.
- Card payments in a foreign currency to a seller established in France: domestic purchase (the currency does not decide; the seller's VAT country does).

## Customs and couriers

A courier (DHL, UPS, FedEx and the like) or a customs broker may invoice duties, fees and an amount labelled import VAT. Since 2022 a VAT-registered importer self-assesses import VAT on its CA3 (A4, I1 to I6, 20 and 24), from the import data pre-filled in its professional space. Do not deduct VAT from a courier invoice on its own: match it with the import declaration and the pre-filled data, and flag it for the accountant if they do not agree.
