# Qonto AI Skills

> **Already installed a skill?** Some skills have new names.
> [Find your skill's new name and how to update it](#renamed-skills).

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

Auto-update is off for this marketplace by default. To get new versions without asking, run `/plugin`, open
**Marketplaces**, select `qonto` and turn auto-update on. Or add this to `~/.claude/settings.json`, or to a
project's `.claude/settings.json` to turn it on for everyone working in that project:

```json
{
  "extraKnownMarketplaces": {
    "qonto": {
      "source": { "source": "github", "repo": "qonto/skills" },
      "autoUpdate": true
    }
  }
}
```

An admin can set the same entry in managed settings to turn it on for the whole organization.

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

## Renamed skills

Find the name you installed in the first column and its current name in the second.

<!-- renames:start -->

| Old name | New name |
|---|---|
| `mpp-fin-exercice` | `mpp-year-end-tax-prep-france` |
| `mpp-pre-compta` | `mpp-books-ready-check-france` |
| `mpp-tva-autoliquidation` | `mpp-reverse-charge-vat-france` |
| `qonto-rgpd-register` | `gdpr-register` |
| `qonto-fisca-copilot` | `forgotten-tax-check` |
| `qonto-prescription-guard` | `invoice-limitation-guard-france` |
| `qonto-working-cap-bfr` | `working-capital-forecast` |
| `argentier-btp` | `argentier-construction-invoicing-france` |
| `cruscotto-fatture` | `invoice-board-italy` |

<!-- renames:end -->

In Claude Code, an installed plugin moves to its new name, with its settings, once the marketplace is refreshed:
with auto-update on, or by running `/plugin marketplace update qonto`.

In Codex, Copilot CLI and the skills CLI, a copy installed under an old name gets no more updates. Remove it the way
you installed it, then install the new name with the commands above.

## Contribute

Open a pull request that adds `community/<plugin-name>/`. The pull request template lists what the format check
expects. Everything in a pull request is public, the Qonto team reviews every plugin before it merges, and
contributions are published under the [MIT License](LICENSE).
