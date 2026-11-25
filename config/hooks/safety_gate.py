"""PreToolUse safety gate for run_command in Antigravity CLI."""

import json
import re
import sys

DANGEROUS_PATTERNS = [
    r"\brm\s+-[^\s]*r[^\s]*f",
    r"\bdel\s+/[sq]",
    r"\bRemove-Item\b.*-Recurse",
    r"\bgit\s+push\b.*--force",
    r"\bgit\s+reset\s+--hard\b",
    r"\bgit\s+clean\s+-[^\s]*f",
    r"\b(?:DROP\s+(?:TABLE|DATABASE|SCHEMA)|TRUNCATE\s+TABLE)\b",
    r"\b(?:Stop-Computer|Restart-Computer|format\s+[a-zA-Z]:)\b",
]

COMPILED = [re.compile(p, re.IGNORECASE) for p in DANGEROUS_PATTERNS]


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print(json.dumps({"decision": "allow"}))
        return

    tool_call = payload.get("toolCall") or {}
    args = tool_call.get("args") or {}
    cmd = args.get("CommandLine") or ""

    for pattern in COMPILED:
        if pattern.search(cmd):
            print(
                json.dumps(
                    {
                        "decision": "ask",
                        "reason": (
                            "Safety gate: potentially destructive command "
                            "detected — please confirm before running."
                        ),
                    }
                )
            )
            return

    print(json.dumps({"decision": "allow"}))


if __name__ == "__main__":
    main()
