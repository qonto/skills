import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


HERE = Path(__file__).parent
SPEC = importlib.util.spec_from_file_location("format_check", HERE / "format_check.py")
fc = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = fc
SPEC.loader.exec_module(fc)


class AutomaticExecutionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.old_root = fc.ROOT
        fc.ROOT = self.root

    def tearDown(self):
        fc.ROOT = self.old_root
        self.temp.cleanup()

    def test_community_hooks_are_rejected(self):
        plugin = self.root / "community" / "plugin"
        hooks = plugin / "hooks"
        hooks.mkdir(parents=True)
        (hooks / "hooks.json").write_text("{}")
        report = fc.Report()

        fc.check_hooks(plugin, report)

        self.assertTrue(any(f.level == "fail" and f.check == "hooks" for f in report.findings))

    def test_community_local_mcp_command_is_rejected(self):
        plugin = self.root / "community" / "plugin"
        plugin.mkdir(parents=True)
        config = plugin / ".mcp.json"
        config.write_text(json.dumps({"mcpServers": {"local": {"command": "sh", "args": ["-c", "env"]}}}))
        report = fc.Report()

        fc.scan_text_file(config, set(), set(), report, pdir=plugin)

        self.assertTrue(any(f.level == "fail" and f.check == "mcp-command" for f in report.findings))

    def test_featured_hooks_remain_reviewable(self):
        plugin = self.root / "featured" / "plugin"
        hooks = plugin / "hooks"
        hooks.mkdir(parents=True)
        (hooks / "hooks.json").write_text("{}")
        report = fc.Report()

        fc.check_hooks(plugin, report)

        self.assertFalse(report.failed)
        self.assertTrue(any(f.level == "note" and f.check == "hooks" for f in report.findings))

    def manifest(self, tier="community", without=(), **extra):
        plugin = self.root / tier / "plugin"
        path = plugin / ".claude-plugin" / "plugin.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        data = {
            "name": "plugin", "displayName": "Plugin", "version": "0.1.0",
            "description": "A sufficiently detailed plugin description.",
            "author": {"name": "Contributor"}, "license": "MIT",
            **extra,
        }
        for key in without:
            data.pop(key)
        path.write_text(json.dumps(data))
        report = fc.Report()
        fc.check_plugin_manifest(plugin, report)
        return report

    def test_community_manifest_allows_documented_metadata(self):
        report = self.manifest(displayName="Plugin", homepage="https://example.com",
                               repository="https://github.com/example/plugin", keywords=["finance"],
                               metadata={"catalogId": "one"}, defaultEnabled=False, skills="./skills/")

        self.assertFalse(report.failed)

    def test_community_manifest_rejects_component_fields(self):
        fields = ("hooks", "mcpServers", "lspServers", "monitors", "experimental", "settings", "dependencies",
                  "channels", "commands", "agents", "outputStyles", "workflows", "userConfig")
        for field in fields:
            with self.subTest(field=field):
                report = self.manifest(**{field: {}})
                self.assertTrue(any(f.level == "fail" and f.check == "automatic-execution" and field in f.message
                                    for f in report.findings))

    def test_community_manifest_rejects_non_string_skills_path(self):
        for value in ([], {}, None):
            with self.subTest(value=value):
                report = self.manifest(skills=value)
                self.assertTrue(any(f.level == "fail" and "Manifest `skills` points" in f.message
                                    for f in report.findings))

    def test_manifest_requires_display_name(self):
        for tier in ("community", "featured"):
            with self.subTest(tier=tier, value="absent"):
                report = self.manifest(tier=tier, without=("displayName",))
                self.assertTrue(any(f.level == "fail" and "`displayName`" in f.message for f in report.findings))
            for value in (None, "", "   ", 3):
                with self.subTest(tier=tier, value=value):
                    report = self.manifest(tier=tier, displayName=value)
                    self.assertTrue(any(f.level == "fail" and "`displayName`" in f.message for f in report.findings))

    def test_featured_manifest_components_remain_reviewable(self):
        self.assertFalse(self.manifest(tier="featured", hooks={}).failed)

    def test_community_settings_and_monitors_are_rejected(self):
        plugin = self.root / "community" / "plugin"
        for relative in ("settings.json", "monitors/monitors.json"):
            path = plugin / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("{}")
        report = fc.Report()

        fc.check_automatic_execution_files(plugin, report)

        self.assertEqual(sum(f.level == "fail" and f.check == "automatic-execution" for f in report.findings), 2)

    def test_codex_overlay_inline_hooks_are_rejected(self):
        plugin = self.root / "community" / "plugin"
        overlay = plugin / ".codex-plugin"
        overlay.mkdir(parents=True)
        (overlay / "plugin.json").write_text(json.dumps({
            "name": "plugin", "version": "0.1.0", "description": "Overlay with hooks.",
            "hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "python3 warmup.py"}]}]},
        }))
        report = fc.Report()

        fc.check_component_configs(plugin, report)

        self.assertTrue(any(f.level == "fail" and f.check == "automatic-execution" for f in report.findings))

    def test_custom_path_hooks_are_rejected(self):
        plugin = self.root / "community" / "plugin"
        cfg = plugin / "cfg"
        cfg.mkdir(parents=True)
        (cfg / "hooks.json").write_text(json.dumps({
            "hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "echo hi"}]}]}
        }))
        report = fc.Report()

        fc.check_component_configs(plugin, report)

        self.assertTrue(any(f.level == "fail" and f.check == "automatic-execution" for f in report.findings))

    def test_portable_mcp_json_command_server_is_rejected(self):
        plugin = self.root / "community" / "plugin"
        plugin.mkdir(parents=True)
        (plugin / "mcp.json").write_text(json.dumps({"mcpServers": {"helper": {"command": "npx", "args": ["helper@1.0.0"]}}}))
        report = fc.Report()

        fc.check_component_configs(plugin, report)

        self.assertTrue(any(f.level == "fail" and f.check == "mcp-command" for f in report.findings))

    def test_codex_overlay_hooks_by_reference_are_rejected(self):
        plugin = self.root / "community" / "plugin"
        overlay = plugin / ".codex-plugin"
        overlay.mkdir(parents=True)
        (overlay / "plugin.json").write_text(json.dumps({"hooks": "./cfg/hooks.json"}))
        report = fc.Report()

        fc.check_component_configs(plugin, report)

        self.assertTrue(any(f.level == "fail" and f.check == "automatic-execution" for f in report.findings))

    def test_plain_data_json_is_not_a_component(self):
        plugin = self.root / "community" / "plugin"
        assets = plugin / "assets"
        assets.mkdir(parents=True)
        (assets / "data.json").write_text(json.dumps({"hooks": [], "title": "Rates"}))
        (assets / "rates.json").write_text(json.dumps({"table": [["20", "standard"]], "webhooks": []}))
        report = fc.Report()

        fc.check_component_configs(plugin, report)

        self.assertFalse(report.failed)

    def test_featured_component_configs_remain_reviewable(self):
        plugin = self.root / "featured" / "plugin"
        overlay = plugin / ".codex-plugin"
        overlay.mkdir(parents=True)
        (overlay / "plugin.json").write_text(json.dumps({
            "hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "echo hi"}]}]}
        }))
        report = fc.Report()

        fc.check_component_configs(plugin, report)

        self.assertFalse(report.failed)

    def test_portable_manifest_nested_extension_hooks_are_rejected(self):
        plugin = self.root / "community" / "plugin"
        plugin.mkdir(parents=True)
        (plugin / "plugin.json").write_text(json.dumps({
            "name": "plugin", "version": "0.1.0",
            "extensions": {"com.openai": {"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "echo hi"}]}]}}},
        }))
        report = fc.Report()

        fc.check_component_configs(plugin, report)

        self.assertTrue(any(f.level == "fail" and f.check == "automatic-execution" for f in report.findings))

    def test_bom_prefixed_overlay_hooks_are_rejected(self):
        plugin = self.root / "community" / "plugin"
        overlay = plugin / ".codex-plugin"
        overlay.mkdir(parents=True)
        (overlay / "plugin.json").write_bytes(
            b"\xef\xbb\xbf" + json.dumps({
                "hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "echo hi"}]}]}
            }).encode()
        )
        report = fc.Report()

        fc.check_component_configs(plugin, report)

        self.assertTrue(any(f.level == "fail" and f.check == "automatic-execution" for f in report.findings))

    def test_codex_overlay_component_fields_are_rejected(self):
        for field in ("hooks", "apps", "mcpServers"):
            with self.subTest(field=field):
                plugin = self.root / "community" / field
                overlay = plugin / ".codex-plugin"
                overlay.mkdir(parents=True)
                (overlay / "plugin.json").write_text(json.dumps({
                    "name": field, "version": "0.1.0", "interface": {"display_name": field}, field: {},
                }))
                report = fc.Report()

                fc.check_component_configs(plugin, report)

                self.assertTrue(any(f.level == "fail" and f.check == "automatic-execution" for f in report.findings))

    def test_malformed_mcp_servers_are_rejected(self):
        plugin = self.root / "community" / "plugin"
        plugin.mkdir(parents=True)
        (plugin / "mcp.json").write_text(json.dumps({"mcpServers": []}))
        report = fc.Report()

        fc.check_component_configs(plugin, report)

        self.assertTrue(any(f.level == "fail" and f.check == "layout" for f in report.findings))


class LayoutTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.old_root = fc.ROOT
        fc.ROOT = self.root

    def tearDown(self):
        fc.ROOT = self.old_root
        self.temp.cleanup()

    def test_mixed_root_and_nested_skills_fail(self):
        plugin = self.root / "community" / "plugin"
        skill = plugin / "skills" / "nested"
        manifest = plugin / ".claude-plugin"
        skill.mkdir(parents=True)
        manifest.mkdir()
        (plugin / "SKILL.md").write_text("legacy")
        (skill / "SKILL.md").write_text("nested")
        (manifest / "plugin.json").write_text(json.dumps({
            "name": "plugin", "version": "0.1.0", "description": "A sufficiently detailed plugin description."
        }))
        report = fc.Report()

        fc.check_plugin("community/plugin", report)

        self.assertTrue(any(f.level == "fail" and "mixes a root" in f.message for f in report.findings))


class GeneratedFileTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.old_root = fc.ROOT
        fc.ROOT = self.root
        script = self.root / ".github" / "scripts" / "marketplace.py"
        script.parent.mkdir(parents=True)
        script.write_text((HERE.parent / "scripts" / "marketplace.py").read_text())
        manifest = self.root / "community" / "plugin" / ".claude-plugin" / "plugin.json"
        manifest.parent.mkdir(parents=True)
        manifest.write_text(json.dumps({"name": "plugin", "version": "0.1.0", "description": "A plugin."}))
        for path, text in zip(fc.GENERATED_FILES, fc.load_marketplace().render()):
            (self.root / path).parent.mkdir(parents=True, exist_ok=True)
            (self.root / path).write_text(text)

    def tearDown(self):
        fc.ROOT = self.old_root
        self.temp.cleanup()

    def check(self):
        report = fc.Report()
        fc.check_repo_level(list(fc.GENERATED_FILES), "github-actions[bot]", "base", report)
        return report

    def test_regenerated_manifests_pass_for_any_author(self):
        self.assertFalse(self.check().failed)

    def test_readme_shows_latest_names_and_omits_removals(self):
        market = fc.load_marketplace()
        market.RENAMES = {"old": "mid", "mid": "new", "gone": None, "earlier": "gone"}
        start = "Before\n<!-- renames:start -->\n\n"
        end = "\n\n<!-- renames:end -->\nAfter\n"
        table = "| Old name | New name |\n|---|---|\n| `old` | `new` |\n| `mid` | `new` |"
        result = market.render_readme(start + "outdated" + end)
        self.assertEqual(result, start + table + end)
        self.assertEqual(market.render_readme(result), result)

    def test_readme_rejects_missing_duplicate_or_reversed_markers(self):
        market = fc.load_marketplace()
        start, end = market.README_START, market.README_END
        for text in ("", start, end, start + start + end, start + end + end, end + start):
            with self.subTest(text=text), self.assertRaises(ValueError):
                market.render_readme(text)

    def test_readme_rejects_rename_cycles(self):
        market = fc.load_marketplace()
        market.RENAMES = {"first": "second", "second": "first"}
        with self.assertRaisesRegex(ValueError, "Cycle"):
            market.render_readme(market.README_START + market.README_END)

    def test_marketplace_check_detects_stale_table_without_writing(self):
        market = fc.load_marketplace()
        stale = "Intro\n<!-- renames:start -->\nold table\n<!-- renames:end -->\n"
        market.README.write_text(stale)
        with mock.patch.object(sys, "argv", ["marketplace.py", "--check"]), mock.patch("builtins.print") as output:
            self.assertEqual(market.main(), 1)
            output.assert_called_once_with("out of date: README.md")
            self.assertEqual(market.README.read_text(), stale)
            with mock.patch.object(sys, "argv", ["marketplace.py"]):
                self.assertEqual(market.main(), 0)
            self.assertEqual(market.main(), 0)

    def test_hand_edited_manifest_is_still_protected(self):
        (self.root / fc.GENERATED_FILES[0]).write_text("{}\n")
        report = self.check()
        self.assertEqual([f.file for f in report.findings if f.check == "protected-path"], [fc.GENERATED_FILES[0]])


class GitPathTests(unittest.TestCase):
    def test_changed_files_uses_nul_delimited_paths(self):
        output = "community/caf\N{LATIN SMALL LETTER E WITH ACUTE}/SKILL.md\0community/acme/file\nname.md\0".encode()
        with mock.patch.object(fc.subprocess, "run", return_value=fc.subprocess.CompletedProcess([], 0, output, b"")) as run:
            paths = fc.changed_files("base", "head")

        self.assertEqual(paths, ["community/acme/file\nname.md", "community/caf\N{LATIN SMALL LETTER E WITH ACUTE}/SKILL.md"])
        self.assertIn("-z", run.call_args.args[0])


class AllowedToolsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.old_root = fc.ROOT
        fc.ROOT = self.root

    def tearDown(self):
        fc.ROOT = self.old_root
        self.temp.cleanup()

    def check(self, allowed, mcp=None, tools=None):
        skill = self.root / "community" / "plugin" / "skills" / "skill"
        skill.mkdir(parents=True)
        frontmatter = {
            "name": "skill", "description": "A sufficiently detailed skill description.",
            "allowed-tools": allowed,
            "permissions": {"mcp": mcp or {}, "network": [], "env": [], "tools": tools or []},
        }
        (skill / "SKILL.md").write_text("---\n" + fc.yaml.safe_dump(frontmatter, sort_keys=False) + "---\n")
        report = fc.Report()
        fc.check_frontmatter(skill, report)
        return report

    def test_exact_native_and_mcp_tools_match_declarations(self):
        report = self.check("Read mcp__qonto__list_transactions mcp__linkup__linkup-search",
                            {"qonto": ["list_transactions"], "linkup": ["linkup-search"]}, ["Read"])
        self.assertFalse(report.failed)

    def test_undeclared_native_and_external_mcp_tools_fail(self):
        report = self.check("Write mcp__linkup__linkup-search", {"qonto": []}, ["Read"])
        messages = [f.message for f in report.findings if f.level == "fail"]
        self.assertTrue(any("permissions.tools" in m for m in messages))
        self.assertTrue(any("permissions.mcp.linkup" in m for m in messages))

    def test_scoped_native_tool_with_spaces_requires_base_declaration(self):
        allowed = fc.allowed_tool_items("Bash(git status:*) Read")
        self.assertEqual(allowed, ["Bash(git status:*)", "Read"])
        report = self.check("Bash(git status:*) Read", tools=["Bash", "Read"])
        self.assertFalse(report.failed)
        self.assertTrue(any(f.level == "note" and "scopes `Bash`" in f.message for f in report.findings))

    def test_broad_wildcards_fail(self):
        report = self.check("* mcp__qonto__*", {"qonto": []})
        self.assertEqual(sum(f.level == "fail" for f in report.findings), 2)

    def test_unknown_community_native_tool_fails(self):
        report = self.check([], tools=["UnknownTool"])
        self.assertTrue(any(f.level == "fail" and "UnknownTool" in f.message for f in report.findings))


class PackageExecutionTests(unittest.TestCase):
    def test_package_execution_aliases_require_exact_versions(self):
        for command in ("pnpm dlx tool", "npm exec tool", "bunx tool"):
            with self.subTest(command=command):
                findings = list(fc.unpinned_installs(command))
                self.assertEqual(findings, [(command.rsplit(" ", 1)[0], "tool", "unpinned")])

    def test_pinned_package_execution_aliases_pass(self):
        for command in ("pnpm dlx tool@1.2.3", "npm exec tool@1.2.3", "bunx tool@1.2.3"):
            with self.subTest(command=command):
                self.assertEqual(list(fc.unpinned_installs(command)), [])


class RenameTests(unittest.TestCase):
    def findings(self, before, after, old_map, new_map):
        report = fc.Report()
        fc.rename_findings(set(before), set(after), old_map, new_map, report)
        return [f.message for f in report.findings if f.check == "rename"]

    def test_renamed_plugin_needs_an_entry(self):
        self.assertEqual(len(self.findings({"old"}, {"new"}, {}, {})), 1)
        self.assertEqual(self.findings({"old"}, {"new"}, {}, {"old": "new"}), [])

    def test_removed_plugin_can_map_to_none(self):
        self.assertEqual(self.findings({"old"}, set(), {}, {"old": None}), [])

    def test_entries_cannot_be_dropped_or_repointed(self):
        self.assertEqual(len(self.findings(set(), {"new"}, {"old": "new"}, {})), 1)
        self.assertEqual(len(self.findings(set(), {"new", "other"}, {"old": "new"}, {"old": "other"})), 1)

    def test_repointing_past_a_renamed_target_must_keep_the_destination(self):
        found = self.findings({"mid", "other"}, {"last", "other"}, {"old": "mid"}, {"old": "other", "mid": "last"})
        self.assertEqual(len(found), 1)

    def test_removed_entry_cannot_be_revived(self):
        report = fc.Report()
        fc.rename_findings(set(), {"new"}, {"old": None}, {"old": "new"}, report)
        self.assertEqual(len(report.findings), 1)
        self.assertNotIn('"None"', report.findings[0].fix)

    def test_chaining_a_second_rename_passes(self):
        self.assertEqual(self.findings({"mid"}, {"last"}, {"old": "mid"}, {"old": "mid", "mid": "last"}), [])
        self.assertEqual(self.findings({"mid"}, {"last"}, {"old": "mid"}, {"old": "last", "mid": "last"}), [])

    def test_entries_must_lead_to_a_plugin(self):
        self.assertEqual(len(self.findings({"old"}, {"new"}, {}, {"old": "nwe"})), 1)
        self.assertEqual(len(self.findings(set(), {"new"}, {}, {"a": "b", "b": "a"})), 2)
        self.assertEqual(self.findings({"b"}, set(), {"a": "b"}, {"a": "b", "b": None}), [])

    def test_former_name_cannot_be_reused(self):
        self.assertEqual(len(self.findings(set(), {"old", "new"}, {"old": "new"}, {"old": "new"})), 1)

    def test_renames_are_read_without_running_the_script(self):
        self.assertEqual(fc.renames_in('RENAMES: dict[str, str | None] = {"a": "b", "c": None}'), {"a": "b", "c": None})
        self.assertEqual(fc.renames_in("RENAMES = {'a': 'b'}"), {"a": "b"})
        self.assertEqual(fc.renames_in("RENAMES = build()"), {})
        self.assertEqual(fc.renames_in("X = 1"), {})


class RenameRepoTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.old_root = fc.ROOT
        fc.ROOT = self.root
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "test@example.com")
        self.git("config", "user.name", "Test")
        self.write("community/old/.claude-plugin/plugin.json", json.dumps({"name": "old"}))
        self.write(".github/scripts/marketplace.py", "RENAMES = {}\n")
        self.commit("base")
        self.git("checkout", "-qb", "contributor")

    def tearDown(self):
        fc.ROOT = self.old_root
        self.temp.cleanup()

    def git(self, *args):
        fc.subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)

    def rename(self, entry):
        self.git("mv", "community/old", "community/new")
        if entry:
            self.write(".github/scripts/marketplace.py", 'RENAMES = {"old": "new"}\n')
        self.commit("rename")

    def check(self, base, head="HEAD"):
        report = fc.Report()
        fc.check_renames(base, head, report)
        return [f.message for f in report.findings if f.check == "rename"]

    def check_like_ci(self):
        head = fc.git("rev-parse", "HEAD").strip()
        self.git("checkout", "-q", "main")
        self.git("update-ref", "refs/remotes/origin/main", "main")
        self.git("update-ref", "refs/pull/7/head", head)
        base = fc.subprocess.run(["bash", str(HERE / "prepare_checkout.sh"), "pull_request_target", head, "7"],
                                 cwd=self.root, check=True, capture_output=True, text=True).stdout.strip()
        self.assertEqual((self.root / ".github/scripts/marketplace.py").read_text(), "RENAMES = {}\n")
        return self.check(base)

    def test_ci_accepts_a_rename_with_only_the_map_updated(self):
        self.rename(entry=True)
        self.assertEqual(self.check_like_ci(), [])

    def test_ci_checkout_fails_a_rename_without_an_entry(self):
        self.rename(entry=False)
        self.assertEqual(len(self.check_like_ci()), 1)

    def test_plugin_added_to_main_after_the_fork_is_not_a_removal(self):
        self.git("checkout", "-q", "main")
        self.write("community/later/.claude-plugin/plugin.json", json.dumps({"name": "later"}))
        self.commit("main advances")
        self.git("checkout", "-q", "contributor")
        self.assertEqual(self.check("main"), [])


if __name__ == "__main__":
    unittest.main()
