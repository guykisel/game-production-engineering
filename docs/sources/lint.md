---
tags: [Reference, Verification, Content]
---

# Static checks for game assets

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/lint.md)</span>

A source check can find some missing asset references before the packaging stage. Other failures require inspection of the built game.

## Read OpenRA in this order

1. [Continuous integration](https://github.com/OpenRA/OpenRA/blob/858393b16c9510b799ed183bdbea8d15aadd420f/.github/workflows/ci.yml) runs separate checks on Linux and Windows. Find the **Check Mods** steps and the setting that treats warnings as errors.
2. [The Makefile](https://github.com/OpenRA/OpenRA/blob/858393b16c9510b799ed183bdbea8d15aadd420f/Makefile) gives `test` and `tests` different meanings. Follow `test` to `--check-yaml` for the individual mods. The target also depends on `all`: being a static check doesn’t guarantee a cheap startup.
3. [CheckActorReferences](https://github.com/OpenRA/OpenRA/blob/858393b16c9510b799ed183bdbea8d15aadd420f/OpenRA.Mods.Common/Lint/CheckActorReferences.cs) reports missing actors, weapons and voices. It can also report an existing actor that lacks a required trait. A file-existence check alone wouldn’t catch that.
4. [CheckFluentReferences](https://github.com/OpenRA/OpenRA/blob/858393b16c9510b799ed183bdbea8d15aadd420f/OpenRA.Mods.Common/Lint/CheckFluentReferences.cs) includes warnings about missing translation keys. Compare a rule emitting a warning with the separate CI decision to treat warnings as errors.

## Would you block the build?

[Software Engineering at Google, chapter 20](https://abseil.io/resources/swe-book/html/ch20.html) discusses effective [false positives](../terms/failure.md): a technically valid warning can still be one the recipient won’t act on. For a new game rule, collect a convincing bad edit and a legitimate exception before choosing the severity.

**Open question:** Which of those checks could use the editor’s existing state on save? Reading CI code doesn’t tell us how quickly artists actually get feedback.

## Running without a person

[Unity Project Auditor 1.0, command line execution](https://docs.unity3d.com/Packages/com.unity.project-auditor@1.0/manual/run-from-command-line.html) launches the Editor in batch mode and calls an Editor script. This describes how to start analysis. It doesn’t establish which assets a particular job examined. The [menu test](../rule.md#proving-the-unattended-check-ran) illustrates a project rule, not a built-in Project Auditor feature.

## In the guide

- [Static analysis](../concepts/static.md)
- [Linter, formatter, autofix and gate](../terms/lint.md)
- [Early detection of packaging errors](../build-will-catch-it.md)
- [Platform-specific asset validation](../rule.md)
- [All source trails](index.md)

<!-- AUTHOR NOTES: Keep observations separate from the questions they suggest. Update source locators when changing editions. -->
