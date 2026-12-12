import io
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "config" / "hooks"))

import safety_gate  # noqa: E402


def run_gate(cmd: str) -> dict:
    payload = json.dumps({"toolCall": {"args": {"CommandLine": cmd}}})
    buf = io.StringIO()
    with patch.object(sys, "stdin", io.StringIO(payload)), patch.object(sys, "stdout", buf):
        safety_gate.main()
    return json.loads(buf.getvalue())


class TestSafetyGate(unittest.TestCase):
    def test_allows_safe_commands(self):
        for cmd in ["git status", "pytest tests/", "ls -la", "python --version"]:
            res = run_gate(cmd)
            self.assertEqual(res["decision"], "allow", f"Should allow: {cmd}")

    def test_asks_on_destructive_commands(self):
        dangerous = [
            "rm -rf ./build",
            "del /s /q temp",
            "Remove-Item -Recurse -Force ./dist",
            "git push origin main --force",
            "git reset --hard HEAD~1",
            "git clean -fd",
            "DROP TABLE users;",
            "Stop-Computer -Force",
        ]
        for cmd in dangerous:
            res = run_gate(cmd)
            self.assertEqual(res["decision"], "ask", f"Should ask on: {cmd}")

    def test_handles_invalid_json_gracefully(self):
        buf = io.StringIO()
        with patch.object(sys, "stdin", io.StringIO("{not-json")), patch.object(sys, "stdout", buf):
            safety_gate.main()
        self.assertEqual(json.loads(buf.getvalue())["decision"], "allow")

    def test_json_configs_are_valid(self):
        for rel in ["agy/settings.json", "config/hooks.json", "windows-terminal/keybinding.json"]:
            data = json.loads((REPO_ROOT / rel).read_text(encoding="utf-8"))
            self.assertIsInstance(data, dict, f"Invalid JSON object in {rel}")


if __name__ == "__main__":
    unittest.main()
