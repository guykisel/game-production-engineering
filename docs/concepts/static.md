---
tags: [Reference, Verification]
defines: [static analysis]
---

# Static analysis

> [!WARNING]
> **Generated draft · needs rewrite**

Static analysis examines a representation of a program without running that program. A finding depends on what the analysis can see and the assumptions it makes. The same idea applies to saved data and configuration.

A [linter](../terms/lint.md) is one way to present findings. Static analysis can also run inside the compiler or a build step. Whether a finding blocks the build is a separate decision.

## References

- [Software Engineering at Google, chapter 20](https://abseil.io/resources/swe-book/html/ch20.html)
- [Tricorder, ICSE 2015](https://research.google/pubs/tricorder-building-a-program-analysis-ecosystem/)

## Used in

[But the build will catch that](../build-will-catch-it.md)

[Integrating game changes](../game/integration.md) · [When does a failure become actionable?](../diagnosis.md) · [What can we know before the build?](../preflight.md) · [Can this icon ship on the target?](../rule.md) · [AI wrote the fix. How does it know it worked?](../agent-feedback.md) · [When should an agent’s advice become a rule?](../automation.md)

**Source trail:** [From a CI job to a missing game asset](../sources/lint.md)

<!-- AUTHOR NOTES: Keep this a reference entry. Put the game-specific interpretation on the linked pages. -->
