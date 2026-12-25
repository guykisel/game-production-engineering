---
tags: [Worked example, Verification]
---

# Validation of automated checks

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/validation.md)</span>

Before a check blocks submissions, measure which defects it detects and which valid changes it rejects.

Try a new validator without blocking anyone. Suppose you check 1,000 changes and later establish that ten contain the defect. The validator caught nine of those and flagged ten clean changes.

It found **90% of the defects**, yet **only nine of its nineteen warnings were right**. A blocking rule would have stopped more clean changes than faulty ones.

Review the false alarms with the people who would have been blocked. You might find a narrower rule worth enforcing and a broader one worth keeping as advice.

[Check whether a passing test still exercises the intended behavior](game/verification-maintenance.md)

## Background

[Rejections and escapes](terms/failure.md) · [Measuring a build farm](game/indicators.md)

[Integrating game changes](game/integration.md) · [Precision and recall](concepts/precision.md)

## Related questions

- [Can this icon ship on the target?](rule.md)
- [Did the pipeline improve, or did the workload change?](mix.md)
- [When should an agent’s advice become a rule?](automation.md)

**Source trail:** [Did the agent solve the task, or pass the test?](sources/agents.md)

<!-- AUTHOR NOTES · Practice · proposed, not copy
What evidence would justify moving from advice to a blocking gate?

- Discover on older failures, freeze, replay later passes and failures with only then-available facts. Include overrides, novel defects, unseen targets and unknowns.
- Shadow against full outcomes. Track true catches, false blocks, misses and deferrals individually. Compare burden on clean paths and repair cost. Preserve a removal rule.
- Synthetic: Out of 1,000 candidates suppose 10 would fail. A rule catches 9 and falsely flags 10 clean changes. Even with 90% recall, only 9 of 19 flags are correct.
- Push back: Historical replay reflects earlier gates and cannot measure changed behavior or queue relief. A technically correct warning may not merit blocking.
- Check: What is the consequence of rejecting one valid edit? How will disputes be reviewed? When will a native check supersede the rule?
- Figure idea: A small counts table with flags and actual outcomes. No accuracy headline.

Source leads (verify before citing):
- Sadowski et al. · Tricorder (ICSE 2015, abstract): Integration and evaluation of analyzers in actual developer workflows.
  https://research.google/pubs/tricorder-building-a-program-analysis-ecosystem/
- Sadowski · Static Analysis (2020): Review advice vs gates, actionability and effective false positives.
  https://abseil.io/resources/swe-book/html/ch20.html
- SRE Workbook · Canarying Releases (2018): Limited exposure and evaluation before a broader rollout.
  https://sre.google/workbook/canarying-releases/
-->
