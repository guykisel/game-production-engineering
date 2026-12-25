---
tags: [Reference, Measurement, Verification]
defines: [build failure, correct rejection, false positive, false negative, escape, inconclusive run]
---

# Build failure, rejection and escape

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/failure.md)</span>

A red job tells you how a tool classified a run. To interpret it, ask separately **what happened to the candidate** and **whether the check worked**.

| Evidence | Description here |
| --- | --- |
| The candidate breaks a rule and the check identifies it | Correct rejection |
| The worker stops before reaching a verdict | Inconclusive run |
| A valid candidate is rejected | False positive |
| A defect within the check’s intended scope passes | False negative |
| A defect reaches a later boundary | Escape past that boundary |
| A newer request replaces this one | Superseded request |

An escape might have no corresponding check at all. A correct rejection can arrive too late to help. Track timeliness separately.

Name the stage: local, pre-submit, integration, scheduled build, release candidate, submission, deployment or production. [DORA’s change fail rate](https://dora.dev/guides/dora-metrics/) concerns deployments requiring intervention, not failed [CI](../concepts/ci.md) jobs.

[Examples of false positives in static checks](../sources/lint.md)

[Build terminology](build.md) · [Useful feedback](../game/indicators.md) · [The green retry](../flaky.md)

<!-- AUTHOR NOTES: Use examples with known ground truth. Preserve an explicit unknown category rather than guessing from exit codes. -->
