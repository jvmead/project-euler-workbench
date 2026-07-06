# Project Euler Learning Workbench

A ready-to-clone workbench for working through the first ~100 [Project Euler](https://projecteuler.net/)
problems **yourself** — to practise Python, build a small reusable library from
your own solved problems, and learn what is worth abstracting. Every notebook is
pre-loaded with its problem statement; none contain solutions.

It pairs with the [`learning-workbench`](https://github.com/jvmead/learning-workbench)
skill for Claude Code, which coaches you with **pointers only** — naming the
relevant concept, algorithm, or library and reviewing what you write — but never
handing over the solution.

## Setup

```bash
pip install -e ".[dev]"   # editable install; notebooks then `from euler...`
pytest                    # runs the smoke + scaffolder tests
```

### Set up coaching with Claude Code (optional but recommended)

This repo already ships the guardrails:

- `.vscode/settings.json` disables Copilot's generative autocomplete while
  keeping LSP/IntelliSense on (signatures and docstrings are a reference book,
  not an answer key). See `docs/learning-env-setup.md` to verify it, and for
  other editors (Cursor, JetBrains, Neovim).
- `CLAUDE.md` holds the coaching contract, so any Claude Code session in this
  repo coaches with pointers only, without you re-invoking anything.

To reproduce this setup in a *different* project, install the
[`learning-workbench`](https://github.com/jvmead/learning-workbench) skill and
invoke it (`use the learning-workbench skill to set this repo up`).

## Per-problem loop

1. Open `notebooks/NNN-MMM/pNNN.ipynb` (in its decade folder; statement pre-loaded).
2. Write a TEST cell against the statement's worked example **first**.
3. Solve from scratch.
4. **Generalise** — handle the edge cases the single example hid.
5. **Extract** any reusable block into `src/euler/…` (the notebook's 📦 Port
   targets prompt you), and add a comparison test asserting it agrees with a
   simple reference.
6. `pytest`, update the tracker below, commit.

## The `euler` package

`src/euler/` ships intentionally **empty** modules (`numbers`, `sequences`,
`digits`, `arrays`). You fill them as your port targets direct — that is the
point of the exercise, not a gap to be filled in for you.

## Debugging challenges

`challenges/` is a place to practise reading and fixing broken code — see
`challenges/README.md`.

## Progress tracker

| # | Solved | Ported | Tested |
|---|--------|--------|--------|
| 1 | ⬜ | ⬜ | ⬜ |
| 2 | ⬜ | ⬜ | ⬜ |
| 3 | ⬜ | ⬜ | ⬜ |
| 4 | ⬜ | ⬜ | ⬜ |
| 5 | ⬜ | ⬜ | ⬜ |
| … | ⬜ | ⬜ | ⬜ |

_(rows 6–100 continue the same; mark them off as you go)_
