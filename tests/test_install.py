import contextlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import install


class InstallerTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="skill installer ")
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.checkout = self.base / "checkout có dấu"
        self.checkout.mkdir()
        for name in ("install.py", "install.sh"):
            shutil.copy2(Path(install.__file__).with_name(name), self.checkout / name)
        self.catalog = self.checkout / "skills"
        self.alpha = self.skill("Writing", "alpha", "# Existing text\n", '>\n  An example\n  description.')
        self.beta = self.skill("Writing", "beta", "---\nname: beta\ndescription: Beta.\n---\n# Beta\n")
        self.project = self.base / "test project"
        self.root = self.project / ".agents" / "skills"
        self.home = self.base / "test home"
        self.env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home),
                        PYTHONIOENCODING="utf-8")
        self.env.pop("CODEX_HOME", None)

    def skill(self, category, name, text, desc='"Example skill."'):
        folder = self.catalog / category / name
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_bytes(text.encode("utf-8"))
        (folder / "skill.yaml").write_bytes(f"description: {desc}\n".encode())
        return folder

    def run_cli(self, *args, expected=0, bash=False):
        interpreter = ["bash", "install.sh"] if bash else [sys.executable, "install.py"]
        command = [interpreter[0], str(self.checkout / interpreter[1]), *map(str, args)]
        return self.run_command(command, cwd=self.base, env=self.env, expected=expected)

    def run_command(self, command, *, cwd, env, expected=0):
        result = subprocess.run(command, cwd=cwd, env=env, capture_output=True,
                                encoding="utf-8", timeout=60, check=False)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, expected, output)
        return output

    def codex(self, *args, **kwargs):
        return self.run_cli("codex", "--project", self.project, *args, **kwargs)

    def old_installation(self):
        path = self.root / "q-toolkit-alpha"
        path.mkdir(parents=True)
        (path / "SKILL.md").write_bytes(b"old custom text")
        (path / "local.txt").write_bytes(b"local file")
        return path

    @staticmethod
    def receipt(output):
        return Path(next(line.split(": ", 1)[1] for line in output.splitlines()
                         if line.startswith("Rollback receipt: ")))

    def test_filters_and_catalog_alias(self):
        self.skill("Marketing", "go-to-market", "# Workflow\n")
        listing = self.run_cli("--list", "--category", "Marketing", "--skill", "go_to_market")
        self.assertEqual(listing.strip(), "[Marketing] go-to-market -> q-toolkit-go-to-market")
        self.assertFalse(self.home.exists())
        self.run_cli("--list", "--category", "Writing", "--skill", "go_to_market", expected=1)

    def test_dry_run_leaves_no_destination(self):
        out = self.codex("--dry-run")
        self.assertIn("NEW=2", out)
        self.assertIn("ADD 'SKILL.md'", out)
        self.assertFalse(self.project.exists())

    def test_diff_blocks_conflict_across_request(self):
        path = self.old_installation()
        (self.alpha / "blob.bin").write_bytes(b"\x00\x01")
        before = install.inventory(self.project)
        out = self.codex("--diff", expected=2)
        self.assertIn("-old custom text", out)
        self.assertIn("DELETE 'local.txt'", out)
        self.assertIn("binary", out)
        self.assertEqual(install.inventory(self.project), before)
        self.codex(expected=2)
        self.assertFalse((self.root / "q-toolkit-beta").exists())
        self.assertTrue((path / "local.txt").is_file())

    def test_force_preview_is_read_only(self):
        self.old_installation()
        state = install.inventory(self.project)
        self.codex("--force", "--diff")
        self.assertEqual(install.inventory(self.project), state)

    def test_install_metadata_and_repeat(self):
        original = (self.alpha / "SKILL.md").read_bytes()
        receipt = self.receipt(self.codex())
        self.assertTrue(receipt.is_file())
        target = self.root / "q-toolkit-alpha" / "SKILL.md"
        self.assertIn(b'name: "q-toolkit-alpha"', target.read_bytes())
        self.assertIn(b'description: "An example description."', target.read_bytes())
        self.assertTrue(target.read_bytes().endswith(original))
        self.assertEqual((self.alpha / "SKILL.md").read_bytes(), original)
        self.assertIn("SAME=2", self.codex())

    def test_quoted_description_limit_and_literal_scalar(self):
        text = '---\nname: long\ndescription: "' + ("words " * 300) + '"\n---\n# Long\n'
        long = self.skill("Writing", "long", text)
        literal = self.skill("Writing", "literal", "# Literal\n", '|-\n  First\n  Second')
        self.codex()
        out = (self.root / "q-toolkit-long" / "SKILL.md").read_text(encoding="utf-8")
        field = next(line for line in out.splitlines() if line.startswith("description: "))
        self.assertLessEqual(len(json.loads(field.split(": ", 1)[1])), 1024)
        self.assertTrue((long / "SKILL.md").read_text(encoding="utf-8").endswith("# Long\n"))
        self.assertIn(b'First\\nSecond', install.render_doc(literal, "q-toolkit-literal"))

    def test_backup_rollback_and_read_only_preview(self):
        path = self.old_installation()
        prior = install.inventory(path)
        receipt = self.receipt(self.codex("--force"))
        self.assertEqual(install.inventory(receipt.parent / "old" / path.name), prior)
        self.assertFalse((path / "local.txt").exists())
        after = install.inventory(self.project)
        self.run_cli("--rollback", receipt, "--dry-run")
        self.assertEqual(install.inventory(self.project), after)
        self.run_cli("--rollback", receipt)
        self.assertEqual(install.inventory(path), prior)
        self.assertFalse((self.root / "q-toolkit-beta").exists())
        self.assertIn("No changes", self.run_cli("--rollback", receipt))

    def test_rollback_refuses_local_edits_before_restoring_anything(self):
        path = self.old_installation()
        receipt = self.receipt(self.codex("--force"))
        (path / "note.txt").write_bytes(b"local edit")
        previous = install.inventory(self.project)
        self.run_cli("--rollback", receipt, expected=1)
        self.assertEqual(install.inventory(self.project), previous)

    def test_rollback_refuses_a_changed_backup_before_restoring_anything(self):
        path = self.old_installation()
        receipt = self.receipt(self.codex("--force"))
        (receipt.parent / "old" / path.name / "local.txt").write_bytes(b"changed backup")
        before = install.inventory(self.project)
        out = self.run_cli("--rollback", receipt, expected=1)
        self.assertIn("Installed files or backup changed", out)
        self.assertEqual(install.inventory(self.project), before)

    def test_rollback_restores_all_destinations_and_can_be_repeated(self):
        original = self.old_installation()
        before = install.inventory(original)
        second = self.project / "second destination" / "q-toolkit-alpha"
        receipt = self.receipt(self.codex("--skill", "alpha", "--force",
                                         "--dest", "codex=.agents/skills",
                                         "--dest", "codex=second destination"))
        self.assertFalse((original / "local.txt").exists())
        self.assertTrue((second / "SKILL.md").is_file())
        self.run_cli("--rollback", receipt)
        self.assertEqual(install.inventory(original), before)
        self.assertFalse(second.exists())
        self.assertIn("No changes to restore", self.run_cli("--rollback", receipt))

    def test_interrupted_install_is_restored(self):
        path = self.old_installation()
        prior = install.inventory(path)
        alpha = install.Skill(self.alpha, "q-toolkit-alpha", install.render_doc(self.alpha, "q-toolkit-alpha"))
        beta = install.Skill(self.beta, "q-toolkit-beta", install.render_doc(self.beta, "q-toolkit-beta"))
        changes, _ = install.plan([self.root], [alpha, beta])
        real_rename = Path.rename

        def fail_after_first(path, target):
            if path.parent.name == "new" and path.name == "q-toolkit-beta":
                raise OSError("simulated rename error")
            return real_rename(path, target)

        with install.lock_roots([self.root]), contextlib.redirect_stdout(io.StringIO()):
            with patch.object(Path, "rename", fail_after_first):
                with self.assertRaisesRegex(OSError, "simulated rename error"):
                    install.install(changes)
        self.assertEqual(install.inventory(path), prior)
        self.assertFalse((self.root / "q-toolkit-beta").exists())

    def test_per_agent_destination_and_relative_checkout(self):
        external = self.base / "separate Claude folder"
        out = self.run_cli("all", "--project", self.project, "--skill", "beta",
                           "--dest", "codex=custom dir", "--dest", f"claude={external}")
        self.assertTrue((external / "q-toolkit-beta").is_dir())
        self.assertTrue((self.project / "custom dir" / "q-toolkit-beta").is_dir())
        self.assertTrue((self.root / "q-toolkit-beta").is_dir())
        self.assertFalse((self.project / ".claude").exists())
        self.run_cli("--rollback", self.receipt(out))
        self.assertFalse((external / "q-toolkit-beta").exists())

    def test_prefix_and_legacy_codex_path(self):
        self.codex("--legacy-codex-path", "--prefix", "demo-", "--skill", "beta")
        self.assertTrue((self.project / ".codex/skills/demo-beta").is_dir())
        self.codex("--no-prefix", "--skill", "beta")
        self.assertTrue((self.root / "beta").is_dir())

    def test_codex_user_paths_and_skill_frontmatter(self):
        custom_codex_home = self.base / "custom Codex home"
        self.env["CODEX_HOME"] = str(custom_codex_home)
        self.run_cli("codex", "--skill", "beta")
        current = self.home / ".agents" / "skills" / "q-toolkit-beta" / "SKILL.md"
        self.assertTrue(current.is_file())
        self.assertFalse(custom_codex_home.exists())
        self.assertFalse((self.home / ".codex").exists())

        self.run_cli("codex", "--legacy-codex-path", "--no-prefix", "--skill", "beta")
        custom = custom_codex_home / "skills" / "beta" / "SKILL.md"
        del self.env["CODEX_HOME"]
        self.run_cli("codex", "--legacy-codex-path", "--skill", "beta")
        fallback = self.home / ".codex" / "skills" / "q-toolkit-beta" / "SKILL.md"

        for document in (current, custom, fallback):
            with self.subTest(path=document):
                start, name, description, end, body = document.read_text(encoding="utf-8").splitlines()
                self.assertEqual((start, end, body), ("---", "---", "# Beta"))
                self.assertEqual(name, f'name: "{document.parent.name}"')
                self.assertEqual(description, 'description: "Beta."')

    def test_unicode_paths_and_contents_survive_install_and_rollback(self):
        project = self.base / "Dự án tiếng Việt"
        description = "Mô tả tiếng Việt: luyện từ vựng."
        source = self.skill("Writing", "unicode", "# Từ vựng\r\n", json.dumps(description))
        resource = "Bài tập tiếng Việt.txt"
        contents = "Đọc và luyện tập.\r\n".encode("utf-8")
        (source / resource).write_bytes(contents)
        before = install.inventory(source)

        out = self.run_cli("codex", "--project", project, "--skill", "unicode", "--diff")
        self.assertIn(f'+description: "{description}"', out)
        self.assertFalse(project.exists())
        receipt = self.receipt(self.run_cli("codex", "--project", project, "--skill", "unicode"))
        target = project / ".agents" / "skills" / "q-toolkit-unicode"
        expected = f'---\r\nname: "q-toolkit-unicode"\r\ndescription: "{description}"\r\n---\r\n# Từ vựng\r\n'
        self.assertEqual((target / "SKILL.md").read_bytes(), expected.encode("utf-8"))
        self.assertEqual((target / resource).read_bytes(), contents)
        self.assertTrue(receipt.is_file())
        self.run_cli("--rollback", receipt)
        self.assertFalse(target.exists())
        self.assertEqual(install.inventory(source), before)

    def test_lock_blocks_concurrent_install(self):
        with install.lock_roots([self.root]):
            self.assertIn("Could not lock", self.codex(expected=1))
        self.assertFalse((self.root / "q-toolkit-alpha").exists())
        self.codex()

    def test_lock_blocks_concurrent_rollback_across_destinations(self):
        second = self.project / "second destination" / "skills"
        receipt = self.receipt(self.codex("--skill", "alpha",
                                         "--dest", "codex=.agents/skills",
                                         "--dest", f"codex={second}"))
        before = install.inventory(self.project)
        with install.lock_roots([second]):
            out = self.run_cli("--rollback", receipt, expected=1)
            self.assertIn("Could not lock", out)
        self.assertEqual(install.inventory(self.project), before)
        self.run_cli("--rollback", receipt)
        for root in (self.root, second):
            self.assertFalse((root / "q-toolkit-alpha").exists())

    @unittest.skipUnless(os.name == "nt", "Needs native Windows PowerShell")
    def test_powershell_entry_installs_and_rolls_back(self):
        for shell in ("powershell.exe", "pwsh.exe"):
            with self.subTest(shell=shell):
                project = self.base / f"Dự án {shell}"
                command = [shell, "-NoLogo", "-NoProfile", "-NonInteractive", "-Command"]
                utf8 = "[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false); "
                env = self.env | {"INSTALLER_TEST_PROJECT": str(project)}
                install_cmd = r"py -3 .\install.py codex --project $env:INSTALLER_TEST_PROJECT --skill beta"
                rollback_cmd = r"py -3 .\install.py --rollback $env:INSTALLER_TEST_RECEIPT"
                out = self.run_command(
                    [*command, f"{utf8}{install_cmd}; exit $LASTEXITCODE"],
                    cwd=self.checkout, env=env,
                )
                receipt = self.receipt(out)
                target = project / ".agents" / "skills" / "q-toolkit-beta"
                self.assertTrue((target / "SKILL.md").is_file())
                self.assertTrue(receipt.is_file())
                self.run_command(
                    [*command, f"{utf8}{rollback_cmd}; exit $LASTEXITCODE"],
                    cwd=self.checkout, env=env | {"INSTALLER_TEST_RECEIPT": str(receipt)},
                )
                self.assertFalse(target.exists())

    @unittest.skipUnless(os.name == "posix", "Needs POSIX links and shell")
    def test_bash_entry_and_symlink_safety(self):
        out = self.run_cli("agy", "--project", self.project, "--dry-run", bash=True)
        self.assertIn(str(self.root / "q-toolkit-alpha"), out)
        unrelated = self.base / "outside"
        unrelated.mkdir()
        self.root.mkdir(parents=True)
        (self.root / "q-toolkit-alpha").symlink_to(unrelated, target_is_directory=True)
        self.codex("--force", expected=1)
        self.assertEqual(list(unrelated.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
