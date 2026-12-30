---
tags: [Worked example, Verification, Delivery]
---

# Missing test results after a retry

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/test-reports.md)</span>

Before clearing a release candidate, match the required [test cases](../terms/tests.md "One save-loading case can require separate results for desktop and handheld.") to the results for each installed [package](../terms/package.md#on-a-player-device "Match the output installed for this attempt, not just the proposed release number.") and device. If a required result is missing, keep that check open. A passing [report](../terms/report.md "A dashboard can combine records that came from different devices or builds.") from another package cannot close it.

## A handheld save fails to load

Suppose a game update must load a save from the previous release on desktop and handheld. The release plan pairs each target with a specific package for candidate 42. Both tests must reach the saved checkpoint and show the earned item. [Starting a new game](verification-maintenance.md) wouldn’t count.

| Record | What it establishes |
| --- | --- |
| Desktop, candidate 42, attempt 1: passed | The desktop case passed. |
| Handheld, candidate 42, attempt 1: failed | Keep the failure and the save used to reproduce it. |
| Handheld, candidate 42, attempt 2: scheduled | The team requested another run. There’s no result yet. |
| Handheld, candidate 41, attempt 2: passed, delivered twice | Neither copy describes candidate 42. |

A dashboard that keeps the last result received for each device can show two passes. The handheld failure still needs investigation. Before spending another [test kit reservation](console-lab.md), check whether the retry started, which package ran and whether its original report survived.

## Three pass rates for one candidate

Take a different run of the [two-device upgrade plan](../concepts/coverage.md#two-devices-and-two-saves "Two save formats on two devices make four required checks."). Both desktop upgrades pass. The newer handheld save fails, then passes on retry. Nobody runs the older handheld save.

| Question | Result |
| --- | --- |
| How many completed attempts passed? | 3 of 4 (75%) |
| How many checks with a result passed on their last attempt? | 3 of 3 (100%) |
| How many required checks have a passing last attempt? | 3 of 4 (75%) |

The two 75% figures agree by accident. Run the missing case and suppose it passes. Now four of five attempts passed, and four of four required checks have a passing last attempt.

A useful handoff before that last run: “Both desktop upgrades passed. The newer handheld save passed on retry. The older handheld save is untested.” Run the missing case and [investigate the first failure](../flaky.md "The retry may have changed the state that triggered the failure.") separately. Whether a passing retry is acceptable depends on the release policy.

## Find where the result went missing

1. **Plan.** Start with the [selected cases](test-selection.md), target packages, device requirements and save versions. A list built from received reports leaves out a worker that never reported.
2. **Execution.** Match the scheduled work to the worker and the installed version. A **shard** is one part of a divided test run. A replacement worker can start the same shard. Record each execution separately.
3. **Collection.** Compare the worker’s original result with the uploaded file. Check the destination before rerunning. Two jobs writing `results.xml` to one shared path can overwrite each other even if they run one at a time.
4. **Display.** If both files arrived, check the imported case names, statuses and platform labels. A report viewer can combine cases that the release plan keeps separate. Check the [report format and job status](../sources/test-reports.md) independently.

If the original result is intact and belongs to the right execution, repair the upload or import. If evidence is gone, repeat the affected check under a new attempt ID. Preserve the earlier failure either way. A [passing retry](../flaky.md) can change what you investigate without proving the original failure harmless.

## Check the collector before trusting it

Send a duplicate copy, reverse the order of delivery and substitute an older package. None should turn missing evidence into a pass. If two reports claim the same execution but disagree on the result, keep both for investigation. Don’t let the upload order decide which one to believe.

[Worked delivery orders and tool references](../sources/test-reports.md) · [Validating a check before it blocks changes](../validation.md)
