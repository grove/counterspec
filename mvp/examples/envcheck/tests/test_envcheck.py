"""Acceptance tests for envcheck matching verified BRIEF.md (Examples 1-8).

Note: Duplicate-key behavior (ADJ-07) and --json `values` on empty/exit-1 runs
(ADJ-08) remain open human-intent questions and are intentionally not locked in
by strict acceptance assertions here.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    existing = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = f"{SRC_DIR}{os.pathsep}{existing}" if existing else str(SRC_DIR)
    return subprocess.run(
        [sys.executable, "-m", "envcheck", *args],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )


class EnvcheckAcceptanceTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmpdir.name)

    def tearDown(self) -> None:
        self._tmpdir.cleanup()

    def write(self, name: str, content: str) -> Path:
        path = self.tmp / name
        path.write_text(content, encoding="utf-8")
        return path

    def test_example_1_valid_file_with_optional_key(self) -> None:
        schema = self.write(".env.example", "APP_NAME=demo\nDEBUG=\n")
        env_file = self.write(".env", "APP_NAME=billing\n")
        res = run_cli(str(env_file), "--schema", str(schema))
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.strip(), "OK")
        self.assertEqual(res.stderr, "")

    def test_example_2_missing_required_key(self) -> None:
        schema = self.write(".env.example", "APP_NAME=demo\nAPI_KEY=changeme\n")
        env_file = self.write(".env", "APP_NAME=billing\n")
        res = run_cli(str(env_file), "--schema", str(schema))
        self.assertEqual(res.returncode, 1)
        self.assertEqual(res.stdout, "")
        self.assertIn("API_KEY", res.stderr)

    def test_example_3_json_redaction_case_insensitive(self) -> None:
        schema = self.write(
            ".env.example",
            "APP_NAME=demo\nAPI_KEY=changeme\ndb_password=changeme\n",
        )
        env_file = self.write(
            ".env",
            "APP_NAME=billing\nAPI_KEY=supersecret123\ndb_password=s3cr3t\n",
        )
        res = run_cli(str(env_file), "--schema", str(schema), "--json")
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stderr, "")
        data = json.loads(res.stdout)
        self.assertTrue(data["ok"])
        self.assertEqual(data["errors"], [])
        self.assertEqual(
            data["values"],
            {
                "APP_NAME": "billing",
                "API_KEY": "[REDACTED]",
                "db_password": "[REDACTED]",
            },
        )
        self.assertNotIn("supersecret123", res.stdout)
        self.assertNotIn("s3cr3t", res.stdout)

    def test_example_4_unknown_keys_and_strict_mode(self) -> None:
        schema = self.write(".env.example", "APP_NAME=demo\n")
        for extra_line in ("EXTRA=1", "EXTRA="):
            env_file = self.write(".env", f"APP_NAME=billing\n{extra_line}\n")
            non_strict = run_cli(str(env_file), "--schema", str(schema))
            self.assertEqual(non_strict.returncode, 0)
            self.assertEqual(non_strict.stdout.strip(), "OK")
            self.assertEqual(non_strict.stderr, "")

            strict = run_cli(str(env_file), "--schema", str(schema), "--strict")
            self.assertEqual(strict.returncode, 1)
            self.assertEqual(strict.stdout, "")
            self.assertIn("EXTRA", strict.stderr)

    def test_example_5_empty_and_quoted_empty_required_value(self) -> None:
        schema = self.write(".env.example", "API_KEY=changeme\n")
        for line in ("API_KEY=", 'API_KEY=""', "API_KEY='   '"):
            env_file = self.write(".env", f"{line}\n")
            res = run_cli(str(env_file), "--schema", str(schema))
            self.assertEqual(res.returncode, 1)
            self.assertEqual(res.stdout, "")
            self.assertIn("API_KEY", res.stderr)

    def test_example_6_quoted_value_and_equals_in_value(self) -> None:
        schema = self.write(
            ".env.example",
            "   # indented comment\n\nDATABASE_URL=example\nNOTE=hello\n",
        )
        env_file = self.write(
            ".env",
            'DATABASE_URL = "postgres://u:p@h/db?sslmode=require"\n'
            "NOTE=hello # literal\n",
        )
        res = run_cli(str(env_file), "--schema", str(schema), "--json")
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stderr, "")
        data = json.loads(res.stdout)
        self.assertTrue(data["ok"])
        self.assertEqual(
            data["values"]["DATABASE_URL"],
            "postgres://u:p@h/db?sslmode=require",
        )
        self.assertEqual(data["values"]["NOTE"], "hello # literal")

    def test_example_7_malformed_line_never_leaks_secret(self) -> None:
        schema = self.write(".env.example", "API_KEY=changeme\n")
        env_file = self.write(".env", 'API_KEY="unterminated_supersecret123\n')

        text_res = run_cli(str(env_file), "--schema", str(schema))
        self.assertEqual(text_res.returncode, 1)
        self.assertEqual(text_res.stdout, "")
        self.assertIn("line 1", text_res.stderr)
        self.assertNotIn("supersecret123", text_res.stderr)

        json_res = run_cli(str(env_file), "--schema", str(schema), "--json")
        self.assertEqual(json_res.returncode, 1)
        self.assertEqual(json_res.stderr, "")
        data = json.loads(json_res.stdout)
        self.assertFalse(data["ok"])
        self.assertTrue(any("line 1" in err for err in data["errors"]))
        self.assertNotIn("supersecret123", json_res.stdout)

    def test_single_quote_char_and_trailing_chars_rejected(self) -> None:
        schema = self.write(".env.example", "A=1\nB=2\n")
        env_file = self.write(".env", 'A="\nB="ok"extra\n')
        res = run_cli(str(env_file), "--schema", str(schema))
        self.assertEqual(res.returncode, 1)
        self.assertEqual(res.stdout, "")
        self.assertIn("line 1", res.stderr)
        self.assertIn("line 2", res.stderr)

    def test_example_8_missing_file_non_utf8_and_missing_schema_flag(self) -> None:
        schema = self.write(".env.example", "APP_NAME=demo\n")
        missing = self.tmp / "does_not_exist.env"

        res_missing = run_cli(str(missing), "--schema", str(schema), "--json")
        self.assertEqual(res_missing.returncode, 2)
        self.assertEqual(res_missing.stdout, "")
        self.assertNotEqual(res_missing.stderr.strip(), "")

        bad_utf8 = self.tmp / "bad.env"
        bad_utf8.write_bytes(b"API_KEY=\xff\xfe_secret\n")
        res_utf8 = run_cli(str(bad_utf8), "--schema", str(schema), "--json")
        self.assertEqual(res_utf8.returncode, 2)
        self.assertEqual(res_utf8.stdout, "")
        self.assertIn("UTF-8", res_utf8.stderr)
        self.assertNotIn("_secret", res_utf8.stderr)

        env_file = self.write(".env", "APP_NAME=billing\n")
        res_no_schema = run_cli(str(env_file), "--json")
        self.assertEqual(res_no_schema.returncode, 2)
        self.assertEqual(res_no_schema.stdout, "")
        self.assertIn("--schema", res_no_schema.stderr)


if __name__ == "__main__":
    unittest.main()
