import os
import subprocess
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "handoff.sh"


class HandoffTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.env = dict(os.environ, HOME=tmp.name, GIT_CONFIG_NOSYSTEM="1",
                        GIT_ALLOW_PROTOCOL="file", GIT_CONFIG_GLOBAL=str(self.root / "gitconfig"),
                        PATH=tmp.name + os.pathsep + os.environ["PATH"])
        gh = self.root / "gh"
        gh.write_text('#!/bin/sh\ntouch "$HOME/gh-called"\nexit 1\n')
        gh.chmod(0o755)
        self.git(self.root, "config", "--global", "user.name", "Fixture")
        self.git(self.root, "config", "--global", "user.email", "fixture@example.com")
        src = self.root / "starter"
        src.mkdir()
        self.git(src, "init", "-q")
        for path in ("LICENSE", ".github/copilot-instructions.md", ".github/workflows/run-tests.yml",
                     ".github/bootstrap-issues/seed.md", ".github/workflows/bootstrap-issues.yml",
                     ".github/workflows/weekly-workshop-triage.lock.yml", ".github/CODEOWNERS"):
            (src / path).parent.mkdir(parents=True, exist_ok=True)
            (src / path).write_text(path)
        self.git(src, "add", ".")
        self.git(src, "commit", "-qm", "Fixture")
        self.git(src, "config", "--global", f"url.{src.as_uri()}.insteadOf",
                 "https://github.com/github-samples/tailspin-toys.git")

    def git(self, cwd, *args):
        return subprocess.check_output(["git", *args], cwd=cwd, env=self.env, text=True).strip()

    def handoff(self, name, *flags):
        return subprocess.run([SCRIPT, *flags, "demo", name, self.root], env=self.env,
                              capture_output=True, text=True)

    def test_both_forms_stage_only_a_local_main_commit(self):
        for name, flags in (("starter-one", []), ("starter-two", ["--dry-run"])):
            with self.subTest(name=name):
                run = self.handoff(name, *flags)
                self.assertEqual(run.returncode, 0, run.stderr)
                self.assertIn("Local only", run.stdout)
                self.assertFalse((self.root / "gh-called").exists())
                repo = self.root / name
                self.assertEqual(self.git(repo, "remote"), "")
                self.assertEqual(self.git(repo, "branch", "--show-current"), "main")
                self.assertEqual(self.git(repo, "rev-list", "--count", "HEAD"), "1")
                self.assertIn("github-samples/tailspin-toys@", self.git(repo, "log", "-1", "--format=%s"))
                self.assertEqual(set(self.git(repo, "ls-files").splitlines()),
                                 {"LICENSE", ".github/copilot-instructions.md", ".github/workflows/run-tests.yml"})

    def test_refuses_collisions_and_reserved_names(self):
        for name in ("starter", "skills-copy", "Demo_Name"):
            with self.subTest(name=name):
                self.assertNotEqual(self.handoff(name).returncode, 0)
        self.assertEqual(self.git(self.root / "starter", "log", "-1", "--format=%s"), "Fixture")
