---
tags: [Explainer, Builds, Operations, Verification]
defines: [backout bot, automated backout, automatic revert]
---

# Automated backouts for broken builds

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/backout.md)</span>

A **backout bot** prepares or submits a change that reverses an earlier one. Identifying a likely cause and deciding whether it’s safe to undo that change require different evidence.

## A broken content build

Suppose a change renames a texture. A later change uses the new name in a second level. The next [cook](content-builds.md) reports a missing texture in the first level.

Reversing the rename might fix the first level and break the second. Updating the stale reference might be safer. Check the [contents and history](../practice/build-failure.md#check-version-control-contents-and-history) of both levels and the asset metadata. A revert that applies without a text conflict can still leave a broken game.

## From suspicion to action

| Step | Evidence or authority needed |
| --- | --- |
| Identify candidates | Compare a known good revision and the failing revision on the same target. Check for [unrelated failures](../sources/failures.md) such as a worker outage. |
| Test the hypothesis | Reproduce the same failure with the change present. Test the proposed reversal in isolation against the current branch. Check dependent content as well. |
| Propose a backout | Show the exact diff, affected targets, evidence, remaining uncertainty and what work the reversal would remove. |
| Submit it | Confirm project policy permits this action. Recheck the branch, pending fixes and existing reverts. Stop if the tested state changed. |
| Verify recovery | Confirm the affected pipeline can produce and deliver a usable build again. If it can’t, escalate rather than undoing successive changes on the same evidence. |

[Git bisect](https://git-scm.com/docs/git-bisect) can narrow the revision range when a repeatable check distinguishes good and bad states. A [flaky test](../flaky.md) or an unbuildable intermediate revision can leave the result uncertain. [Git revert](https://git-scm.com/docs/git-revert) records a reversal in history. [Perforce `p4 undo`](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_undo.html) opens files for a new submission. Neither restores published packages or [reverses a data migration](../rollback.md).

## A public implementation

Chromium’s [LUCI Bisection](https://github.com/luci/luci-go/tree/370a4cdf56270a2ae54941d31407c5206367998a/bisection) investigates compile and test failures. In the inspected revision, the [submission check](https://github.com/luci/luci-go/blob/370a4cdf56270a2ae54941d31407c5206367998a/bisection/culpritaction/revertculprit/commitrevert.go#L36-L72) requires a confirmed suspect, checks age and configuration, and excludes automatic submission for test failure analysis. The [revert workflow](https://github.com/luci/luci-go/blob/370a4cdf56270a2ae54941d31407c5206367998a/bisection/culpritaction/revertculprit/revertculprit.go#L343-L405) checks whether a timed-out request actually created a revert and whether someone else already merged one. These are code paths, not evidence of how often automation succeeds.

Before permitting submissions, evaluate proposals without changing the branch. Count incorrect reversals, missed breakages, duplicate actions and time to a usable build. Include cases where doing nothing was the correct decision.

[Taking over from a bot](../practice/takeover.md) · [Agent-assisted diagnosis](../agent-triage.md) · [Alerting](alerting.md) · [Validating checks](../validation.md)
