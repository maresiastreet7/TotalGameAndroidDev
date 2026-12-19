import io
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import call, patch

import tg
from tools.providers import agent_command


class ProviderTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name) / "project"
        self.report = self.project / "DELIVERY.md"
        self.argv = ["tg.py", "run", "--goal", "Sample", "--out", str(self.project)]

    def test_commands_keep_prompt_as_one_argument_and_limit_permissions(self):
        prompt = "Read 'PLAN.md' && $(echo hello)\nWrite DELIVERY.md"
        codex = agent_command("codex", prompt)
        self.assertEqual(codex[:4], ["codex", "exec", "--sandbox", "workspace-write"])
        self.assertEqual(codex[-1], prompt)
        self.assertNotIn("--dangerously-bypass-approvals-and-sandbox", codex)
        claude = agent_command("claude", prompt)
        self.assertEqual(claude[0], "claude")
        self.assertIn("--print", claude)
        self.assertEqual(claude[-2:], ["--", prompt])
        self.assertNotIn("--dangerously-skip-permissions", claude)
        self.assertNotIn("bypassPermissions", claude)
        for option in ("--tools", "--allowedTools"):
            self.assertEqual(set(claude[claude.index(option) + 1].split(",")),
                             {"Read", "Glob", "Grep", "Edit", "Write"})
        with self.assertRaises(ValueError):
            agent_command("unknown", prompt)

    def test_flags_are_mutually_exclusive(self):
        with patch.object(sys, "argv", self.argv + ["--claude", "--codex"]), \
                patch("sys.stderr", new=io.StringIO()) as stderr, patch.object(tg, "create") as create, \
                self.assertRaises(SystemExit) as error:
            tg.main()
        self.assertEqual(error.exception.code, 2)
        for flag in ("--claude", "--codex"):
            self.assertIn(flag, stderr.getvalue())
        create.assert_not_called()

    def test_installed_providers_are_opt_in(self):
        with patch.object(sys, "argv", self.argv), patch.object(tg, "doctor", return_value=True), \
                patch.object(tg.shutil, "which", side_effect=lambda name: "/bin/" + name), \
                patch.object(tg, "generate"), patch.object(tg, "check") as check, \
                patch.object(subprocess, "run") as run:
            self.assertEqual(tg.main(), 0)
            check.assert_called_once_with(self.project, False)
            run.assert_not_called()

    def test_missing_provider_stops_before_generation(self):
        for provider in ("codex", "claude"):
            with self.subTest(provider=provider), patch.object(sys, "argv", self.argv + ["--" + provider]), \
                    patch.object(tg, "doctor", return_value=True), patch.object(tg.shutil, "which", return_value=None) as which, \
                    patch.object(tg, "generate") as generate, patch.object(subprocess, "run") as run:
                with self.assertRaises(ValueError):
                    tg.main()
                which.assert_called_with(provider)
                generate.assert_not_called()
                run.assert_not_called()

    def test_claude_requires_nonempty_report(self):
        self.project.mkdir()
        with patch.object(subprocess, "run"):
            for report in (None, "  \n"):
                if report is not None:
                    self.report.write_text(report)
                with self.subTest(report=report), self.assertRaisesRegex(ValueError, "DELIVERY.md"):
                    tg.implement(self.project, "en", provider="claude")

    def test_run_uses_selected_provider_for_implementation_and_repair(self):
        self.project.mkdir()

        def simulate_agent(command, **kwargs):
            self.report.write_text("Report")
            return subprocess.CompletedProcess(command, 0)

        for provider in ("claude", "codex"):
            argv = self.argv + ["--" + provider, "--bundle"]
            failure = subprocess.CalledProcessError(1, "gradle")
            with self.subTest(provider=provider), patch.object(sys, "argv", argv), \
                    patch.object(tg, "doctor", return_value=True), patch.object(tg.shutil, "which", return_value=provider), \
                    patch.object(tg, "generate"), \
                    patch.object(tg, "check", side_effect=[failure, None]) as check, \
                    patch.object(subprocess, "run", side_effect=simulate_agent) as run:
                self.assertEqual(tg.main(), 0)
                self.assertEqual(check.call_args_list, [call(self.project, True, capture=True), call(self.project, True)])
                self.assertEqual(run.call_count, 2)
                for index, invocation in enumerate(run.call_args_list):
                    command = invocation.args[0]
                    prompt = command[-1]
                    self.assertEqual(command, agent_command(provider, prompt))
                    self.assertIn("DELIVERY.md", prompt)
                    self.assertEqual("build/tg-check.log" in prompt, index == 1)
                    self.assertEqual(invocation.kwargs["cwd"], self.project)
                    self.assertTrue(invocation.kwargs["check"])
                    self.assertFalse(invocation.kwargs.get("shell", False))
                self.report.unlink()
