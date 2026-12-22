"""Regression cases for scripts outside the proof import graph."""

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_sources as checks


class SourceTests(unittest.TestCase):
    def errors(self, data, name="scripts/RunQueue.lean"):
        return list(checks.source_errors(Path(name), data))

    def test_standalone_drivers(self):
        for name in ("GroupReplay", "RunQueue"):
            path = f"scripts/{name}.lean"
            body = b"/- Driver -/\nimport Lean\n\ndef main : IO Unit := pure ()\n"
            with self.subTest(path=path):
                self.assertEqual(
                    self.errors(body, path), ["missing initial module header"]
                )
                self.assertEqual(self.errors(b"module\n" + body, path), [])

    def test_comment_and_token_boundaries(self):
        self.assertTrue(checks.starts_module("-- notes\n/- A /- B -/ C -/ module-- OK"))
        self.assertTrue(checks.starts_module("/-/- text -/\nmodule\n"))
        for text in (
            "-- module\nimport Lean",
            "/- module -/",
            "/- module",
            "/-! doc -/\nmodule",
            "/-- doc -/\nmodule",
            "\ufeffmodule",
            "\tmodule",
            "module?",
            "module℘",
            "module\t\nimport Lean",
            "module.Foo",
            "module.«Foo»",
            "module₁",
            "moduleα",
            "moduleFoo",
            "import Lean\nmodule",
        ):
            with self.subTest(text=text):
                self.assertFalse(checks.starts_module(text))

    def test_limits(self):
        for line in (b"\n", b"\r\n"):
            full = b"module" + line + (b"--" + line) * 9999
            self.assertFalse(self.errors(full))
            self.assertFalse(self.errors(full[: -len(line)]))
            self.assertTrue(self.errors(full + b"-"))
        self.assertFalse(self.errors(b"import Lake", "deps/lakefile.lean"))
        self.assertTrue(self.errors(b"\n" * 10001, "deps/lakefile.lean"))
        self.assertTrue(self.errors(b"module\n" + b"\n" * 1000, "lean/Challenge.lean"))
        self.assertTrue(
            self.errors(b"module\n--" + b"x" * 102400, "lean/Challenge.lean")
        )
        self.assertTrue(self.errors(b"module\n\xff"))

    def test_compiler_checks_unused_scripts_and_requires_a_complete_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "lean").mkdir()
            (root / "lean/lakefile.lean").write_bytes(b"import Lake")
            (root / "scripts").mkdir()
            extra = root / "scripts/Unused.lean"
            extra.write_bytes(b"module\n")
            for rows, message in (
                ([], "Incomplete Lean header report"),
                ([{"errors": ["parse error"]}], "scripts/Unused.lean: parse error"),
                ([{"errors": [], "result": {"isModule": False}}], "missing module"),
            ):
                reply = json.dumps({"imports": rows}).encode()
                with patch.object(
                    checks.subprocess, "check_output", return_value=reply
                ) as run:
                    with self.assertRaisesRegex(ValueError, message):
                        checks.run(root, lean=["lean"])
                    run.assert_called_once_with(
                        ["lean", "--deps-json", extra], cwd=root / "lean"
                    )

    def test_archive_includes_unused_sources(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for dirname in (".git-cache/.git", ".lake", "nested/local"):
                file = root / dirname / "Unused.lean"
                file.parent.mkdir(parents=True)
                file.write_bytes(b"import Lean\n")
            with self.assertRaisesRegex(
                ValueError, "nested/local/Unused.lean"
            ) as error:
                checks.run(root)
            self.assertNotIn(".lake", str(error.exception))
            self.assertNotIn(".git/", str(error.exception))

    def test_git_modes_and_new_script(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".git").touch()
            driver = root / "RunQueue.lean"
            driver.write_bytes(b"import Lean\n")
            entry = b"120000 " + b"0" * 40 + b" 0\tscripts/Link.lean\0"
            with patch.object(checks.subprocess, "check_output", return_value=entry):
                with self.assertRaisesRegex(ValueError, "Lean source symlink") as error:
                    checks.run(root, [driver])
            self.assertIn("RunQueue.lean: missing initial module", str(error.exception))


if __name__ == "__main__":
    unittest.main()
