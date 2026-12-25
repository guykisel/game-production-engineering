---
tags: [Explainer, Collaboration, Operations]
---

# Game production engineering roles and responsibilities

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/role/index.md)</span>

**Game production engineers** build, operate and improve the systems people use to make, test and deliver games. Responsibilities can include development tools, build services and delivery to test devices.

[General principles](../principles/index.md) · [Review a recurring manual task](../principles/work.md)

## Example: successful package, launch failure

A **green build** means the job passed its configured checks. If the game crashes on launch, check whether the job started the [installed game](../game/packaging.md) or stopped after creating the package.

Twelve people are about to try a new level. The game crashes on launch. QA confirms the installed package ID. The build job compiled and packaged the game successfully but never started it.

The engineer tries the package on a clean test machine and sees the same crash. The startup log names a missing library. It’s already installed on the programmers’ machines along with their development tools. The team left it out of the installer.

An earlier build is a useful fallback only if it includes the level under test. The corrected installer needs a launch check on a clean machine.

## Adding a launch check

The engineer adds a check that installs the package on a fresh test machine and starts the game. The report now distinguishes “packaged” from “reached the main menu.” This check does not cover loading the new level.

In the [factory analogy](../factory.md), the role corresponds to the engineers who design, run and maintain the assembly line.

Investigations can also start with [unreported workflow problems](friction.md), such as recurring manual steps before a playtest.

## Related tasks

- **Working together:** [Agree on the outcome and the limits of an investigation](mandate.md).
- **Hiring:** [Write the job description](hiring.md) around the work your team needs covered.
- **Planning:** [Make room for support and small fixes](operations.md) alongside project work.
- **Judgment:** [Raise the alarm and know when to act](authority.md), even when someone else makes the decision.
- **Technical depth:** [Use statistics and dependency graphs](math.md) to find what a summary hides.
- **Improvement:** [Keep the evidence when a retry works](retries.md) and get it to someone who can use it.

This is a fictional example. [Related job titles](../terms/roles.md) describe different parts of the work. [Public roles and practitioner writing](../sources/discipline.md) show several ways to divide it.
