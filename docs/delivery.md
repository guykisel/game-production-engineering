---
tags: [Worked example, Capacity, Delivery, AI]
---

# Change volume and verification capacity

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/delivery.md)</span>

More submitted edits can increase the verification backlog without increasing the number of playable changes. One change can trigger several jobs or retries.

For example, an agent helps a team submit twelve verification jobs an hour to a pool that finishes ten. While those rates hold, two more jobs are waiting or running at the end of each hour.

If two submissions are redundant retries, removing them stops the backlog growing at those average rates. It doesn’t clear the existing backlog. If all twelve represent useful experiments, dropping two would mean giving something up.

Follow a sample of changes through to the playable version. Count attempts separately from the changes they verify.

## Background

[No Silver Bullet](concepts/no-silver-bullet.md) · [Moving the bottleneck](bottleneck.md)

[Integrating game changes](game/integration.md) · [Game build farms](game/build-farms.md) · [Little’s law](concepts/little.md)

## Related questions

- [When does saving thirty minutes buy two hours of earlier feedback?](agent-impact.md)
- [AI wrote the fix. How does it know it worked?](agent-feedback.md)
- [Can a faster build leave throughput unchanged?](flow.md)
- [When should we stop optimizing?](margin.md)

**Source trail:** [Did the agent solve the task, or pass the test?](sources/agents.md)

<!-- AUTHOR NOTES · Synthesis · proposed, not copy
What changes when the cost of drafting falls?

- Separate attempts, integrated work, verified artifacts, experiments, releases and player value. More arrivals may saturate a fixed stage or enable more ambitious work.
- Track scope and first-pass quality as rival explanations. Recompute demand per verified result when retries change. Build capacity can stay idle while review is limiting.
- Synthetic: Ten jobs/hour capacity facing twelve arrivals/hour grows a backlog by two/hour while conditions hold, absent diversion. If two redundant retries disappear, the arithmetic changes.
- Push back: Tool adoption is not submission rate. Outcomes may improve through quality at flat counts. No general ranking of game versus other tooling follows from one company.
- Check: Which steps got busier? Who changed behavior? Which output did the study actually measure, and what would count as valuable here?
- Figure idea: Separate count series, not a funnel that implies every commit maps to a release.

Source leads (verify before citing):
- Anthropic · Redesigning source control (Oct 2026): First-party infrastructure change at exceptional scale. No causal AI estimate.
  https://www.anthropic.com/research/redesigning-source-control
- Demirer et al. · Writing Code vs. Shipping Code (Sept 2026 PDF): Matched observational estimates; repository releases are not verified game changes.
  https://www.mertdemirer.com/Papers/Demirer_Writing_vs_shipping_code.pdf
- METR · Follow-up and caveats (Feb 2026): Who participates and overlapping agent work complicate comparisons.
  https://metr.org/blog/2026-02-24-uplift-update/
-->
