---
tags: [Model, Systems, Measurement, Operations]
defines: [maturity matrix, capability assessment]
---

# Game production engineering maturity matrix

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/maturity.md)</span>

The matrix describes evidence for a specific capability, such as getting a change onto a console by a deadline. It does not assign a single score to a studio.

“We require approval to deploy.” Does that cover a live configuration change? Could the person changing the release workflow also change who approves it?

A useful assessment starts with a particular promise. Try **“A change on main can reach this afternoon’s console playtest”** or **“Only an authorized release can change what players see.”** Those promises need different evidence.

## How to use the matrix

Choose a target, workflow and time period. Pick the rows that matter to that promise. Ask someone doing the work and someone waiting for it to show you a recent example, including one that went wrong.

Read across a row for progressively stronger evidence. **Unknown** means you haven’t checked. **Not applicable** needs a reason. If the examples don’t fit neatly, write down what you saw. Don’t average the columns into a studio score. A fast pipeline can still give the wrong job permission to deploy.

Use the [decision worksheet](decision.md) to turn one gap into a change you can try and a result you can check.

## From change to play

| Capability | Works in one case | Repeatable in normal use | Holds up when conditions change |
| --- | --- | --- | --- |
| [Telemetry](game/assessment.md#what-telemetry-is-available) | Someone can reconstruct one job from logs. | Timings connect requests, queues, steps, retries and device launches. | A missing event or dropped request is detectable. A second person can explain a late session. |
| [Mainline builds](game/assessment.md#how-often-is-main-built) | A known revision builds on request. | The team can show which changes triggered which checks and how long results took. | A content-only change, a burst of commits or a cancelled build doesn’t leave an unnoticed gap. |
| [Commit to playtest](game/assessment.md#how-soon-can-someone-play) | One person can get a change onto a device. | The team knows the fastest and typical waits and which changes never got there. | A busy afternoon or a fallback build reveals whether the intended change reached the session on time. |
| [Workspaces and tools](game/workspaces.md) | The editor opens on a particular machine. | Someone else can set up the project and verify an edit. | A replacement worker can cook for the target without borrowing an old workspace. |
| [Pipeline usability](game/pipeline-usability.md) | A maintainer can interpret a failed job. | The usual recipient can locate the affected input or route an infrastructure failure without guessing. | A new contributor or partner can reach the evidence with normal access, even after a tool update. |
| [Build correctness](game/incremental.md) | A fresh build produces the expected asset. | An incremental build handles an edit, rename and deletion. | A tool upgrade or a warm shared cache doesn’t silently bring back the old asset. |
| [Automated tests](game/multiplayer-tests.md) | A scripted scenario passes. | A known defect fails for the expected reason and leaves evidence. | Late joins, retries and reused accounts expose which assumptions the test depends on. |
| [Capacity](game/build-farms.md) | A job runs when the farm is quiet. | The team knows which workers and devices each job can use. | A burst or unavailable kit has a measured effect on deadlines and a tested fallback. |

## From candidate to live game

| Capability | Works in one case | Repeatable in normal use | Holds up when conditions change |
| --- | --- | --- | --- |
| [Live deployment access](game/live-access.md#who-can-change-the-live-game) | An authorized person can publish a candidate. | People and jobs have scoped permissions. The release record links approval, artifact and destination. | A disallowed change is rejected in a safe test. Emergency access is exercised, expires and is reviewed. |
| [Secrets](game/live-access.md#what-happens-when-a-credential-must-change) | Someone can identify the credential a release job uses. | The team knows the owner, consumers, scope, storage and expiry. Only the intended workload gets access. | A rehearsal shows a replacement works and the old credential no longer does, including on retry. |
| [Delivery](game/player-delivery.md) | A clean install launches. | An update from a supported prior version reaches playable content. | Interrupted upgrades, limited disk space and older clients have known outcomes. |
| [Recovery](rollback.md) | A previous working version exists. | Someone can restore it and verify the result. | Recovery still works without the failed scheduler or the person who set it up. |
| [Tool maintenance](game/build-system-sdlc.md) | A maintainer can change the pipeline. | The change can be tested before affecting other teams. | A failed rollout can be contained and reversed while other teams keep working. |

The first column describes limited evidence, **not a minimum safety standard**. Don’t defer required security controls until a team reaches a particular stage.

## Across teams and over time

| Capability | Works in one case | Repeatable in normal use | Holds up when conditions change |
| --- | --- | --- | --- |
| [Onboarding](onboarding.md) | A new starter opens the project with help. | They can make and verify a small change using the documented setup. | Someone at another site can do it while the usual helper is away. |
| [Partner access](game/partners.md) | A partner delivers a usable asset. | The partner can verify changes with access limited to the work agreed. | The team can change or end access and check what happens to scheduled deliveries. |
| [Dependencies](game/offline-builds.md) | Today’s build resolves the packages it needs. | A fresh machine can restore the inputs for a supported release. | A rehearsal with an unavailable upstream identifies which release steps can still run. |
| [Operating burden](hidden-work.md) | Someone can describe the work behind one delivery. | The team samples manual recovery and help across successful and failed requests. | The team detects rising effort or lost checks despite stable delivery rates and verifies whether a change reduces the burden. |
| [Cost attribution](cost-transfer.md) | Someone can explain last month’s farm bill. | The team can estimate cost per usable result by workflow, including retries. | A cost-cutting trial also checks for displaced labor and missed sessions. |
| [Agent-assisted changes](agent-feedback.md) | An agent proposes a patch and reports a passing check. | A reviewer can reproduce the check and tell what the agent couldn’t verify. | A deliberately incomplete test exposes whether review catches a plausible but wrong fix. |

## Pick an improvement

Suppose a team builds every commit for PC. Console builds run at noon. A 12:05 change routinely misses the 2 p.m. session, even though the fastest console build takes eight minutes. The team can already show this from the schedule and launch records.

Would tracing every compiler invocation help? Try an on-demand console candidate for late changes first. Check whether more intended changes make the session and whether the extra jobs displace release work. If noon is a deliberate content freeze, ask who can approve an exception before touching the schedule.

For each selected row, keep a short **private** note:

```text
Workflow, target, review period and promise:
What we can show / what we haven’t tested:
Evidence (ordinary case and exception):
Consequence of the gap:
Next change, or why we’re stopping here:
Who will check the result, when, and what would change our minds:
```

A manual check before an occasional playtest may be enough. A live event that can change purchase eligibility deserves a different conversation. Revisit the assessment when the risk, workload or release process changes.

[Where this model comes from and its limits](sources/maturity.md) · [Break-even analysis for engineering time](value.md)
