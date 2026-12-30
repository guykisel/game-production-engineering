---
tags: [Worked example, Builds, Playtesting, Delivery]
---

# Choosing a build and checking your changes

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/working/builds.md)</span>

Use the [build](../terms/build.md#which-build-was-that "Look for the installable version selected for your session, not just a green job.") recommended for your task, device and audience. If the list only shows numbers, ask the person organizing the session for a link to the version they tested and a way to recognize it after launch.

## Which build should I use?

Suppose the launcher offers three versions:

| Label | What you know | What you still need to check |
| --- | --- | --- |
| Latest: 54 | It’s the newest entry. | Did anyone try it on your device? |
| Verified: 53 | It passed the listed checks. | Did they include the language, level and hardware you need? |
| Playtest: 52 | The organizer selected it for the group. | Is that still the plan? Can everyone join the same session? |

Studios use these labels differently. For a scheduled multiplayer session, stick with the agreed version unless the organizer changes it for the group. For a bug report, keep the version that showed the problem. Installing a newer one may erase useful evidence.

## Is my change in the build?

An animator submits a shorter landing animation at 10:05. [Build 54](../terms/revisions.md "The job can finish after your edit but have read an earlier revision.") finishes at 10:20. It may have started with the files available at 10:00. The finish time alone can’t answer the question.

1. **Find the change.** Use the link or description from the submission. Check the build’s list of included changes if you can see it. If you can’t, ask which playable version first included the edit.
2. **Check what opened.** Compare the version shown in the running game with the one requested. A launcher selection doesn’t prove which game or [additional content](../game/stale-content.md) loaded.
3. **Try the right situation.** The change might affect a heavy landing but not a short hop. Check the character and move the animator intended.

If the animation still looks wrong, send the observation rather than guessing which step failed:

> My changes are missing from the heavy landing on the training level. The editor shows the shorter animation. The console says 54. I can’t see which animation files it loaded. Could you confirm whether this is the right version for today’s review?

A team that answers this often can [link the edit to the playable version](../trace.md) and show the loaded version in the game’s report. Leave unknowns visible.

If the change is still in review, ask for its review build. In [Perforce P4V](../terms/p4-shelves.md), a shelf can be available to reviewers without appearing in the regular team build.

## Marketing capture, demo builds and press builds

A build approved for internal review may expose unfinished levels, debug menus or unreleased text. Before recording footage or sending a press build, confirm the approved version, audience, permitted scenes and sharing instructions with the person responsible for the release. Permission to capture one scene doesn’t imply permission to distribute the game.

For a supervised demo, try starting from the intended checkpoint on the actual machine. For a build someone takes home, [rehearse installation and first login](../practice/launch.md) without a developer setting it up.

[When the build fails](blocked.md) · [Playtest readiness](../playtest.md) · [How a change reaches QA](../game/internal-delivery.md)
