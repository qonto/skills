import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

import yaml


HERE = Path(__file__).parent
SPEC = importlib.util.spec_from_file_location("skill_from_issue", HERE / "skill_from_issue.py")
sfi = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = sfi
SPEC.loader.exec_module(sfi)

EXAMPLE = HERE.parents[1] / "community" / "qonto-accountant-requests"
TEMPLATE = yaml.safe_load((HERE.parent / "ISSUE_TEMPLATE" / "submit-skill.yml").read_text())
OPTIONS = next(field for field in TEMPLATE["body"] if field.get("id") == "confirmations")["attributes"]["options"]
TICKED = "\n".join(f"- [X] {option['label']}" for option in OPTIONS)
AUTHOR = {"login": "ada-l", "id": 4242}


def form(plugin="chase-invoices", files="", boxes=TICKED, fence=True):
    value = f"```text\n{files}\n```" if fence else files
    return f"### Plugin name\n\n{plugin}\n\n### Skill files\n\n{value}\n\n### Before publishing\n\n{boxes}\n"


def event(body, comment=None, user=AUTHOR):
    e = {"issue": {"number": 7, "body": body, "user": dict(user)}}
    if comment is not None:
        e["comment"] = comment
    return e


BLOCK = "=== .claude-plugin/plugin.json\n{\"name\": \"chase-invoices\"}\n=== skills/chase-invoices/SKILL.md\n---\nname: chase-invoices\n---\n\n# Chase\n"


class FormTests(unittest.TestCase):
    def test_form_issue_becomes_files(self):
        sub = sfi.submission(event(form(files=BLOCK)))
        self.assertEqual(sub.plugin, "chase-invoices")
        self.assertEqual([p for p, _ in sub.files], [".claude-plugin/plugin.json", "skills/chase-invoices/SKILL.md"])
        self.assertEqual(sub.files[1][1], "---\nname: chase-invoices\n---\n\n# Chase\n")
        self.assertEqual((sub.issue, sub.login, sub.user_id), (7, "ada-l", 4242))

    def test_windows_line_endings_are_normalised(self):
        sub = sfi.submission(event(form(files=BLOCK).replace("\n", "\r\n")))
        self.assertNotIn("\r", sub.files[1][1])

    def test_unfenced_block_is_read_as_is(self):
        sub = sfi.submission(event(form(files=BLOCK, fence=False)))
        self.assertEqual(len(sub.files), 2)

    def test_headings_inside_a_skill_do_not_end_the_block(self):
        files = BLOCK + "\n### Before publishing\n\nThe skill's own section.\n### Plugin name\n"
        sub = sfi.submission(event(form(files=files)))
        self.assertIn("The skill's own section.", sub.files[1][1])

    def test_full_paths_lose_the_plugin_prefix(self):
        sub = sfi.submission(event(form(files=BLOCK.replace("=== ", "=== community/chase-invoices/"))))
        self.assertEqual(sub.files[0][0], ".claude-plugin/plugin.json")

    def test_unticked_box_is_refused(self):
        boxes = TICKED.replace("- [X]", "- [ ]", 1)
        with self.assertRaises(sfi.Problem):
            sfi.submission(event(form(files=BLOCK, boxes=boxes)))

    def test_changed_confirmation_is_refused(self):
        for boxes in (TICKED.replace(OPTIONS[-1]["label"], "I read this"), TICKED + "\n" + TICKED):
            with self.subTest(boxes=boxes), self.assertRaises(sfi.Problem):
                sfi.submission(event(form(files=BLOCK, boxes=boxes)))

    def test_missing_section_is_refused(self):
        with self.assertRaises(sfi.Problem):
            sfi.submission(event("### Plugin name\n\nchase-invoices\n"))

    def test_bad_plugin_names_are_refused(self):
        for name in ("Chase", "chase_invoices", "-chase", "chase--x", "a" * 65, "", "../x"):
            with self.subTest(name=name), self.assertRaises(sfi.Problem):
                sfi.submission(event(form(plugin=name, files=BLOCK)))

    def test_block_without_files_is_refused(self):
        with self.assertRaises(sfi.Problem):
            sfi.submission(event(form(files="just some text")))


class PathTests(unittest.TestCase):
    def test_paths_that_could_escape_the_plugin_are_refused(self):
        for path in ("../x", "a/../../x", "/etc/passwd", "a//b", "./a", "a/./b", "a\\b", "a b", "", "~/x",
                     "skills/$(id)", "x" * 201, "/".join("d" * 9)):
            with self.subTest(path=path), self.assertRaises(sfi.Problem):
                sfi.files_from_block(f"=== {path}\ncontent\n", "chase-invoices")

    def test_dotfiles_inside_the_plugin_are_allowed(self):
        files = sfi.files_from_block("=== .mcp.json\n{}\n=== .claude-plugin/plugin.json\n{}\n", "p")
        self.assertEqual([p for p, _ in files], [".mcp.json", ".claude-plugin/plugin.json"])

    def test_duplicate_paths_are_refused(self):
        with self.assertRaises(sfi.Problem):
            sfi.files_from_block("=== a.md\none\n=== a.md\ntwo\n", "p")

    def test_file_cannot_also_be_a_directory(self):
        for paths in (["docs", "docs/sub/page.md"], ["docs/sub/page.md", "docs"]):
            block = "\n".join(f"=== {path}\ncontent" for path in paths)
            with self.subTest(paths=paths), self.assertRaisesRegex(sfi.Problem, "a file and also a folder"):
                sfi.files_from_block(block, "p")

    def test_too_many_files_are_refused(self):
        block = "".join(f"=== f{i}.md\nx\n" for i in range(sfi.MAX_FILES + 1))
        with self.assertRaises(sfi.Problem):
            sfi.files_from_block(block, "p")

    def test_each_file_ends_with_one_newline(self):
        files = sfi.files_from_block("=== a.md\n\nline\n\n\n=== b.md\nx", "p")
        self.assertEqual(files, [("a.md", "line\n"), ("b.md", "x\n")])


