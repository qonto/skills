# Qonto AI Skills

A marketplace of [Agent Skills](https://agentskills.io) for [Qonto](https://qonto.com), packaged as plugins for
Claude, Codex, GitHub Copilot and other agents.

The skills in this marketplace use the [Qonto MCP server](https://docs.qonto.com/mcp/overview) to read and act on
your Qonto account.

> [!NOTE]
> The Qonto MCP server cannot move money. At most it creates a transfer request, which a member with approval rights
> signs in the Qonto app with their own two-factor authentication. See
> [what the MCP server can and cannot do](https://docs.qonto.com/mcp/capabilities).

> [!IMPORTANT]
> Every call runs as you through OAuth, so there are no API keys to share and an agent never goes beyond your role.
> Read more in [security and limits](https://docs.qonto.com/mcp/security), and the
> [terms and disclosures](https://docs.qonto.com/mcp/terms-and-disclosures) before you connect.

## Install

Connect the Qonto MCP server first, then add the skills. Pick your agent below.

<details open>
<summary><b>Claude Code</b></summary>

```bash
claude mcp add --transport http qonto https://mcp.qonto.com/mcp
```

Run `/mcp` to sign in to Qonto, then add the marketplace and the plugins you want.

```
/plugin marketplace add qonto/skills
/plugin install veto@qonto
/reload-plugins
```

Every plugin in the table below installs as `<plugin>@qonto`. Pull updates with `/plugin marketplace update qonto`.

</details>

<details>
<summary><b>Claude Desktop, claude.ai and Cowork</b></summary>

Plugins need a paid plan (Pro, Max, Team or Enterprise).

1. In **Customize › Connectors**, add Qonto and sign in.
2. In **Customize › Plugins**, choose **Add › Add marketplace › Add from a repository** and enter `qonto/skills`.
3. Install the plugins you want from the list.

</details>

<details>
<summary><b>Codex</b></summary>

```bash
codex mcp add qonto --url https://mcp.qonto.com/mcp
codex plugin marketplace add qonto/skills
codex plugin add veto@qonto
```

The first command opens the Qonto sign-in in your browser.

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

```bash
copilot mcp add --transport http qonto https://mcp.qonto.com/mcp
copilot plugin marketplace add qonto/skills
copilot plugin install veto@qonto
```

</details>

<details>
<summary><b>Cursor, Gemini CLI and other agents</b></summary>

[Connect the Qonto MCP server](https://docs.qonto.com/mcp/install/quickstart) in your agent, then install the skills
with the [skills CLI](https://github.com/vercel-labs/skills).

```bash
npx skills add qonto/skills
```

It asks which skills to install and for which agents. `--skill veto` picks one skill and `-g` installs for every
project. Needs Node.js 22.20 or later.

</details>

## Available skills

<!-- Generated from every plugin's .claude-plugin/plugin.json after each merge to main. Do not edit the table by hand. -->
<!-- skills:start -->
| Plugin | Title | What it does | Author | Tier |
|---|---|---|---|---|
| [`alphacor-micro-urssaf`](./community/alphacor-micro-urssaf) | Micro-entrepreneur URSSAF declaration | Prepares a French micro-entrepreneur's URSSAF declaration from cash actually received: amounts per activity box, card refunds and own-account transfers excluded, possible personal top-ups, loans and client refunds listed to confirm, estimated contributions, deadline, and the micro-enterprise and VAT franchise thresholds with the projected crossing month. | [Alexandre Cornu (AlphaCor)](https://github.com/freeman20606-rgb) | community |
| [`alphacor-year-end-cutoff`](./community/alphacor-year-end-cutoff) | Year-end cut-off file | Builds the year-end cut-off file for the accountant from the Qonto account: prepaid expenses, invoices not received, revenue invoiced in advance, revenue to invoice, receivables to review and bank position at closing, each with its evidence. | [Alexandre Cornu (AlphaCor)](https://github.com/freeman20606-rgb) | community |
| [`argentier`](./community/argentier) | Find savings in my spending | Finds the money a business can stop spending: true recurring run-rate, duplicate tools, ghost and new subscriptions, price increases and FX fees, with a ranked savings plan, cheaper alternatives and cancellation messages. | [Kevin MAMERI](https://github.com/kevinMPO) | community |
| [`argentier-btp`](./community/argentier-btp) | Construction quote to cash | Quote-to-cash for French building trades: compliant quotes (VAT 20, 10, 5.5 percent or reverse charge, ten-year insurance mention), then deposit, progress and final invoices linked to the quote, retention tracking and payment links. | [Kevin MAMERI](https://github.com/kevinMPO) | community |
| [`argentier-cash-forecast`](./community/argentier-cash-forecast) | 13-week cash forecast | 13-week cash forecast built client by client: real payment delays, recurring flows learned from history, base, stress and upside scenarios, lowest week, actions to take, and a 12-month outlook. | [Kevin MAMERI](https://github.com/kevinMPO) | community |
| [`argentier-client-portfolio`](./community/argentier-client-portfolio) | Client concentration risk | Share of revenue of the top client and top 3, clients paying later and later or buying less, a risk score for the top 10 and the actions to take before it hits cash. | [Kevin MAMERI](https://github.com/kevinMPO) | community |
| [`argentier-client-referrals`](./community/argentier-client-referrals) | Client thank-you and referrals | Ranks the clients who paid last month, then writes a thank-you and a referral ask for the best ones, a review request for every client of the month, and an anonymous post about the month's work. | [Kevin MAMERI](https://github.com/kevinMPO) | community |
| [`argentier-founder-pay`](./community/argentier-founder-pay) | Founder pay planner | Tells a founder how much the business can afford to pay them this month and next quarter, after commitments, tax provisions and a safety buffer, and compares the ways to take it by legal form (France). | [Kevin MAMERI](https://github.com/kevinMPO) | community |
| [`argentier-price-update`](./community/argentier-price-update) | Price update planner | Margin lost to rising direct costs over 12 months, excluding VAT on both sides, the suppliers driving it, the price increase that restores it in four options from new quotes only to targeted, and the announcement letter. | [Kevin MAMERI](https://github.com/kevinMPO) | community |
| [`argentier-quote-followup`](./community/argentier-quote-followup) | Quote follow-up | Turns pending quotes into signed work: real signature rate, quotes probably won already, a ranked list to chase this week and one follow-up message per quote, with the revenue at stake. | [Kevin MAMERI](https://github.com/kevinMPO) | community |
| [`argentier-upsell`](./community/argentier-upsell) | Upsell finder | Measures which offers clients buy together or next, and how long after, from 24 months of invoice lines, lists the clients who bought one but not its complement, times the offer and writes it for each. | [Kevin MAMERI](https://github.com/kevinMPO) | community |
| [`meet2invoice`](./community/meet2invoice) | Meeting to invoice | Turn a sales meeting artifact (transcript, notes, calendar event) into a Qonto quote and, on acceptance, a finalized invoice sent from Qonto — with VAT handled per country and a confirmation before every write. | [Dr. Martin Kaiser – Kaiser Data & AI](https://kaiser-data-ai.de) | community |
| [`mpp-fin-exercice`](./community/mpp-fin-exercice) | Year-end tax prep | For a French company at corporate tax (SAS, SASU, SARL, EURL), a few weeks before the fiscal year ends: estimates the year's result from Qonto, computes the corporate tax with official rates, then ranks the legal levers still open before closing (director pay vs dividends, current account interest, mileage allowance, equipment, cut-off), each with the amount at stake, the rule, its source and a date. | [Ma Ptite Paperasse](https://github.com/maptitepaperasse) | community |
| [`mpp-pre-compta`](./community/mpp-pre-compta) | Books-ready check | For a French business on Qonto, before handing a period or fiscal year to the books: audits what is missing (receipts, unmatched supplier invoices, bank balance tie-out, internal transfers, VAT figures to check), proposes a French chart of accounts (PCG 2026) entry for every transaction with its VAT split, confidence and reason, and writes a pre-journal in the 18-column FEC layout that any accounting software can import. | [Ma Ptite Paperasse](https://github.com/maptitepaperasse) | community |
| [`mpp-tva-autoliquidation`](./community/mpp-tva-autoliquidation) | Foreign purchases &amp; reverse-charge VAT | For a French VAT-registered company: finds the purchases from foreign suppliers in Qonto (SaaS, cloud, ads, EU goods, imports), sorts out which ones need French reverse-charge VAT (autoliquidation) and which do not (vendor already billed French VAT, foreign VAT billed by mistake), then gives the base and VAT per rate and the exact 3310-CA3 lines for the VAT due and the VAT deducted, with sources. | [Ma Ptite Paperasse](https://github.com/maptitepaperasse) | community |
| [`nexyzen-clearing-scout`](./community/nexyzen-clearing-scout) | Invoice set-off finder | Find money frozen in unpaid invoices and settle it without bank transfers. | [pepinfor](https://github.com/fpagano) | community |
| [`qonto-accountant-requests`](./community/qonto-accountant-requests) | Answer my accountant's requests | Turns an accountant's request for missing documents into a ready-to-review reply: finds the bank statements, transaction receipts and invoices asked for in Qonto, lists what is attached and what is still to provide, and drafts the answer. | [HALLUCINE](https://github.com/contact998) | community |
| [`qonto-asset-registry`](./community/qonto-asset-registry) | Fixed-asset register | Read-only fixed-asset register and insurance inventory built from Qonto transactions and supplier invoices. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-board-pack`](./community/qonto-board-pack) | Monthly investor update | Monthly investor and banker update generator for Qonto accounts. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-brand-shield`](./community/qonto-brand-shield) | Brand protection check | Brand protection radar for Qonto accounts. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-carbon-ledger`](./community/qonto-carbon-ledger) | Carbon footprint estimate | Spend-based carbon footprint estimator for Qonto accounts. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-ceo-cockpit`](./community/qonto-ceo-cockpit) | Company dashboard | One-prompt CEO cockpit for Qonto accounts. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-chargeback-defender`](./community/qonto-chargeback-defender) | Chargeback defense | End-to-end payment dispute handling for Qonto accounts. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-counterparty-watch`](./community/qonto-counterparty-watch) | Client &amp; supplier payment risk | Legal-health radar for the clients and suppliers of a Qonto account. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-crew-onboard`](./community/qonto-crew-onboard) | Employee onboarding | One-sentence financial onboarding (and offboarding) of an employee on Qonto. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-einvoice-ready`](./community/qonto-einvoice-ready) | E-invoicing readiness | French e-invoicing readiness audit for Qonto accounts. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-fisca-copilot`](./community/qonto-fisca-copilot) | Tax co-pilot | Proactive tax co-pilot for a Qonto business account: detects the organization's country and legal form, scans a period's transactions and surfaces the tax reflexes a founder forgets (mileage, reverse-charge VAT on foreign SaaS, missing invoices, non-recoverable hotel VAT) plus under-used tax breaks, each with its source. | [François Guerlez (FRANSYS)](https://github.com/fransys-code) | community |
| [`qonto-grant-scout`](./community/qonto-grant-scout) | Public funding finder | Public-funding scout for Qonto accounts. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-invoice-chaser`](./community/qonto-invoice-chaser) | Late invoice reminders | Intelligent late-invoice chaser for Qonto accounts. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-monthly-close`](./community/qonto-monthly-close) |  | Month-end closing review for Qonto accounts, read-only. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-pay-me-now`](./community/qonto-pay-me-now) | Quote to cash | Quote-to-cash accelerator for Qonto accounts. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-prescription-guard`](./community/qonto-prescription-guard) | Unpaid invoice deadlines | Legal expiry radar for unpaid client invoices on Qonto accounts (France). | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-receipt-hunter`](./community/qonto-receipt-hunter) | Missing receipt finder | Receipt hunter for Qonto accounts. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-reimburse-batch`](./community/qonto-reimburse-batch) |  | Batch expense reimbursement for teams on Qonto. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-rgpd-register`](./community/qonto-rgpd-register) | GDPR processing register | GDPR Article 30 register drafted from a Qonto account's spending. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-sector-benchmark`](./community/qonto-sector-benchmark) | Sector benchmark | Sector health check-up for Qonto accounts. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-shopify-bridge`](./community/qonto-shopify-bridge) |  | E-commerce payout reconciliation for Qonto accounts. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-subscription-audit`](./community/qonto-subscription-audit) | Subscription audit | Complete recurring-spend audit for Qonto accounts. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-supplier-detective`](./community/qonto-supplier-detective) | Supplier payment audit | Forensic audit of supplier invoices and payments on a Qonto account. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-support-cashdesk`](./community/qonto-support-cashdesk) | Customer billing support | Customer-support billing desk for Qonto accounts. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-tax-pilot`](./community/qonto-tax-pilot) | Tax budget planner | French tax radar and cash pilot for Qonto accounts. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-tax-radar`](./community/qonto-tax-radar) | Tax radar | French tax pre-audit ("pré-contrôle fiscal") for Qonto accounts, 100% read-only. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-vat-return`](./community/qonto-vat-return) | French VAT return | French VAT return (CA3, form 3310-CA3) preparer for Qonto accounts. | [seb](https://github.com/SebDeNoocode) | community |
| [`qonto-working-cap-bfr`](./community/qonto-working-cap-bfr) | Working capital and cash \(BFR\) | Cash-flow and working-capital (BFR) assessment for Qonto business owners. | Arnaud Alepee (Qonto) | community |
| [`veto`](./community/veto) | Invoice compliance check | Manages guarded accounts receivable in Qonto for French businesses. | [Abdel-Karim](https://github.com/UnknOownU) | community |
| [`weekly-payment-reconciliation`](./community/weekly-payment-reconciliation) | Weekly payment reconciliation | Matches open client invoices against completed, same-currency Qonto payments. | [Moritz Heininger (snipKI)](https://www.snipki.de) | community |
| [`well`](./community/well) | Board pack | Board-ready finance numbers for Qonto customers: cash, burn, runway, recurring revenue, and what is owed on each side, computed by Well across Qonto and every other connected bank and tool. | [Well](https://wellapp.ai) | community |
<!-- skills:end -->

## Contribute

Ask your AI agent to prepare your skill using the [contributor guide](.github/CONTRIBUTING.md).
With the files ready, [submit a skill](https://github.com/qonto/skills/issues/new?template=submit-skill.yml) or open a pull request adding `community/<plugin-name>/`.

Your files become public when you submit them. Qonto reviews every skill before it joins the marketplace. Contributions are published under the [MIT License](LICENSE).
