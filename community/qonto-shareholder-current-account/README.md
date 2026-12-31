# Qonto Shareholder Current Account

Rebuilds the shareholder current account (compte courant d'associé) of a
French company from its Qonto transactions: advances by each associate,
repayments, closing and weighted-average balance, and a ready-to-send
evidence block for the accountant.

## What it does

- Reads the Qonto bank accounts over a chosen period (default: current
  calendar year to date).
- Classifies inbound transfers from an associate as advances and outbound
  transfers to an associate as repayments, after the user confirms who the
  associates are and which transactions match them.
- Computes the closing balance and weighted-average balance per associate
  when the opening balance is known.
- Flags what needs a decision: candidate matches, negative balances, expense
  reimbursements, interest items and missing opening balances.

Read-only: it never records an entry, moves money or reclassifies a payment.
It is not tax or legal advice.

## Permissions

Qonto MCP tools used: `get_organization`, `list_bank_accounts`,
`list_labels`, `list_transactions`. No network access, environment variables
or native tools.

## Example prompts

See [PROMPTS.md](PROMPTS.md).
