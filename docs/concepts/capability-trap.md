---
tags: [Model, Operations, Collaboration, Economics]
defines: [capability trap, Ops death spiral, shadow work]
---

# Capability traps and the Ops death spiral

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/capability-trap.md)</span>

A **capability trap** can develop when pressure to deliver today displaces the work that would make tomorrow’s delivery easier. The resulting extra work increases the pressure to postpone improvements again.

[John Cutler’s account of the Ops death spiral](https://cutle.fish/blog/learned-helplessness-and-the-ops-death-spiral/) adds a management problem. If people keep services running by fitting maintenance around recorded commitments, the plan can appear to work. The next plan can fill the same hours all over again.

## How a workaround creates another support obligation

Suppose a shared installer sometimes selects the wrong package. The delivery team wants to expose the installed package ID and compare it with the request. Each time a playtest is at risk, they postpone that work and help someone install by hand.

1. A project engineer writes a small installer to get through a milestone. The immediate queue shrinks.
2. Two projects copy it and change how it selects a branch. The shared service team sees fewer requests and moves the original improvement down the list.
3. A device update changes the installation procedure. Three local versions now need attention. The delivery team helps all three projects recover.
4. The team misses another commitment. To make delivery more predictable, managers ask for a more detailed schedule. Nobody removes work to make room for maintaining the installers.

At the next milestone the team has less time to fix the original problem. Each local decision made sense under deadline pressure. Together they increased the number of things that could break.

## Two explanations for a missed commitment

A manager sees a small change take three weeks and suspects poor estimation. An engineer sees three weeks of urgent requests and concludes there’s no point proposing another improvement. Each can find evidence for their view in the other’s response.

Reconstruct one postponed change. How much time went into the change itself? When was it ready to proceed? What displaced it, who benefited and where was that work recorded? Include [support outside the central queue](../role/informal-support.md). If the work took three uninterrupted weeks because the implementation was harder than expected, revisit the estimate. If a two-hour fix kept losing its place to the same recovery, revisit the allocation.

## Test a way out

Agree on one [bounded investigation](../role/mandate.md) and say which planned item will move to accommodate it. Try the package comparison on one project. Check whether the next mismatches are resolved without manual lookups, whether anyone still needs a local installer and what maintaining the comparison costs.

Measure the transition too. Running old and new paths together may initially increase support work. Agree when to review the result and what would justify retiring an old path. Keep a local installer if it serves a distinct need more cheaply. A short-lived migration spike alone doesn’t establish a reinforcing cycle.

[Capacity for support](../role/operations.md) · [Team Topologies](team-topologies.md) · [Research and practitioner accounts](../sources/tools.md#operations-overload-and-capability-traps)
