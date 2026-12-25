---
tags: [Worked example, AI, Measurement, Playtesting]
---

# Coding time and time to playtest

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/agent-impact.md)</span>

Faster coding can bring a change forward to an earlier playtest. If both versions meet the same cutoff, the team saves preparation time but receives player feedback at the same time.

If the team uses the time to try more alternatives, check [how many versions the team can playtest](ai-workflow.md).

## Same improvement, three outcomes

Suppose an agent cuts the time to prepare a change from 40 minutes to 10. Review, build and installation take another 30 minutes in sequence. The team runs a playtest at 2 p.m. and another at 4 p.m. A candidate has to be installed by the start.

| Work starts | Previously ready | Now ready | First chance to observe play |
| --- | --- | --- | --- |
| 12:00 | 1:10 | 12:40 | 2 p.m. either way |
| 1:00 | 2:10 | 1:40 | 2 p.m. instead of 4 p.m. |
| 1:30 | 2:40 | 2:10 | 4 p.m. either way |

The same thirty minutes can buy two hours of earlier feedback or none. Getting the patch ready sooner can still free a person to do something else. Measure that separately from elapsed time: an unattended agent running for thirty fewer minutes doesn’t necessarily save thirty minutes of human work.

## What would change your investment decision?

| Proposed change | Look for this result | Check for this cost |
| --- | --- | --- |
| Better agent instructions, skills or harness | More changes pass the relevant checks on the first try. | Did the checks still cover the target and failure mode? |
| AI code review | Less time to an accepted, correct change. | Did sorting comments or repairing missed defects consume the saving? |
| Remote agent environments | More useful work can proceed without tying up a developer’s machine. | Did parallel jobs [lengthen the queue](delivery.md) for everyone sharing the farm? |
| Give the agent a way to run the game | Earlier evidence that the player can actually see the change. | Is the [test environment representative](agent-feedback.md) enough to answer the question? |

Follow comparable changes from request to the first useful answer. Keep abandoned changes, rework and missed sessions in view. Ask the people doing the work whether it became less frustrating, too. That’s a valid benefit even if the session didn’t move.

If a change can be tried immediately in the editor, the schedule above is the wrong model. If the new tools eliminate a round trip through the [build farm](game/build-farms.md), timing the coding step alone may **understate** their value.

[What the studies measured](sources/agents.md) · [Critical path](concepts/critical-path.md) · [Choose what to improve](decision.md)
