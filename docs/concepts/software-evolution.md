---
tags: [Reference, Systems, Operations]
defines: [Lehman’s laws of software evolution, software entropy, E-type software]
---

# Lehman’s laws of software evolution

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/software-evolution.md)</span>

Keeping a build pipeline useful can require changing it even when the team still wants the same thing: a playable build every morning. A new platform requirement can make yesterday’s working setup unsuitable for the next release.

Meir Lehman and colleagues studied how software changes over many releases. They called software tied to changing activities in the real world **E-type software**. Their observations about these systems became known as **Lehman’s laws of software evolution**. Two are especially useful when discussing maintenance.

## Continuing change and increasing complexity

- **Continuing change:** As the world around the software changes, the team may need to adapt it to keep it useful. A tool that still works for an archived build might no longer work for a current one.
- **Increasing complexity:** Changes can make the next change harder unless someone also works to keep the system understandable and easy to modify. Supporting two toolchains during a migration adds decisions about which to use. Removing the old one afterward can simplify the pipeline again.

The early name for the second idea was **increasing entropy**. Even that formulation allowed for work that maintains or reduces it. The analogy has limits. Elapsed time alone doesn’t tell you whether a tool is harder to change. A converter for one fixed file format may keep doing its job unchanged for years.

## Is the next upgrade harder?

Suppose the last two compiler upgrades each required changes to three build scripts. This time the team edits twelve. Before concluding that the pipeline is deteriorating, check what those scripts do.

| What changed? | What would help distinguish the cases? |
| --- | --- |
| The studio now supports four times as many targets. | Compare the work for a target supported in both periods. |
| Twelve scripts repeat the same decision. | Check whether the versions must differ. If not, try setting the version in one place and verify every target still uses it. |
| A tool generates twelve scripts from one setting. | Change the setting and regenerate. Count manual decisions and exceptions, not just changed files. |
| The old and new compilers must both work until a patch ships. | Identify the last branch that needs the old one. Check what can be removed after support ends. |

The number of files changed is easy to count. For a maintenance decision, also record how long a comparable upgrade took, what broke and whether someone else could repeat it. A larger pipeline may be easier to maintain than its predecessor.

## How much confidence to place in a law

Research has found more consistent support for continuing change than for increasing complexity. Studies differ on what to measure and whether they follow a whole product, a branch or an individual component. A history of frequent changes doesn’t establish that those changes were necessary, or that the next one will be harder.

Use the laws to pick a question to investigate. They don’t specify a maintenance budget, a replacement date or a fixed share of engineering time to reserve.

[Original formulations and empirical checks](../sources/tools.md#how-lehmans-laws-changed) · [Configuration drift](../service.md#software-entropy-and-configuration-drift) · [Essential and accidental complexity](no-silver-bullet.md) · [Sharing tools across projects](../sharing.md)
