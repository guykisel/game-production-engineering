# Who checks the validator?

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

## Related questions

- [Can this icon ship on the target?](rule.md)
- [Did the pipeline improve, or did the workload change?](mix.md)
- [When should an agent’s advice become a rule?](automation.md)
