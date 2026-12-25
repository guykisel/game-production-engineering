---
tags: [Worked example, Verification, Capacity]
---

# Test selection and prioritization

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/test-selection.md)</span>

**Selection** decides which tests run. **Prioritization** decides which run first. If the team wants earlier feedback but still needs every result, try changing the order before dropping tests.

[Test cases, suites and the difference between scope and cost](../terms/tests.md)

## A changed menu icon

A designer replaces an icon. The file opens in the editor. On one platform, the game loads a different menu layout and gets its icons from a separate package.

| When | What to run | What remains uncertain |
| --- | --- | --- |
| While editing | Validate the asset and its references. | Can the target package supply it? |
| At the start of [CI](../concepts/ci.md) | Repeat the quick checks on the proposed merge and resolve dependencies for each affected target. | Did the packaging rules include the file? |
| On a candidate build | Open the menu in the packaged game on the affected target. Check which icon loaded. | What if the change also affected another layout? |
| On a broader schedule | Exercise other layouts, languages and install paths, including upgrades. | Which combinations are still missing? |

A path filter for changes under `Menus/` would miss a change to a shared package rule. If the dependency map is missing or a shared importer changes, widen the run. Keep required release checks independent of the selector. Record **not selected** separately from **passed**.

## Check what the selector misses

On a sample of changes, run both the proposed selection and the broader suite on the same inputs. Include changes for which the selector chose nothing. Record skipped, unavailable and [inconclusive](../terms/failure.md) runs. Investigate [intermittent failures](../flaky.md) before attributing a difference to selection.

Suppose the broader run confirms regressions on 12 changes. The selection detects a regression on 11. It caught 11 of 12 affected changes in this sample. It may have missed additional defects on those same 11 changes. Neither run establishes how many defects the entire suite missed.

Review the missed case before expanding the trial. A single missed failure to load an existing save may outweigh many minutes saved. Compare time to the first useful result, total worker time and delay until a missed problem is found.

## Implementations and limits

[Azure Pipelines Test Impact Analysis](https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops) describes fallback to all tests, periodic full runs and comparison against broader runs. Its documented managed-code scope doesn’t establish coverage of cooked assets. [Facebook’s predictive selection](https://engineering.fb.com/2018/11/21/developer-tools/predictive-test-selection/) uses historical results and discusses the effects of flaky tests. Neither approach detects a missing test.

[SEGA’s preflight rollout](../sources/unreal-fest.md#which-checks-should-run-before-submission) · [Maintaining coverage](verification-maintenance.md) · [Checks before a build](../preflight.md)
