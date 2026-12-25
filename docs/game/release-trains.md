---
tags: [Worked example, Delivery, Operations, Collaboration]
defines: [release train]
---

# Release trains and overlapping game updates

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/release-trains.md)</span>

A **release train** is a recurring opportunity to ship. Work that misses the cutoff normally waits for a later departure. The time between departures tells you little about how long each update took to prepare.

## Three updates on the same afternoon

Suppose a studio patches every other Tuesday. Today’s patch is rolling out, the next one is in test and a seasonal update is still in development. QA finds that players who earned a reward yesterday can claim it again after installing today’s patch.

| Decision | Evidence needed |
| --- | --- |
| Should the rollout continue? | Which accounts and versions are affected? Can the team suspend claims safely? Who can authorize that? |
| Can a fix wait for the next train? | Compare the harm during the wait with the risk of an expedited change. Include any temporary protection. |
| What should QA test? | Try an account with a previous claim, a fresh account and a retry after an interrupted claim. Check the resulting inventory. |
| What about the seasonal update? | Check whether it uses the same claim logic. Verify the fix on each affected development line. |

If the reward has already been spent, [rolling back the client](../release.md) may leave the account unchanged. Repairing existing records and preventing new duplicate claims are separate decisions.

## Who can make the cutoff?

Work backwards from the last time a candidate can enter the next stage. Suppose the platform upload has to start by noon. Packaging takes 30 minutes, verification takes 60 and the team wants 30 minutes in reserve. With those stages in sequence and no queue, the fix needs to be ready by **10 a.m.** A 10:15 start uses half the reserve. If an older candidate still occupies the only kit, include that wait too.

Recalculate when a translation, platform review or backend change is required. A change to a number and a change to its translated description can have different cutoffs for the same patch.

## Keep the next release visible

Generate a schedule from the release plan and build records. Show the target audience, candidate ID, last verified state, next cutoff and person responsible for the next decision. Flag a missing candidate even when no job has failed. Keep the decision to accept a late change separate from the job that packages it.

After an emergency fix, check what happened to the work it displaced. Did the next candidate lose its test slot? Is the same person responsible for both releases? Use that overlap when [planning support capacity](../role/operations.md).

[Capacity for repeat attempts](release-capacity.md) · [Riot’s approach to seasonal features on one branch](../sources/unreal-fest.md#how-does-riot-support-several-games-and-releases)

[Destiny 2 and Call of Duty release planning](../sources/live-games.md#how-many-releases-are-in-progress) · [Internal delivery](internal-delivery.md) · [Platform and region differences](releases.md) · [Alert deadlines](alerting.md)
