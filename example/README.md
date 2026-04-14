# Greet — the worked example

This is the example project for the agentic-coding starter kit. It's a tiny Python CLI that prints a greeting in one of four languages. The code is intentionally trivial. **The structure is the point.** Look at how the project is organized for an agent, not at what the code does.

## What to look at

| File | Why it exists |
| --- | --- |
| `AGENTS.md` | The source of truth for agent instructions — every section of the starter kit's `AGENTS.md.template`, populated with real values for this project. Read this first. |
| `CLAUDE.md` | A symlink to `AGENTS.md`. Demonstrates the cross-harness portability pattern: one source of truth, every harness reads it. |
| `.claude/hooks.json.example` | One sample hook config showing two patterns — `SessionStart` for baseline reporting, `PostToolUse` for auto-formatting. Rename to `hooks.json` to activate. |
| `.claude/skills/verify-code/SKILL.md` | One sample skill showing the YAML frontmatter pattern that makes skills discoverable by the agent harness. |
| `.env.example` | Documents what environment variables exist. Copy to `.env` and fill in. The project itself doesn't load `.env` automatically — this is intentional. |
| `pyproject.toml` | Standard Python project metadata. Note how `ruff`, `mypy`, and `pytest` are all configured here in one place. |
| `src/greet/` | Three files: `core.py` (the function), `cli.py` (the argparse wrapper), `__init__.py` (the public surface). The split between `core` and `cli` is enforced by rule A-2 in `AGENTS.md`. |
| `tests/test_greet.py` | Unit tests for `greet()` plus integration tests for the CLI. Tests are the executable spec. |

## Run it

You need [`uv`](https://docs.astral.sh/uv/) installed. Then:

```bash
cd example
uv sync --extra dev
uv run greet Ada
uv run greet Ada --lang fr
uv run pytest -q
```

Expected output for the first command: `Hello, Ada!`. For the second: `Bonjour, Ada!`. The test suite should report `10 passed`.

## Try the agent loop

1. Open this directory in any agent harness (Claude Code, opencode, Codex, Gemini CLI).
2. The harness will read `AGENTS.md` (or `CLAUDE.md`, which symlinks to it) automatically.
3. Ask the agent: *"Add support for German. Greeting: Hallo."*
4. Watch how it follows the rules in `AGENTS.md` — adds one line to `GREETINGS`, adds one parametrized test case, runs the verification ladder, and reports done.
5. Now ask the agent: *"What does this project NOT do?"* — it should answer using the "Out of scope" line at the top of `AGENTS.md`. That's the value of putting identity first.

The point of the exercise: the agent's behavior is shaped by the file at the root, not by your prompt. A good `AGENTS.md` makes a vague prompt produce the right work.
