---
tags: [Worked example, Capacity, Delivery, AI]
---

# Change volume and verification capacity

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/delivery.md)</span>

More submitted edits can increase the verification backlog without increasing the number of playable changes. One change can trigger several jobs or retries.

## Pipeline throughput in one hour

Suppose a team sends six jobs an hour to a test pool that can finish six. With AI assistance, the team submits twelve. Each row below starts with no unfinished work. Assume the jobs arrive in time to keep the test machines busy. Each job needs the same amount of machine time.

![Six submitted and six finished. Twelve submitted and six finished. With more test capacity, twelve submitted and ten finished.](figures/throughput.svg)

Doubling submissions alone produced **no extra test results**. Expanding the test pool produced four more. Two jobs still need a result.

## What happens over a shift?

Continue the third row for four hours: twelve jobs arrive each hour and ten finish. While those rates hold, two more jobs are waiting or running at the end of each hour.

![Hourly totals rise from zero to 48 jobs submitted and 40 finished. The gap grows by two jobs each hour.](figures/job-flow.svg)

Read the chart in two directions. Along the finished line, the increase each hour gives [throughput](flow.md#try-different-stage-times). At a particular hour, the **vertical gap** between the lines counts unfinished jobs. At hour four that’s eight, including jobs still running. These are hourly snapshots, not exact arrival times.

Traffic engineers draw similar [cumulative input and output diagrams](sources/capacity.md#diagrams-for-pipeline-throughput) for vehicles entering and leaving a queue. Here we start empty and assume no cancellations. If a newer build replaces an old one, account for the cancelled job separately so it doesn’t look like unfinished work or a completed test.

If two submissions each hour are redundant retries, removing them stops the backlog growing. It doesn’t clear the existing backlog. If all twelve represent useful experiments, dropping two would mean giving something up.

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
