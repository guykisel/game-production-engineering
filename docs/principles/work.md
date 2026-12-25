---
tags: [Explainer, Operations, Collaboration]
---

# Removing repetitive work

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/principles/work.md)</span>

Find out why a step exists before making it faster. A script that copies the same files for every tester may be useful this afternoon. If the installer should already include those files, fix the installer too.

## One missing folder

Suppose QA copies a folder after every install. Compare an install with and without it on a test device. Check the task that originally needed the folder, not just whether the game starts.

| What the comparison shows | What to change |
| --- | --- |
| Only a retired test used it. | Confirm there are no other consumers, then remove the step and the instructions. |
| Every install needs it. | Include it in the package. Verify the contents on a fresh device where yesterday’s copy can’t hide the omission. |
| Only one test suite needs it. | Have that suite prepare its own inputs. Avoid adding a download to every install. |
| A package fix will take a week. | Automate the copy if it will save work now. Give the workaround an owner and a removal condition. |

After the package fix, try the next install **without** the workaround. Leaving both in place can hide a regression or overwrite the files you wanted to test.

## Collect once, use where needed

For a [stale content report](../game/stale-content.md#copy-into-a-handoff), separate what each source knows:

| Source | What it can supply |
| --- | --- |
| Build job | Input revision, target, tool versions and package inventory |
| Install request | Intended package and destination |
| Running game | Package actually launched and content mounted at the time |
| Person reporting the problem | What they expected to see and what looked wrong |

Capture facts that will disappear. Link to durable records by [stable identifiers](../trace.md) rather than pasting entire logs into a ticket. Check that the recipient can open those links with their own access. If a record is restricted, provide an approved summary rather than widening access automatically.

**Test the report:** request one package and launch another in a test environment. Can a colleague spot the mismatch without asking the reporter to repeat the session? Now omit the launch record. The report should show an unknown version rather than filling in the requested one.

## Choosing what to automate

Count [repetitions across the team](../toil.md#when-to-automate), including work before anyone opens a ticket. A small change to the report may be worthwhile on the first occurrence if the alternative is reconstructing a lost session. Automatic recovery is a separate decision. A tool can collect a mismatch without permission to reinstall anything.

[Google SRE on the evolution of automation](https://sre.google/sre-book/automation-at-google/) traces the move from manual actions to systems that handle routine maintenance themselves. It also describes automation spreading mistakes. The examples concern service infrastructure, not a universal point at which to automate.

[Sources on supported workflows](../sources/tools.md#supported-workflows-and-automation) · [General principles](index.md) · [Work transferred to other teams](../cost-transfer.md) · [Taking over when automation fails](../practice/takeover.md)
