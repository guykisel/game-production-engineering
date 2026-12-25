---
tags: [Worked example, Measurement]
---

# Changes in workload mix and average build time

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/mix.md)</span>

Average build time can fall while every type of build gets slower if a greater share of jobs use the faster path.

Suppose the dashboard says mean build time fell from 21 minutes to ten. The people running quick builds say theirs got slower. The people running full builds agree. All three observations can be right.

Out of 100 builds, the number taking the quick path went from 20 to 80. Hold the original proportions fixed and the new times give **0.2 × 6 + 0.8 × 26 = 22 minutes**.

Did a change safely move more work onto the quick path? Or did full builds stop finishing and drop out of the report? Those call for very different responses.

![Quick: 5 to 6 minutes. Full: 25 to 26. Increasing the quick share from 20 to 80 percent dropped the mean from 21 to 10.](figures/mix.svg)

[Check the data behind a conclusion](practice/evidence.md)

[A median that jumps from three minutes to seventeen](role/math.md)

## Background

[Goal, question, metric](concepts/measurement.md) · [When a failure rate rises](failure-rate.md)

[Game build farms](game/build-farms.md) · [Simpson’s paradox](concepts/mix.md)

## Related questions

- [How do you follow a change across tools?](trace.md)
- [What can we know before the build?](preflight.md)
- [Can a faster build leave throughput unchanged?](flow.md)

<!-- AUTHOR NOTES · Worked example · proposed, not copy
Could the dashboard be improving while every like-for-like path regresses?

- Track count, mix and comparable distributions by target, edit and cache state. Separate eligible attempts from completed survivors.
- Compare at the old mix as a diagnostic. If the change intentionally routed more work to the fast path, that shift may itself be the benefit.
- Synthetic: Before: 20 quick × 5 min and 80 full × 25 = mean 21. After: 80 quick × 6 and 20 full × 26 = mean 10. Both paths slower by one. At the old mix, after = 22.
- Push back: Do not automatically standardize away a genuine workload change. Check for missing failures or local work moved outside CI. This is invented arithmetic, not a study.
- Check: Which changes stopped reaching the full path, and did they still get the right assurance? Include cancellations and tails.

Source leads (verify before citing):
- Forsgren et al. · SPACE (2021): Multiple dimensions of developer productivity, not a single score.
  https://www.microsoft.com/en-us/research/publication/the-space-of-developer-productivity-theres-more-to-it-than-you-think/
- Jaspan · Measuring Engineering Productivity (2020): Triage: which decisions can change, and who can act?
  https://abseil.io/resources/swe-book/html/ch07.html
-->
