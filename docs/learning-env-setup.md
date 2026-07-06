# Learning Environment Setup

This repo doubles as a template for a "derive-it-yourself" learning environment.
The goal: solutions come from you, not from an autocomplete model.

## What's configured

- `.vscode/settings.json` — disables GitHub Copilot for **this workspace only**
  (`github.copilot.enable: {"*": false}`, `inlineSuggest.enable: false`).
  Your other projects are unaffected.
- `.vscode/extensions.json` — recommends Pylance; marks Copilot and IntelliCode
  as unwanted so VS Code won't nudge you to install them here.

## Why generative completion is OFF but LSP is ON

Two different tools wear the name "autocomplete":

- **Symbol completion (Pylance/LSP) — KEPT ON.** Completes identifiers that
  *already exist*: stdlib, numpy, sympy, and **your own `euler` blocks**. It cannot
  author an algorithm. Autocompleting a block you already wrote is the *point* —
  reusing finished building blocks is the skill being built. Discovering that
  `math.isqrt` exists is a *pointer*, fully in keeping with the philosophy.
- **Generative/predictive completion — TURNED OFF.** Copilot writes whole function
  bodies from a signature or docstring; IntelliCode adds ML-ranked / whole-line
  predictions. These hand you the from-scratch logic you're meant to derive.

The line: *completing what exists* is fine; *predicting/generating new logic* is off.

## Replicating this for your own learning repo

1. Add `.vscode/settings.json` with the Copilot-disable keys above; commit it
   (don't blanket-ignore `.vscode/`).
2. Add `.vscode/extensions.json` recommending Pylance, unwanted Copilot/IntelliCode.
3. Reload the window (`Ctrl+Shift+P` → "Developer: Reload Window").
4. Confirm via the Copilot status-bar icon (disabled for workspace).
