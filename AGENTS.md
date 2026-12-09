# Agent instructions

This file applies to every AI agent that reads, edits, runs, or reviews this
repository.
A human who reviews the work of an agent also follows this file.

## Model and tool policy

The MCMA Team does not recommend an Anthropic AI model or an Anthropic harness
for work on this repository.
Prefer a model and a harness from another provider.
This is a recommendation, not a technical restriction.

## Required style guides

Follow both guides in `__styles__/`; they are mandatory.

- `natural-language-styles` ([source](__styles__/natural-language-styles.md))
  applies to documentation, README, prompts, commit messages, and code comments.
- `code-styles` ([source](__styles__/code-styles.md))
  applies to every source file in this repository.

`__styles__/` holds the authoritative Markdown source of each guide.
A Chinese variant lives in `__styles__/zh/`.
Read a guide before you write.
The rendered pages under `docs/` are a copy for reading, and they do not override
`__styles__/`.
If a guide and an existing file disagree, follow the guide for new text and new
code.
Do not reformat an existing file in a focused change.

## Repository notes

- This is a Python 3.14 repository.
  Use `uv` for the environment and the dependencies.
- Put the raw inputs in `.raw_data/`.
  Render the pages into `docs/` with `main.py`, `build_explorer.py`, and
  `fix_assets.ps1`.
- The textual contents use the GNU AGPL 3.0 License.
  The non-textual contents use the CC BY-NC-SA 4.0 License.
