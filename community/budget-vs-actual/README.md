# Budget vs actual and year-end forecast

A monthly budget vs actual for a Qonto account, by cash flow category, and a year-end forecast that updates with every month closed. The budget and the closed months are kept in a [Layerz](https://layerz.cc) model, so next month starts where this one ended.

## Install

1. Connect Qonto. On claude.ai or Claude Desktop, use the official Qonto connector. In Claude Code:
   `claude mcp add --transport http qonto https://mcp.qonto.com/mcp`
2. Connect Layerz. The plugin's `.mcp.json` declares it for Claude Code (`/mcp`, then sign in). Elsewhere, add a custom connector at `https://layerz.cc/mcp`. A free account is enough: it holds one connected source per workspace, which is all this skill needs.
3. Install the plugin from the Qonto marketplace and ask "Am I on budget this year?".

## Skills

| Skill | Ask | What you get |
|---|---|---|
| `budget-vs-actual` | "Close November against my budget" · "Suis-je dans mon budget ?" | Each category budget vs actual for the month and the year to date, the gaps above your threshold with the transactions behind them, and where the year lands against the budget |

## How it works

Each server does what it is best at. The **Qonto MCP** knows your cash flow categories and how you already classified your transactions, the balance the model must tie to, and the notes and receipts behind a variance. **Layerz** keeps the budget (on the plan), the actuals (on a separate layer), the classification rules, the variances and the year-end landing, from one month to the next. The instructions are all in this plugin (`skills/budget-vs-actual/SKILL.md`): nothing is loaded from Layerz at run time.

The actuals can come in two ways. The skill asks; you choose, and can switch later.

| | Connected source | Qonto MCP only |
|---|---|---|
| Setup | Connect Qonto once in the Layerz web app with a Qonto API key (the agent never sees it; revoke it from Qonto at any time) | Nothing beyond the two MCP connections |
| What the model keeps | Every transaction, classified on your own Qonto cash flow categories (one rule per category); the bank check flags any transaction left uncategorised | One total per category and month |
| Monthly close | One sync, whatever the volume; only a new category needs a rule | The agent reads the month again and sums it |
| Volume | Thousands of transactions a month | A few hundred a month |
| Who holds access | Layerz has read access to the account | Nothing leaves Qonto but the monthly totals |

In both cases the Qonto MCP stays in the loop: it turns your own classification into rules, ties the model to the bank balance, and explains each variance with the transactions behind it.

## Scope

Reads Qonto and writes nothing to Qonto. In Layerz, the skill creates one model per organization and fiscal year, then writes each closed month to it after showing you the change. The budget is changed only when you ask. A cash budget, VAT included, not an accounting P&L. Not financial, tax or accounting advice.
