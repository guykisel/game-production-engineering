---
tags: [Worked example, Delivery, Measurement]
---

# Staged rollouts and A/B tests

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/rollout.md)</span>

A staged rollout limits exposure to a change. An A/B test compares outcomes between groups. A rollout need not include a valid comparison group.

A staged rollout limits exposure. An A/B test compares treatments to learn their effects. A blue-green deployment switches traffic between environments. Each can change what runs, but they answer different questions.

[Apple’s phased release](https://developer.apple.com/help/app-store-connect/update-your-app/release-a-version-update-in-phases/) staggers eligible automatic updates while allowing manual downloads. [Google Play](https://support.google.com/googleplay/android-developer/answer/6346149?hl=en) says halting a staged rollout leaves existing recipients on the new version. Stopping distribution won’t reconstruct yesterday’s population.

A private menu can differ by player. Suppose instead that a weapon change affects everyone in a match. Even someone assigned the old weapon faces opponents using the new one. Assigning rules to whole matches can keep the simulation consistent, but repeated players and persistent progression may still mix the effects.

Switching compatible servers can be useful in either case. It doesn’t replace the clients already installed.

[Blue-green deployment](https://martinfowler.com/bliki/BlueGreenDeployment.html) · [Crossplay](crossplay.md) · [Release milestones](game/releases.md)

<!-- AUTHOR NOTES: Differentiate routing, exposure and inference. Don’t assume randomized download availability implies randomized actual use. -->
