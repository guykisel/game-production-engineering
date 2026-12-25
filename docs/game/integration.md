---
tags: [Explainer, Verification]
---

# Integrating game changes

> [!WARNING]
> **Generated draft · needs rewrite**

A level change can break a game without changing a line of code. A designer might rename a spawn point that a mission script still expects to find.

Different checks get different evidence:

| Check | What a pass establishes in this example |
| --- | --- |
| Compile the script | The compiler accepts the lookup code. |
| Inspect the saved level | A spawn point with that name exists in the saved data. |
| Run the mission on target | The tested path reaches the spawn point in that build. |

A cheap check before submission can catch the rename. A later run on the integrated version can catch changes that only fail together.

[Multiplayer tests](multiplayer-tests.md) · [Testing client performance](client-performance.md)

[A tool update that merges cleanly and breaks an animation](../tool-merge.md)

## Foundations

[Continuous integration](../concepts/ci.md) · [Continuous delivery and deployment](../concepts/cd.md) · [Static analysis](../concepts/static.md)

## Further reading

- [Pre-submit and post-submit checks](https://abseil.io/resources/swe-book/html/ch23.html)
- [Unreal Data Validation](https://dev.epicgames.com/documentation/en-us/unreal-engine/data-validation-in-unreal-engine)
- [Automation tests](https://dev.epicgames.com/documentation/en-us/unreal-engine/automation-test-framework-in-unreal-engine)

## Worked examples

[What did the green retry prove?](../flaky.md) · [Who checks the validator?](../validation.md) · [AI wrote the fix. How does it know it worked?](../agent-feedback.md)

<!-- AUTHOR NOTES: Check the engine-specific claims against the linked manuals. Keep the example hypothetical and the general definition separate from engine terminology. -->
