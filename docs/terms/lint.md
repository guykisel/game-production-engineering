---
tags: [Reference, Verification]
defines: [linter, linters, linting, formatter, autofix]
---

# Linter, formatter, autofix and gate

> [!WARNING]
> **Generated draft · needs rewrite**

“Can we add a linter?” might sound like “Can we make everyone use my preferred brace style?” You can check for [a repeated condition](https://eslint.org/docs/latest/rules/no-dupe-else-if) in an `if` chain without taking a position on braces.

| Term | What it does | Example |
| --- | --- | --- |
| Linter | Reports findings against selected rules | Flag a second branch with the same condition |
| Formatter | Produces text with a consistent layout | Rewrap a long expression |
| Autofix | Applies a proposed correction | Remove an unnecessary import |
| Gate | Decides whether work may proceed | Block submission on a particular finding |

These functions overlap. A linter can report style issues. A formatter can run in check mode without changing files. A tool can offer fixes you don’t have to apply. [Ruff](https://docs.astral.sh/ruff/linter/) ships both a linter and a [formatter](https://docs.astral.sh/ruff/formatter/) with separate commands.

Rule selection and enforcement are separate decisions. [ESLint](https://eslint.org/docs/latest/use/configure/rules) lets you turn a rule off, report a warning or report an error. Check how CI treats the result, too: a wrapper can make warnings blocking.

[Prettier’s comparison](https://prettier.io/docs/comparison) · [Static analysis](../concepts/static.md) · [But the build will catch that](../build-will-catch-it.md)

**Source trail:** [From a CI job to a missing game asset](../sources/lint.md)

<!-- AUTHOR NOTES: Illustrate functions, not exclusive product categories. Prefer a specific rule over a general endorsement of a tool. -->
