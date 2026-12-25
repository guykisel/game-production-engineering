---
tags: [Explainer, Operations, Collaboration]
defines: [emergent work]
---

# Capacity planning for support and maintenance

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/role/operations.md)</span>

Capacity planning for project work includes the time needed for support and small fixes. Unrecorded calls about stuck test devices can account for gaps between a plan and the work completed.

A [CI](../concepts/ci.md) service can have users around the clock even if the game runs entirely offline. Overnight [cooks](../game/content-builds.md), remote teams and scheduled tests can all depend on it. **A service that needs to run at 3 a.m. and a fault that needs to wake someone at 3 a.m. are different commitments.**

Include [the help people give before a request reaches the central queue](informal-support.md). A tools engineer who resolves a project’s daily installation problems has less time to develop tools, even if the project has no open support tickets.

[Competing demands from overlapping releases](../game/release-trains.md)

[Examples of how infrastructure teams divide their time](../sources/investment.md#dividing-the-time-available)

## The request that changes while you’re answering it

“Can you help me install this package?” sounds like support. The instructions are correct. A second tester has the same problem. Both packages came from the same worker. Six more packages are going out before tomorrow’s test.

At what point do you stop walking people through installs and [coordinate a response](../practice/incident.md)? Find out who else is exposed, how soon they’ll be blocked and whether a safe alternative exists. Don’t wait for a particular ticket count if the first report suggests a serious risk.

Call work that becomes apparent as you go **emergent work**. Investigating a new failure can be valuable engineering. Repeating the same reset every morning is a candidate for [toil reduction](../concepts/toil.md).

## Make the trade-off visible

Suppose a team has 100 engineering hours next week after other commitments. In four comparable weeks, support and incidents took 18, 26, 22 and 34 hours. Someone proposes an 80-hour migration and 10 hours of small fixes. Even the quietest of those weeks wouldn’t fit.

Try a 60-hour migration milestone, keep the 10 hours for small changes and leave 30 for emerging work. That still wouldn’t cover the busiest week. Agree in advance which migration task can move and who can help the responder. Four weeks illustrate a conflict, not a staffing formula. Hours spread across four people might not give anyone an uninterrupted afternoon.

## What gets squeezed out?

An [SDK](../terms/platforms.md#sdk-and-toolchain) changes its warning format. The parser stops identifying the affected file. Builds still fail correctly, but now every developer has to search the raw log. A small parser fix and a test using the new format could save the next fifty people that search.

If only incidents and funded projects get time, where will that fix come from? Review repeat requests with the people on support. Pick one small change and check whether the next person can resolve the problem unaided.

[Plan for discovery](mandate.md) · [How on-time delivery can hide a growing problem](friction.md)

[Set a service objective](../concepts/slo.md) · [Plan coverage](../practice/cover.md) · [Recovery versus prevention](../toil.md) · [SRE sources and limits](../sources/discipline.md)
