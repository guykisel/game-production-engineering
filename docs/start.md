# Frequently asked questions

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/start.md)</span>

These links group common questions by the work involved. The [glossary](glossary.md) lists terms alphabetically.

## What is a build?

If someone asks you to try a [build](working/builds.md#which-build-should-i-use "Here you need a playable version for your device and session."), they usually mean a version of the game you can run. “[The build passed](terms/build.md#which-build-was-that "Here a job reported success. It might never have produced a playable game.")” may only mean a job finished its checks. Ask for the link to install it, which device it’s for and how to confirm the version after launch. [Other meanings of build](terms/build.md) · [Choosing a version](working/builds.md)

## Why does it work in the editor but not in the game?

The [editor](terms/engine.md) can use files and tools that aren’t installed with the game. A [library](terms/libraries.md) might be missing, a [reference](terms/assets.md) might point to the wrong sound, or the [package](game/packaging.md) might omit the level. Start with the first difference you can observe: does the game launch, does the level load and which part looks or sounds wrong?

## I need a working version of the game

| Reader’s situation | Entry point |
| --- | --- |
| Which build should I use? | [Choose a version for the task](working/builds.md) |
| My changes are missing. | [Check which version ran and how to recognize the change](working/builds.md#is-my-change-in-the-build) |
| A check failed. Do I need to fix something? | [Interpret the result before redoing the work](working/blocked.md) |
| My playtest is delayed. | [Decide whether to wait, switch versions or reschedule](working/blocked.md#when-to-reschedule-a-playtest) |
| We need a demo build for marketing. | [Confirm what can be shown and shared](working/builds.md#marketing-capture-demo-builds-and-press-builds) |
| We keep finding workarounds. | [Ask for a workflow improvement](working/blocked.md#asking-for-a-workflow-improvement) |
| A line changed after translation. | [Find affected recordings and reviews](working/planning.md) |
| The patch is delayed. What can we tell players? | [Check release notes and known issues](working/release-notes.md) |

## Perforce and shared files

| Reader’s situation | Entry point |
| --- | --- |
| I can see a changelist in P4V. Can I try the change? | [Check whether the file is pending, shelved or submitted](terms/p4-shelves.md) |
| Perforce says I’m up to date but a file is missing. | [Check the mapping](terms/p4-paths.md), then [compare the sync record with the disk](terms/p4-sync.md) |
| Why can’t I check out this asset? | [Distinguish exclusive editing from a submission lock](terms/p4-types.md) |
| We submitted a fix. Why isn’t it in the release? | [Check the destination stream and imports](terms/p4-streams.md) |
| Why didn’t the submission start a build? | [Follow the trigger and the job request](terms/automation.md) |

## People are waiting

| Reader’s situation | Entry point |
| --- | --- |
| The test passed, but the report names an older build. | [Match the result to the installed package and attempt](game/test-reports.md) |
| The report says 100% passed. Was every device tested? | [Compare required checks with completed attempts](game/test-reports.md#three-pass-rates-for-one-candidate) |
| A required test never ran. | [Check selection, execution and coverage](game/verification-maintenance.md) |
| Short builds keep delaying a longer job. | [Compare scheduling policies](game/farm-scheduling.md) |
| A fix might miss the next patch. | [Work backwards from the release cutoff](game/release-trains.md) |
| Everyone uses the tool. Is it helping? | [Compare task results with user feedback](practice/tool-fit.md) |
| Someone wants me to make an urgent release change. | [Verify the request](game/trusted-requests.md) |
| Users keep reporting problems before we notice. | [Check the alert path and the last useful warning time](game/alerting.md) |
| Something broke. Everyone’s upset. | [Coordinate the response and send a first update](practice/incident.md) |
| Why does every project have its own workaround? | [Trace informal support and local tools](role/informal-support.md) |
| People lose hours before asking for help. | [Find slow self-service fixes and abandoned work](practice/before-support.md) |
| The build failed and I can’t understand the error message. | [Trace the diagnostic back to the source](game/pipeline-usability.md) |
| We hit every deadline. Why are we spending more time on support? | [Look for work missing from the dashboard](hidden-work.md) |
| Why did my build fail? | [Compare the expected output with what the next step requested](practice/build-failure.md) |
| The build passed but the game crashes on launch. | [Check whether the job tested the installer](role/index.md#example-successful-package-launch-failure) |
| The crash report shows addresses instead of function names. | [Check symbols for the exact library](game/crash-symbols.md) |
| Why is my build waiting when machines are idle? | [Check which workers can run it](game/build-farms.md) |
| The console shows the wrong texture. | [Compare the installed version with the editor](game/stale-content.md) |
| A test failed, then passed without a code change. | [Compare the two attempts](flaky.md) |
| The dashboard is green but QA is stuck. | [Follow one change across the handoffs](game/distributed-dependencies.md) |
| I can describe the symptom but don’t know what to check. | [Start with the symptom](cases.md#what-can-i-check-first) |
| We restored service. What now? | [Check what’s still broken and learn from the incident](practice/after.md) |
| I’m the person everyone interrupts. Why am I so stressed? | [Look at demands, control and cover](practice/pressure.md) |
| I’d like to take a vacation without being on call. | [Rehearse the handoff](practice/cover.md) |

## I’m trying to understand a problem

| Reader’s situation | Entry point |
| --- | --- |
| Something feels wrong but I don’t know where to look. | [Walk through one real attempt](practice/investigate.md) |
| We’re using the same word to mean different things. | [Find a term](terms/index.md#find-a-term) |
| I’m stuck trying to make a particular solution work. | [Recover the original question](concepts/xy-problem.md) |
| We prepared for a failure that never happened. | [Show what protection we gained](concepts/preparedness.md) |
| We keep coming back to the same fix. | [Look for a familiar solution crowding out alternatives](concepts/traps.md) |
| I have a pile of data. Where do I start? | [Work out what one row means](practice/evidence.md#i-have-a-table-of-results) |
| How do I know I have the right data? | [Find an event the report can’t see](practice/evidence.md#is-this-the-right-data) |
| I think I know what happened. What did I miss? | [Try to overturn the conclusion](practice/evidence.md#what-could-change-my-mind) |
| I want to understand the mechanism. | [Look up a concept or model](concepts/index.md) |
| Has someone else run into this? | [Read the source trails](sources/index.md) |

## I need to do something about it

| Reader’s situation | Entry point |
| --- | --- |
| How do I get management to take a recurring problem seriously? | [Bring a decision and test the assumptions on both sides](practice/raise.md) |
| The bot stopped. Is it safe to retry? | [Check what finished and what can still happen](practice/takeover.md) |
| I found a problem. Who needs to hear about it? | [Identify the people affected and the decision owner](practice/stakeholders.md) |
| I know who to ask. How do I explain it? | [Try a concrete message for that conversation](practice/talk.md) |
| We’ve spent the whole meeting on one small detail. | [Check which decision the detail changes](concepts/traps.md#where-did-the-meeting-go) |
| Is the data enough to make the call? | [Separate evidence from a judgment about risk](practice/evidence.md#is-data-enough) |
| Our R&D project is going to real players. Are we ready? | [Rehearse the first release and the next one](practice/launch.md) |
| We can make more versions with AI. Can we test them all? | [Work out what fits before the playtest](ai-workflow.md#one-change-or-three-experiments) |
| What changes when more people use AI? | [Follow one design change through testing, support and maintenance](ai-workflow.md) |
| Our agents write code faster. Does it change when we can play? | [Check what happened to the next playtest](agent-impact.md) |
| When should I automate a manual task? | [Check why the step exists](principles/work.md) · [Count repeats across the team](toil.md#when-to-automate) |
| Should the build stop at the first error? | [Separate dependent checks from independent errors](principles/feedback.md) |
| A tool works in the editor. How can we run it unattended? | [Specify inputs, results and failure behavior](principles/interfaces.md) |
| How much should we invest in production engineering? | [Compare alternatives against the same commitment](working/investment.md) |
| How many tools or build engineers do we need? | [Compare staffing benchmarks and studio examples](sources/investment.md) |
| Can we use continuous delivery without releasing every change to players? | [Follow a change from integration to a playtest](game/internal-delivery.md) |
| The build is automated. Why does it still need someone to look after it? | [See what changes after the first successful build](service-behind.md) |
| We keep meeting deadlines, but it’s taking more effort. | [Look at the work behind the result](role/friction.md) |
| I want to know where we stand. | [Assess one production capability](maturity.md) |
| I need to choose what to improve next. | [Compare options and record a decision](decision.md) |
| I have to make the case for engineering time. | [Find the break-even point](value.md) |
| The fix worked here. Will it help another project? | [Describe the differences that matter](terms/index.md) |

## I need to explain the job

- [What does a game production engineer do?](role/index.md)
- [I’m writing a job description. Which skills matter?](role/hiring.md)
- [How much room should we leave for investigation?](role/mandate.md)
- [Support keeps interrupting projects. How do I plan for both?](role/operations.md)
- [I need to raise the alarm. Is it my call to act?](role/authority.md)

Missing your situation? [Suggest a question](https://github.com/guykisel/game-production-engineering/issues/new) using a public or invented example. Don’t paste a real incident report.
