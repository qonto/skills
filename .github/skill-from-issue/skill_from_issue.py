#!/usr/bin/env python3
"""Turn a Submit a skill issue into the files of a community plugin.

Used twice by .github/workflows/skill-from-issue.yml: in the read-only job that runs the format check on the result,
and in the job that commits it. It only parses text; nothing from the issue is ever loaded or executed.

    python3 .github/skill-from-issue/skill_from_issue.py build --event "$GITHUB_EVENT_PATH" \
        --meta meta.json --problems problems.md [--pr-body body.md]
    python3 .github/skill-from-issue/skill_from_issue.py fix-comment --report format-check.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTRIB_ROOT = "community"
PLUGIN_ROOTS = ("featured", "community")
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LOGIN_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$")
SEGMENT_RE = re.compile(r"^[A-Za-z0-9._-]+$")
MARKER = "=== "
MARK = "<!-- skill-from-issue -->"
MAX_NAME = 64
MAX_FILES = 100
MAX_PATH = 200
MAX_DEPTH = 8
CONFIRMATIONS = (
    "Nothing private is in these files: no passwords, API keys or tokens, no real IBANs, account, card or transaction data, no names of customers, clients or colleagues, no internal links or identifiers. Every example is made up.",
    "I understand the Qonto team reviews every skill before publishing it, and may ask for changes or decline it.",
    "I agree that my contribution may be published under the MIT License, which lets anyone use, change and share it.",
    "I wrote it or am entitled to license it this way, and it contains nothing owned by someone else.",
)
GUIDE = "https://github.com/qonto/skills/blob/main/.github/CONTRIBUTING.md"


class Problem(Exception):
    """A submission problem that the contributor can fix."""


@dataclass
class Submission:
    plugin: str
    issue: int
    login: str
    user_id: int
    files: list[tuple[str, str]]


def lines_of(text: str) -> list[str]:
    return text.replace("\r\n", "\n").replace("\r", "\n").split("\n")


def form_sections(body: str) -> dict[str, str]:
    lines = lines_of(body)

    def find(heading: str, start: int, last: bool = False) -> int:
        hits = [i for i in range(start, len(lines)) if lines[i].strip() == f"### {heading}"]
        if not hits:
            raise Problem(f"The issue has no **{heading}** section. Open a new one from the Submit a skill form.")
        return hits[-1] if last else hits[0]

    name_at = find("Plugin name", 0)
    files_at = find("Skill files", name_at + 1)
    boxes_at = find("Before publishing", files_at + 1, last=True)
    return {
        "Plugin name": "\n".join(lines[name_at + 1:files_at]).strip(),
        "Skill files": "\n".join(lines[files_at + 1:boxes_at]),
        "Before publishing": "\n".join(lines[boxes_at + 1:]),
    }


def plugin_name(value: str) -> str:
    if not NAME_RE.fullmatch(value) or len(value) > MAX_NAME:
        raise Problem(f"The **Plugin name** must be lowercase letters, numbers and single hyphens, at most {MAX_NAME} "
                      "characters, such as `chase-overdue-invoices`.")
    return value


def require_confirmations(section: str) -> None:
    boxes = [line.strip().replace("- [X] ", "- [x] ", 1) for line in lines_of(section) if line.strip()]
    if boxes != [f"- [x] {statement}" for statement in CONFIRMATIONS]:
        raise Problem("Restore the four original statements under **Before publishing** in the issue description "
                      "and tick each one only if it is true for you.")


def checked_path(path: str, position: int) -> str:
    segments = path.split("/")
    if (not path or len(path) > MAX_PATH or len(segments) > MAX_DEPTH
            or any(s in ("", ".", "..") or not SEGMENT_RE.fullmatch(s) for s in segments)):
        raise Problem(f"File {position} has an invalid path. Use letters, numbers, `.`, `-` and `_`, folders "
                      "separated by `/`, and a path inside your plugin folder such as `skills/<skill-name>/SKILL.md`.")
    return path


def files_from_block(text: str, plugin: str) -> list[tuple[str, str]]:
    lines = lines_of(text)
    first = next((i for i, line in enumerate(lines) if line.startswith(MARKER)), None)
    if first is None:
        raise Problem("No file was found. Each file starts with a line `=== <path>`, for example "
                      "`=== skills/<skill-name>/SKILL.md`.")
    body = lines[first:]
    if any(line.lstrip().startswith("```") for line in lines[:first]):
        while body and not body[-1].strip():
            body.pop()
        if body and body[-1].strip().startswith("```"):
            body.pop()
    raw: list[tuple[str, list[str]]] = []
    for line in body:
        if line.startswith(MARKER):
            raw.append((line[len(MARKER):].strip(), []))
        else:
            raw[-1][1].append(line)
    if len(raw) > MAX_FILES:
        raise Problem(f"A submission holds at most {MAX_FILES} files; this one has {len(raw)}.")
    prefix = f"{CONTRIB_ROOT}/{plugin}/"
    files: list[tuple[str, str]] = []
    seen: set[str] = set()
    for position, (path, content) in enumerate(raw, 1):
        path = checked_path(path.removeprefix(prefix), position)
        if path in seen:
            raise Problem(f"`{path}` appears twice. Send each file once.")
        seen.add(path)
        files.append((path, "\n".join(content).strip("\n") + "\n"))
    for path, _ in files:
        for parent in Path(path).parents:
            if parent.as_posix() in seen:
                raise Problem(f"`{parent}` is a file and also a folder for `{path}`. Rename one of them.")
    return files


def submission(event: dict) -> Submission:
    issue = event["issue"]
    author = issue["user"]
    sections = form_sections(issue.get("body") or "")
    plugin = plugin_name(sections["Plugin name"])
    require_confirmations(sections["Before publishing"])
    comment = event.get("comment")
    if comment is not None:
        if comment["user"]["id"] != author["id"]:
            raise Problem("Only the person who opened this issue can send new files for it.")
        block = comment.get("body") or ""
    else:
        block = sections["Skill files"]
    login, user_id = str(author["login"]), int(author["id"])
    if not LOGIN_RE.fullmatch(login):
        raise Problem("Submissions are taken from personal GitHub accounts only.")
    return Submission(plugin, int(issue["number"]), login, user_id, files_from_block(block, plugin))


def write(sub: Submission, root: Path) -> None:
    for tier in PLUGIN_ROOTS:
        if (root / tier / sub.plugin).exists():
            raise Problem(f"A plugin named `{sub.plugin}` already exists in `{tier}/`. Pick another name and open a new "
                          "Submit a skill issue. To update a published plugin, follow Path A of the contributor guide.")
    pdir = (root / CONTRIB_ROOT / sub.plugin).resolve()
    for rel, content in sub.files:
        target = (pdir / rel).resolve()
        if not target.is_relative_to(pdir):
            raise Problem(f"`{rel}` would land outside the plugin folder.")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")


def fix_comment(message: str) -> str:
    return "\n".join([
        MARK,
        "### Your submission needs a correction\n",
        message + "\n",
        "Paste this whole comment to the AI agent that prepared your skill. It gives you a corrected block, every file "
        f"again: post it as a new comment on this issue and the check runs again. The agent's steps are in the "
        f"[contributor guide]({GUIDE}).",
    ])


def report_comment(report: dict) -> str:
    problems = []
    for finding in report["findings"]:
        if finding["level"] == "fail":
            details = "\n".join(filter(None, (finding["file"], finding["message"], finding["fix"])))
            problems.append("\n".join("    " + line for line in lines_of(details)))
    return fix_comment("\n\n".join(problems))


def pr_body(sub: Submission) -> str:
    return "\n".join([
        f"Submitted by @{sub.login} in #{sub.issue}, through the Submit a skill form. In that issue they ticked every "
        "box under **Before publishing**: nothing private, the Qonto review, the MIT License, and their right to "
        "license the work.\n",
        f"`.github/workflows/skill-from-issue.yml` built these files from the issue. @{sub.login} changes them by "
        f"posting a corrected block on #{sub.issue}, which updates this pull request.",
    ])


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub_ap = ap.add_subparsers(dest="command", required=True)
    build = sub_ap.add_parser("build", help="write the plugin files from the issue event")
    build.add_argument("--event", required=True, help="the GitHub event JSON")
    build.add_argument("--root", default=str(ROOT), help="repository root to write into")
    build.add_argument("--meta", required=True, help="where to write plugin, issue, login and id as JSON")
    build.add_argument("--problems", required=True, help="where to write the issue comment when the issue is refused")
    build.add_argument("--pr-body", help="where to write the pull request description")
    fix = sub_ap.add_parser("fix-comment", help="print the issue comment for a failed format check report")
    fix.add_argument("--report", required=True)
    args = ap.parse_args(argv)

    if args.command == "fix-comment":
        print(report_comment(json.loads(Path(args.report).read_text(encoding="utf-8"))))
        return 0
    try:
        sub = submission(json.loads(Path(args.event).read_text(encoding="utf-8")))
        write(sub, Path(args.root))
    except Problem as e:
        Path(args.problems).write_text(fix_comment(str(e)), encoding="utf-8")
        print(f"refused: {e}", file=sys.stderr)
        return 1
    Path(args.meta).write_text(json.dumps({"plugin": sub.plugin, "issue": sub.issue, "login": sub.login,
                                           "id": sub.user_id, "files": [p for p, _ in sub.files]}, indent=2))
    if args.pr_body:
        Path(args.pr_body).write_text(pr_body(sub), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
