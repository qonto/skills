#!/usr/bin/env python3
"""Build the marketplace manifests and the README rename table.

    python3 .github/scripts/marketplace.py            # regenerate all three outputs
    python3 .github/scripts/marketplace.py --check    # exit 1 if they are out of date

Every directory under featured/ and community/ that carries .claude-plugin/plugin.json is one
entry. The tier is the top-level folder. The marketplace workflow regenerates the manifests and
the README table on main.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TIERS = ("featured", "community")

MARKETPLACE = {
    "name": "qonto",
    "owner": {"name": "Qonto", "url": "https://qonto.com"},
    "description": "Agent Skills for business banking and financial tools on Qonto. "
                   "Featured plugins are built by Qonto, community plugins are reviewed by Qonto before they ship.",
}

# Former plugin name -> current name (None when removed). Claude Code moves installed plugins to the new name.
# Append-only: a user who refreshes the marketplace late still needs every old entry.
RENAMES: dict[str, str | None] = {
    "mpp-fin-exercice": "mpp-year-end-tax-prep-france",
    "mpp-pre-compta": "mpp-books-ready-check-france",
    "mpp-tva-autoliquidation": "mpp-reverse-charge-vat-france",
    "qonto-rgpd-register": "gdpr-register",
    "qonto-fisca-copilot": "forgotten-tax-check",
    "qonto-prescription-guard": "invoice-limitation-guard-france",
    "qonto-working-cap-bfr": "working-capital-forecast",
    "argentier-btp": "argentier-construction-invoicing-france",
    "cruscotto-fatture": "invoice-board-italy",
}

CLAUDE_OUT = ROOT / ".claude-plugin" / "marketplace.json"
CODEX_OUT = ROOT / ".agents" / "plugins" / "marketplace.json"
README = ROOT / "README.md"
README_START, README_END = "<!-- renames:start -->", "<!-- renames:end -->"


def plugins() -> list[tuple[str, Path, dict]]:
    out = []
    for tier in TIERS:
        base = ROOT / tier
        if not base.is_dir():
            continue
        for d in sorted(base.iterdir()):
            manifest = d / ".claude-plugin" / "plugin.json"
            if d.is_dir() and manifest.is_file():
                out.append((tier, d, json.loads(manifest.read_text(encoding="utf-8"))))
    return out


def claude_entry(tier: str, d: Path, m: dict) -> dict:
    e = {
        "name": m["name"],
        "source": f"./{tier}/{d.name}",
        "description": m.get("description", ""),
        "version": m.get("version", "0.1.0"),
        "category": tier.capitalize(),
        "tags": sorted(set(m.get("keywords", [])) | {tier}),
    }
    for k in ("author", "homepage", "repository", "license"):
        if k in m:
            e[k] = m[k]
    return e


def codex_entry(tier: str, d: Path, m: dict) -> dict:
    return {
        "name": m["name"],
        "source": {"source": "local", "path": f"./{tier}/{d.name}"},
        "description": m.get("description", ""),
        "policy": {"installation": "AVAILABLE"},
        "category": tier.capitalize(),
        "tags": sorted(set(m.get("keywords", [])) | {tier}),
    }


def render() -> tuple[str, str]:
    found = plugins()
    claude = dict(MARKETPLACE, plugins=[claude_entry(t, d, m) for t, d, m in found])
    if RENAMES:
        claude["renames"] = RENAMES
    codex = {
        "name": MARKETPLACE["name"],
        "interface": {"displayName": "Qonto"},
        # Codex reads .claude-plugin/plugin.json when a plugin has no .codex-plugin/plugin.json, so every plugin is listed.
        "plugins": [codex_entry(t, d, m) for t, d, m in found],
    }
    return json.dumps(claude, indent=2) + "\n", json.dumps(codex, indent=2) + "\n"


def render_readme(text: str) -> str:
    before, _, rest = text.partition(README_START)
    _, end, after = rest.partition(README_END)
    if not end or text.count(README_START) != 1 or text.count(README_END) != 1:
        raise ValueError(f"README.md must contain one ordered pair of {README_START} and {README_END}")

    rows = ["| Old name | New name |", "|---|---|"]
    for old, current in RENAMES.items():
        seen = {old}
        while current in RENAMES:
            if current in seen:
                raise ValueError(f"Cycle in RENAMES for {old}")
            seen.add(current)
            current = RENAMES[current]
        if current is not None:
            rows.append(f"| `{old}` | `{current}` |")

    return before + README_START + "\n\n" + "\n".join(rows) + "\n\n" + README_END + after


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="check the manifests and README rename table")
    args = ap.parse_args()
    claude, codex = render()
    readme = render_readme(README.read_text(encoding="utf-8"))
    outputs = {CLAUDE_OUT: claude, CODEX_OUT: codex, README: readme}
    if args.check:
        stale = [p for p, want in outputs.items()
                 if not p.is_file() or p.read_text(encoding="utf-8") != want]
        for p in stale:
            print(f"out of date: {p.relative_to(ROOT).as_posix()}")
        return 1 if stale else 0
    for path, content in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    print("Wrote " + ", ".join(str(p.relative_to(ROOT)) for p in outputs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