class CommentTests(unittest.TestCase):
    def test_author_comment_replaces_the_files(self):
        comment = {"body": "Here it is:\n```\n=== fixed.md\nfixed\n```\n", "user": dict(AUTHOR)}
        sub = sfi.submission(event(form(files=BLOCK), comment=comment))
        self.assertEqual(sub.files, [("fixed.md", "fixed\n")])
        self.assertEqual(sub.plugin, "chase-invoices")

    def test_someone_else_cannot_send_files(self):
        comment = {"body": "=== evil.md\nx\n", "user": {"login": "mallory", "id": 1}}
        with self.assertRaises(sfi.Problem):
            sfi.submission(event(form(files=BLOCK), comment=comment))


class WriteTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_files_land_in_the_plugin_folder(self):
        sub = sfi.submission(event(form(files=BLOCK)))
        sfi.write(sub, self.root)
        skill = self.root / "community" / "chase-invoices" / "skills" / "chase-invoices" / "SKILL.md"
        self.assertEqual(skill.read_text(), sub.files[1][1])

    def test_existing_plugin_names_are_refused(self):
        for tier in ("community", "featured"):
            with self.subTest(tier=tier):
                (self.root / tier / "chase-invoices").mkdir(parents=True)
                with self.assertRaises(sfi.Problem):
                    sfi.write(sfi.submission(event(form(files=BLOCK))), self.root)
                (self.root / tier / "chase-invoices").rmdir()

    def test_the_example_plugin_survives_the_round_trip(self):
        texts = {p.relative_to(EXAMPLE).as_posix(): p.read_text() for p in sorted(EXAMPLE.rglob("*"))
                 if p.is_file() and p.suffix in {".md", ".json"}}
        self.assertTrue(texts)
        block = "".join(f"=== {path}\n{text}" for path, text in texts.items())
        sub = sfi.submission(event(form(plugin="accountant-copy", files=block)))
        sfi.write(sub, self.root)
        for path, text in texts.items():
            with self.subTest(path=path):
                written = (self.root / "community" / "accountant-copy" / path).read_text()
                self.assertEqual(written, text.strip("\n") + "\n")


class MessageTests(unittest.TestCase):
    def test_invalid_path_is_identified_without_echoing_it(self):
        with self.assertRaises(sfi.Problem) as refused:
            sfi.files_from_block("=== fine.md\nOK\n=== [example](https://example.com)/@someone\ncontent\n", "p")
        comment = sfi.fix_comment(str(refused.exception))
        self.assertTrue(comment.startswith(sfi.MARK))
        self.assertIn("File 2", comment)
        self.assertNotIn("example.com", comment)
        self.assertNotIn("@someone", comment)

    def test_format_check_report_asks_for_a_block_not_a_push(self):
        report = {"findings": [{"level": "fail", "file": "notes.md", "message": "[link](https://example.com)",
                                "fix": "Use a title"}]}
        comment = sfi.report_comment(report)
        self.assertIn("\n    notes.md\n    [link](https://example.com)\n    Use a title", comment)
        self.assertIn("new comment on this issue", comment)
        self.assertNotIn("push", comment)

    def test_pr_body_credits_the_author_and_links_the_issue(self):
        body = sfi.pr_body(sfi.submission(event(form(files=BLOCK))))
        self.assertIn("@ada-l", body)
        self.assertIn("#7", body)

    def test_cli_writes_problems_and_fails_on_a_bad_issue(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            (tmp / "event.json").write_text(json.dumps(event(form(plugin="Bad Name", files=BLOCK))))
            code = sfi.main(["build", "--event", str(tmp / "event.json"), "--root", str(tmp),
                             "--meta", str(tmp / "meta.json"), "--problems", str(tmp / "problems.md")])
            self.assertEqual(code, 1)
            self.assertIn("Plugin name", (tmp / "problems.md").read_text())
            self.assertFalse((tmp / "meta.json").exists())

    def test_cli_writes_meta_for_a_good_issue(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            (tmp / "event.json").write_text(json.dumps(event(form(files=BLOCK))))
            code = sfi.main(["build", "--event", str(tmp / "event.json"), "--root", str(tmp),
                             "--meta", str(tmp / "meta.json"), "--problems", str(tmp / "problems.md"),
                             "--pr-body", str(tmp / "body.md")])
            self.assertEqual(code, 0)
            meta = json.loads((tmp / "meta.json").read_text())
            self.assertEqual((meta["plugin"], meta["login"], meta["id"], meta["issue"]), ("chase-invoices", "ada-l", 4242, 7))
            self.assertTrue((tmp / "body.md").read_text())


if __name__ == "__main__":
    unittest.main()
