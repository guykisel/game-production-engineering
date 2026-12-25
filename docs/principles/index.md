# General principles of game production engineering

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/principles/index.md)</span>

A runbook explains how to get today’s build onto a test device. A design review asks which of those steps anyone should have to do tomorrow.

## Reviewing a workflow

Start with a task someone recently completed. Include the steps they took to avoid problems. These are design questions, not a scorecard.

| What you notice | Principle to apply | Check the tradeoff |
| --- | --- | --- |
| Every tester copies the same files. | [Remove unnecessary work before automating it.](work.md) | Does another team still need those files? |
| A new user needs a list of settings. | [Make the supported choice easy.](defaults.md) | What about a branch that needs an older tool? |
| People learn about mistakes hours later. | [Give feedback as soon as the answer is reliable.](feedback.md) | Which decisions require the finished package? |
| Someone needs to reproduce a failure just to collect evidence. | [Capture facts where they’re known.](work.md#collect-once-use-where-needed) | Who should be able to see them? |
| A script has to read messages written for people. | [Expose the operation and its results to programs.](interfaces.md) | Can a caller distinguish an incomplete check from a pass? |
| The same command produces different builds. | [Make inputs and state explicit.](../game/ci-workspaces.md) | Which differences between the two machines are intentional? |
| A failed update disables its own recovery tool. | [Keep a recovery path available.](change.md#limit-the-damage) | Can someone use it during the failure? |
| A faster job makes no difference to a playtest. | [Optimize the whole workflow.](../bottleneck.md) | What limits the number of ideas the team can try now? |
| A new build interrupts a playtest. | [Separate availability from adoption.](../game/internal-delivery.md) | Which versions need to stay together until the session ends? |
| An upgrade requires everyone to switch together. | [Make change and retirement possible.](change.md) | How long can you support both versions? |
| The tool works for its author. | [Test it as an ordinary user.](defaults.md#test-self-service) | What access or knowledge did the author take for granted? |
| Only one person can fix routine problems. | [Give others the means to act.](../practice/cover.md) | Do they have the time and authority as well as instructions? |
| A proposed fix assumes the cause. | [Check the assumption that could change the decision.](../practice/investigate.md) | What result would rule out the fix? |

## Principles, rules of thumb, models and techniques

Consider a tester who has to type the same package ID into three tools.

- **Principle:** avoid asking someone to reenter information the system already has.
- **Rule of thumb:** after one or two manual passes, automate the repeatable parts. Start sooner if it’s already cheaper. This is a [practical recommendation](../toil.md#when-to-automate), not a measured threshold.
- **Model:** a [break-even calculation](../value.md) estimates how often the task would have to recur to recover the implementation cost. The answer depends on the time saved and the cost of upkeep.
- **Technique:** open the report from the launch record with the package ID already filled in. Leave it unknown if the device never confirmed what ran.

Use the [decision worksheet](../decision.md) when two principles point to different changes. Record the outcome you expect and what would make you reconsider.
