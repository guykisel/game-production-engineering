---
tags: [Worked example, Collaboration, Operations]
---

# Unreported workflow problems

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/role/friction.md)</span>

A quiet support queue can mean a tool works well, people stopped using it or someone fixes it manually each morning.

Preparation work can reveal problems that never reach a ticket queue. For example, an artist may copy six files by hand before each preview.

## The playtest still starts on time

In this example, the only recorded measure is whether the Friday playtest starts at ten.

| Week | What the team did to start at ten |
| --- | --- |
| 1 | QA checked that all eight devices updated overnight. |
| 2 | A tester manually restarted two failed updates. |
| 3 | Two people came in early to install the [build](../game/packaging.md "One package still needs five successful installations.") on five devices. |
| 4 | They prepared all eight by hand and dropped the usual check of the previous version’s saves. |

The on-time rate is 4/4. It omits the manual installs and the missed save check.

The first missed session might come when one of those people takes a day off. Blaming the absence would miss the previous three weeks. You can learn this without waiting for a missed session or asking someone to stop helping.

## What to bring to the planning meeting

> We met the start time, but last Friday we did every install by hand and didn’t check old saves. Can we spend an hour tracing one failed overnight update before we add another test group?

Check whether the extra work came from a one-off migration, a growing device pool or a persistent fault. If the migration is over and automatic updates are working again, stop. Otherwise, pick a small change and verify it on the next scheduled update. Did the devices get the right version without help? Did the team get its save check back?

## The cost of changing the plan

Now suppose the team wants to switch Friday’s session to another platform. It might be exactly the right call. Before committing, ask which preparation carries over, what must be repeated and which checks will no longer fit. A ten-minute scheduling change can invalidate a morning of work.

Report the work that remains, not just the time already spent. If both platforms answer the design question, the difference in preparation may decide it. If only one does, it may be worth moving the session.

[Bringing evidence to leadership](../practice/raise.md) · [Troubleshooting before a ticket](../practice/before-support.md) · [Observe one real attempt](../practice/investigate.md) · [Agree on room for discovery](mandate.md) · [Work pressure](../practice/pressure.md) · [Cook on adaptation and degraded operation](https://how.complexsystems.fail/)
