---
tags: [Worked example, Collaboration, Operations]
---

# Why look for problems nobody has reported?

> [!WARNING]
> **Generated draft · needs rewrite**

**Ask what people do to keep the work moving.** A quiet support queue can mean the tool works well, people gave up on it or someone quietly fixes it every morning.

Ask the people preparing a playtest: **“What do you do before everyone else gets here?”**

![Help me help you. An artist says the preview works fine. Asked to show how, they start by copying six files by hand every time.](../figures/help.svg)

## The playtest still starts on time

Suppose a team records whether its Friday playtest starts at ten. Here’s what a month of successful sessions might look like.

| Week | What the team did to start at ten |
| --- | --- |
| 1 | QA checked that all eight devices updated overnight. |
| 2 | A tester manually restarted two failed updates. |
| 3 | Two people came in early to install the build on five devices. |
| 4 | They prepared all eight by hand and dropped the usual check of the previous version’s saves. |

Four sessions, four on-time starts. Which week would you have wanted to hear about first?

The first missed session might come when one of those people takes a day off. Blaming the absence would miss the previous three weeks. You can learn this without waiting for a missed session or asking someone to stop helping.

## What to bring to the planning meeting

> We met the start time, but last Friday we did every install by hand and didn’t check old saves. Can we spend an hour tracing one failed overnight update before we add another test group?

Check whether the extra work came from a one-off migration, a growing device pool or a persistent fault. If the migration is over and automatic updates are working again, stop. Otherwise, pick a small change and verify it on the next scheduled update. Did the devices get the right version without help? Did the team get its save check back?

## The cost of changing the plan

Now suppose the team wants to switch Friday’s session to another platform. It might be exactly the right call. Before committing, ask which preparation carries over, what must be repeated and which checks will no longer fit. A ten-minute scheduling change can invalidate a morning of work.

Report the work that remains, not just the time already spent. If both platforms answer the design question, the difference in preparation may decide it. If only one does, it may be worth moving the session.

[Observe one real attempt](../practice/investigate.md) · [Agree on room for discovery](mandate.md) · [Work pressure](../practice/pressure.md) · [Cook on adaptation and degraded operation](https://how.complexsystems.fail/)
