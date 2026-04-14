# Agentic Coding Starter Kit

> This repo accompanies the **"Vibe Coding is Dead"** session at NST RU — April 2026.

A starter template for AI-assisted development. Two filled-in templates, one worked example, and a short guide to the workflow and the free tools you can use to start building today.

## Who this is for

You've written some code — assignments, side projects, maybe an internship — but you've never used a CLI coding agent. You've heard people talk about Claude Code, opencode, Codex, Cursor and you're not sure where to start. This kit gives you the file scaffolding that makes any coding agent useful, plus a worked example you can run in fifteen minutes.

If you've already shipped agent-driven projects, this will look basic. It's meant to be.

## What's in this repo

```
.
├── README.md                  # this file — the guide
├── AGENTS.md.template         # heavily commented template, the source-of-truth file
├── CLAUDE.md.template         # thin wrapper for Claude Code (points at AGENTS.md)
└── example/                   # complete worked example: a tiny Python greeter CLI
    ├── README.md              # what to look at and how to run it
    ├── AGENTS.md              # filled-in real instance of the template
    ├── CLAUDE.md              # symlink → AGENTS.md
    ├── .env.example
    ├── .gitignore
    ├── pyproject.toml
    ├── .claude/
    │   ├── hooks.json.example # one sample hook (auto-format + test count)
    │   └── skills/
    │       └── verify-code/
    │           └── SKILL.md   # one sample skill with YAML frontmatter
    ├── src/greet/             # the actual code (intentionally trivial)
    └── tests/
```

## How to use this kit

```bash
git clone https://github.com/ash1794/nst-ru-vibe-engineering-starter-kit.git
cd nst-ru-vibe-engineering-starter-kit
```

1. **Read `example/AGENTS.md`.** It's a complete, working instance of the template applied to a tiny project. Five minutes.
2. **Run the example.** `cd example && uv sync --extra dev && uv run pytest -q`. Try the agent loop described in `example/README.md`.
3. **For your own project**, copy the templates:
   ```bash
   cp /path/to/this/AGENTS.md.template my-project/AGENTS.md
   cd my-project
   ln -s AGENTS.md CLAUDE.md
   ```
4. **Edit `AGENTS.md`** — replace every `{{placeholder}}` and delete the `<!-- comment -->` blocks once you understand what they say.
5. **Start coding** with the agent of your choice (see "Free tools" below).

## What is `AGENTS.md` and why does it matter

`AGENTS.md` is a markdown file at the root of your project that tells the coding agent who it is, what it's working on, what tools to use, what rules to follow, and what mistakes to avoid. When you start an agent session in a directory, the agent reads this file first and uses it as instructions for the entire session.

Without it, the agent guesses. It guesses your package manager, your test command, your project layout, your conventions. It will guess wrong half the time and "helpfully" do things you didn't ask for. With a good `AGENTS.md`, a fresh agent session knows your project as well as you do — and ships work that doesn't need to be undone.

`AGENTS.md` is the cross-harness standard. opencode, OpenAI Codex, Gemini CLI, Cursor, and most other modern coding agents read it natively. Treat it as the source of truth for everything you want the agent to know.

## What is `CLAUDE.md`

