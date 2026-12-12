# agy-cli-setup

Personal configuration, safety rules, lifecycle hooks, and Windows Terminal keybindings for **Antigravity CLI (`agy`)**.

## Contents

- `windows-terminal/keybinding.json` — Windows Terminal `sendInput` shortcut (`Ctrl+Shift+Backspace`) to clear single-line or multi-line prompts in `agy` in one keypress.
- `agy/settings.json` — Sanitized `agy` CLI settings (`altScreenMode: "always"`, `editorMode: "vim"` with `vimInsertFirst: true`, and `permissions` rules for `ask`/`deny`).
- `config/AGENTS.md` — Global agent rules enforcing post-edit verification and safe, focused edits.
- `config/hooks.json` & `config/hooks/safety_gate.py` — `PreToolUse` hook on `run_command` that prompts for confirmation (`ask`) before running destructive shell commands.

## Setup (Windows)

1. Copy `config/AGENTS.md`, `config/hooks.json`, and `config/hooks/safety_gate.py` into `%USERPROFILE%\.gemini\config\`.
2. Merge `agy/settings.json` into `%USERPROFILE%\.gemini\antigravity-cli\settings.json`.
3. Add the action and keybinding from `windows-terminal/keybinding.json` to your Windows Terminal `settings.json`.

## License

MIT License — see [LICENSE](LICENSE) for details.
