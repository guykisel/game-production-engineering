---
tags: [Reference, Verification]
defines: [static analysis]
---

# Static analysis

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/static.md)</span>

Static analysis examines a representation of a program without running that program. A finding depends on what the analysis can see and the assumptions it makes. The same idea applies to saved data and configuration.

A [linter](../terms/lint.md) is one way to present findings. Static analysis can also run inside the compiler or a build step. Whether a finding blocks the build is a separate decision.

## References

- [Software Engineering at Google, chapter 20](https://abseil.io/resources/swe-book/html/ch20.html)
- [Tricorder, ICSE 2015](https://research.google/pubs/tricorder-building-a-program-analysis-ecosystem/)

## Used in

[Early detection of packaging errors](../build-will-catch-it.md)

[Integrating game changes](../game/integration.md) · [Time to diagnose a failure](../diagnosis.md) · [Checks before a build](../preflight.md) · [Platform-specific asset validation](../rule.md) · [Verification of agent-generated changes](../agent-feedback.md) · [Converting code review findings into automated checks](../automation.md)

**Source trail:** [From a CI job to a missing game asset](../sources/lint.md)

<!-- AUTHOR NOTES: Keep this a reference entry. Put the game-specific interpretation on the linked pages. -->
