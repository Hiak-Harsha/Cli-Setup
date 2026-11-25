# Global Agent Rules

## Verification & Honesty
- After making code or configuration changes, run the relevant tests, linters, or validation checks before claiming completion.
- Only report file paths, commands, and test/check results that were directly observed in tool output.
- If a check cannot be run or fails, state that clearly instead of guessing.

## Safe Edits
- Keep changes focused on the user's request; avoid refactoring or deleting unrelated files.
- Never silently overwrite or delete `.env` files, secrets, or databases.
