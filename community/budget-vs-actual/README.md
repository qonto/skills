# Budget vs actual and year-end forecast

A monthly budget vs actual for a Qonto account, by cash flow category, and a year-end forecast that updates with every month closed. The budget and the monthly totals of the closed months are kept in a [Layerz](https://layerz.cc) model, so next month starts where this one ended.

## Install

1. Connect Qonto. On claude.ai or Claude Desktop, use the official Qonto connector. In Claude Code:
   `claude mcp add --transport http qonto https://mcp.qonto.com/mcp`
2. Connect Layerz. The plugin's `.mcp.json` declares it for Claude Code (`/mcp`, then sign in). Elsewhere, add a custom connector at `https://layerz.cc/mcp`. A free account is enough.
3. Install the plugin from the Qonto marketplace and ask "Am I on budget this year?".

## Skills

| Skill | Ask | What you get |
|---|---|---|
| `budget-vs-actual` | "Close November against my budget" · "Suis-je dans mon budget ?" | Each category budget vs actual for the month and the year to date, the gaps above your threshold with the transactions behind them, and where the year lands against the budget |

## How it works

Each server does what it is best at. The **Qonto MCP** knows your cash flow categories and how you already classified your transactions, the balance the model must tie to, and the notes and receipts behind a variance. **Layerz** keeps the budget (on the plan), the monthly actuals (on a separate layer), the variances and the year-end landing, from one month to the next. The instructions are all in this plugin (`skills/budget-vs-actual/SKILL.md`): nothing is loaded from Layerz at run time.

Each month, the agent reads the transactions through the Qonto MCP, sums them by cash flow category and writes the totals to Layerz. No Qonto API key is involved.

## What Layerz stores

Layerz stores the budget, and a data source holding one total per cash flow category and month plus the month-end bank balances (visible in the model's Sources panel). Individual transactions, counterparties, notes and variance explanations are not sent to Layerz: they stay in the chat. The skill says this before you confirm the first build.

## Scope

Reads Qonto and writes nothing to Qonto. In Layerz, the skill creates one model per organization and fiscal year, then writes each closed month to it after showing you the change. The budget is changed only when you ask. A cash budget, VAT included, not an accounting P&L. Not financial, tax or accounting advice.