Claude Code (Anthropic's official CLI) looks for `CLAUDE.md` instead of `AGENTS.md` for historical reasons. Rather than maintain two files that drift apart, the convention in this kit is: `AGENTS.md` is the real file, and `CLAUDE.md` is a symlink (or one-line `@AGENTS.md` include) pointing to it. One source of truth, every harness reads it. See `CLAUDE.md.template` for the exact one-liner.

## The 10 principles

The `AGENTS.md.template` walks through ten section headings, each one a teachable principle. The first six are the minimum viable version — ship those on day one. The last four are level-ups you add as your project grows.

**Core six (start here):**

1. **Identity First** — first three lines: who the agent is, what it's focused on, what it must never touch.
2. **Product context** — one paragraph for an engineer who has never seen this repo.
3. **Exact commands, no guessing** — exact binary names and exact commands for tests, lint, types, build.
4. **Layout is a contract** — annotated directory tree showing where new code goes.
5. **The Verification Ladder** — numbered commands fast → slow that the agent runs before claiming "done".
6. **Rules with severity (MUST / SHOULD / SHOULD NOT)** — so the agent knows what's blocking versus advisory.

**Level-up four (add as you grow):**

7. **Known issues & gotchas** — the quirks an agent can't see by reading the code.
8. **Anti-pattern catalogue** — mistakes the project has already made, written down so they aren't repeated.
9. **Shortcuts** — named aliases (ZTEST, ZLINT, ZSHIP) for multi-step command sequences.
10. **What's automated** — which rules are enforced by hooks or CI versus which the agent must remember.

## The RPI workflow — Research, Plan, Implement

The single biggest lift in agent productivity is refusing to skip straight to "implement." The RPI workflow forces three explicit phases.

**Research** comes first. Before writing any code, the agent (or you) gathers what's already known: read the relevant existing code, check how similar problems were solved elsewhere in the project, look up the docs for any unfamiliar API, find any prior discussions or decisions. Research outputs a short summary of what you learned — not code yet. This phase prevents the most common failure mode: an agent that builds something the project already has, or builds it the wrong way because it didn't read the surrounding context.

**Plan** comes second. With the research in hand, write down what you're going to build before you build it. The plan lists files you'll touch, the changes per file, the tests you'll add, and the verification steps. A good plan is short — half a page — but specific enough that two different agents would produce roughly the same implementation from it. The plan is the contract between you and the agent. If you can't write the plan, the task isn't ready to implement.

**Implement** comes last and is the smallest phase. With research done and a plan in hand, the agent writes the code, runs the verification ladder, and reports back. Implementation is fast precisely because the hard thinking happened in the first two steps. If implementation throws up surprises, that's a signal to go back to research, not to improvise.

## Free tools to get started

You don't need to pay for anything to start.

- **[opencode](https://opencode.ai/)** — open-source CLI agent that reads `AGENTS.md` natively. Bring your own API key from any provider listed below. Works on macOS, Linux, and Windows (WSL).
- **[Aider](https://aider.chat/)** — long-running open-source CLI agent. Mature, well-documented, works with any LLM provider.
- **[Groq](https://console.groq.com/)** — generous free tier with very fast inference for open-weight models (Llama 3.x, Mixtral, Qwen). Best for iterative work where speed matters more than peak quality.
- **[Google AI Studio (Gemini)](https://aistudio.google.com/)** — free API tier with substantial daily limits on Gemini 2.x models, including the Pro tier. **In India**, Jio SIM users get Gemini Pro free as part of their plan — check the MyJio app.
- **[OpenRouter](https://openrouter.ai/)** — single API key that routes to dozens of providers, including several free models (DeepSeek, Llama variants, Mistral). Useful when you want to compare models on the same task.
- **[Mistral La Plateforme](https://console.mistral.ai/)** — free tier for testing Mistral and Codestral models.

A practical starter combo: **opencode + Groq for fast iteration, Gemini for higher-quality reasoning.** Both providers free, opencode is free, total cost for first-month learning: zero.

## Recommended reading

Two short pieces from the NST RU blog that expand on the ideas in this kit:

- **"Vibe Coding is Gambling — here's how to stop"** ([newtonschooloftech.substack.com](https://newtonschooloftech.substack.com/p/vibe-coding-is-gambling-heres-how)). Why prompting-and-hoping stops scaling the moment your project has more than one file, and what to do instead.
- **"The Prep Work is the Work"** ([newtonschooloftech.substack.com](https://newtonschooloftech.substack.com/p/the-prep-work-is-the-work)). Where the real leverage in agent-driven development lives — spoiler: not in the implement step.

Then go deeper:

- **Geoffrey Huntley — "How to build a coding agent"** ([ghuntley.com](https://ghuntley.com/)). Walks through what's actually inside a coding agent. Demystifies the magic and shows you that the loop is simpler than you'd guess. After reading this you'll understand why `AGENTS.md` matters.
- **Anthropic — "Building effective agents"** ([anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)). The reference essay on agent design patterns. Teaches you when to use chains, routers, parallelisation, and orchestrator-workers — and when a simple prompt is enough.
- **Dex Horthy (HumanLayer) — "No Vibes Allowed: Solving Hard Problems in Complex Codebases"** ([AI Engineer talk, YouTube](https://www.youtube.com/watch?v=rmvDxxNubIg)). The harness-engineering companion to everything in this kit. Dex walks through how to shape the environment an agent runs in — context files, hooks, skills, feedback loops — so it can handle real problems in large codebases rather than just toy scripts. Watch this when you've outgrown the template and want to understand how the professionals tune their setup.

## Next steps

1. Run the `example/` project. Try modifying it with an agent. Notice what happens differently because `AGENTS.md` exists.
2. Pick one of your own projects — anything, even a class assignment. Copy the template, fill in five sections, symlink CLAUDE.md, and start a session.
3. After a week, look at your `AGENTS.md` again. Add one new gotcha. Add one new shortcut. The file is alive — it gets better as you discover what bites.

That's the whole game. The agent isn't smart by default. It becomes smart when you give it context. This kit is the shortest path from "I have no idea where to start" to "I have a project an agent can actually help me with."
