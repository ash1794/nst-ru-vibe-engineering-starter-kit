# Greet — worked example for the agentic-coding starter kit

- **Role**: Backend engineer for a tiny Python CLI utility.
- **Focus**: A `greet <name>` command with multilingual output and a clean, fast test suite.
- **Out of scope**: Networking, persistence, web UIs, third-party SDKs. This project is intentionally zero-dep beyond test and lint tooling.

## What this is

`greet` is a single-command CLI that prints a friendly greeting in one of four languages (`en`, `es`, `fr`, `hi`). It exists to show — by working example — what a well-instructed project looks like to a coding agent. Real users: nobody. This is a teaching artifact. "Shipped" means the test suite passes, mypy is clean, and `greet Ada --lang fr` prints `Bonjour, Ada!`.

## Stack & tooling

- **Language**: Python 3.10+
- **Package manager**: `uv` (lockfile generated on first `uv sync`)
- **Test runner**: `uv run pytest -q`
- **Linter / formatter**: `uv run ruff check --fix && uv run ruff format`
- **Type checker**: `uv run mypy src/greet`
- **Build**: `uv build` (produces a wheel; not used in normal dev)

**Activation step (run this first, every session):**

```bash
uv sync --extra dev
```

## Project layout

```
example/
├── src/
│   └── greet/
│       ├── __init__.py     # public surface, re-exports greet()
│       ├── core.py         # greet() function and the GREETINGS table
│       └── cli.py          # argparse entry point, the only place print() lives
├── tests/
│   └── test_greet.py       # pytest cases — unit + CLI integration
├── .claude/
│   ├── hooks.json.example  # sample hook config — rename to activate
│   └── skills/
│       └── verify-code/    # one example skill (YAML frontmatter pattern)
├── pyproject.toml          # project metadata, deps, ruff/mypy/pytest config
├── .env.example            # template for environment variables
├── .gitignore
├── AGENTS.md               # this file — source of truth for agent context
└── CLAUDE.md               # symlink to AGENTS.md, for Claude Code
```

## Verification ladder (run in order, stop at first failure)

Before claiming any change is "done", run these in order:

1. **Format & lint** — `uv run ruff check --fix src/ tests/ && uv run ruff format src/ tests/`
2. **Type check** — `uv run mypy src/greet`
3. **Unit tests** — `uv run pytest -q`
4. **CLI smoke** — `uv run greet Ada --lang fr` (expect output: `Bonjour, Ada!`)

If you can't run a step (env not synced, missing dep), say so explicitly and run `uv sync --extra dev` first. Do not skip steps silently.

You can also invoke the `verify-code` skill (`/verify-code` in Claude Code) — same effect, one command.

## Rules

### Architecture
- **A-1 (MUST)**: All language strings live in the `GREETINGS` dict in `core.py`. Adding a language means one line in that dict plus one parametrized test case. Nothing else.
- **A-2 (MUST)**: `core.py` must not import from `cli.py`. The CLI depends on core; never the reverse.
- **A-3 (SHOULD)**: New CLI flags go through argparse in `cli.py`, not direct `sys.argv` parsing.

### Testing
- **T-1 (MUST)**: Every supported language has an explicit parametrized test case in `test_supported_languages`.
- **T-2 (MUST)**: Empty-name input must remain a `ValueError`. The test for it is the spec — don't relax it to silently return an empty string.
- **T-3 (SHOULD)**: Use `monkeypatch.setenv` for env-var-dependent tests. Direct `os.environ[...] = ...` leaks across tests and causes flakiness.

### Style
- **S-1 (MUST)**: Type hints on every public function. mypy strict mode is on; CI would fail without them.
- **S-2 (SHOULD NOT)**: No `print()` outside `cli.py`. `core.py` signals errors with exceptions; `cli.py` is the only layer that catches and converts to exit codes.

## Known issues & gotchas

- **`uv run greet` requires `uv sync --extra dev` first.** A fresh clone with no `.venv/` fails with "command not found". Always sync before the first run.
- **`GREET_LANG` is read at call time, not import time.** Set it in your shell or via `monkeypatch.setenv` in tests. A `.env` file is NOT auto-loaded — this project deliberately avoids `python-dotenv` to keep the dependency surface at zero.
- **Unsupported language codes silently fall back to English.** This is intentional (graceful degradation). If your new language doesn't appear, check spelling in `GREETINGS` first.

## Anti-patterns to avoid

- **Don't add a runtime dependency.** The example is zero-dep beyond test/lint tooling. If you reach for `requests` or `pydantic`, the example has outgrown its purpose.
- **Don't widen `greet()` to accept `None` for `name`.** The empty-string check exists to teach explicit error handling. Keeping it narrow is the point.
- **Don't catch `ValueError` in `core.py`.** Let it propagate. `cli.py` is the only layer that converts exceptions to exit codes — that separation is the lesson.

## Shortcuts

When the user types one of these, run the mapped command:

- **ZTEST** — `uv run pytest -q`
- **ZLINT** — `uv run ruff check --fix src/ tests/ && uv run ruff format src/ tests/ && uv run mypy src/greet`
- **ZVERIFY** — `ZLINT && ZTEST && uv run greet Ada --lang fr` (the full ladder in one shot)

## What's automated

- **On session start**: the `SessionStart` hook in `.claude/hooks.json.example` echoes the current test count so you spot accidental deletions immediately. Rename to `hooks.json` to activate.
- **After every Edit/Write**: the `PostToolUse` hook runs `ruff format` on `src/` and `tests/` — your code stays formatted without you having to remember.
- **In CI**: not configured for the example. A real project should run ZLINT and ZTEST on every PR.

Rules NOT in this list are unenforced — you must remember them yourself.
