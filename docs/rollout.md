---
tags: [Worked example, Delivery, Measurement]
---

# Is a staged rollout an A/B test?

> [!WARNING]
> **Generated draft · needs rewrite**

Are you trying to limit the harm if something goes wrong, or find out whether the change helped? Look at who got the update first and whether people in the two groups can affect each other in a match.

A staged rollout limits exposure. An A/B test compares treatments to learn their effects. A blue-green deployment switches traffic between environments. Each can change what runs, but they answer different questions.

[Apple’s phased release](https://developer.apple.com/help/app-store-connect/update-your-app/release-a-version-update-in-phases/) staggers eligible automatic updates while allowing manual downloads. [Google Play](https://support.google.com/googleplay/android-developer/answer/6346149?hl=en) says halting a staged rollout leaves existing recipients on the new version. Stopping distribution won’t reconstruct yesterday’s population.

A private menu can differ by player. Suppose instead that a weapon change affects everyone in a match. Even someone assigned the old weapon faces opponents using the new one. Assigning rules to whole matches can keep the simulation consistent, but repeated players and persistent progression may still mix the effects.

Switching compatible servers can be useful in either case. It doesn’t replace the clients already installed.

[Blue-green deployment](https://martinfowler.com/bliki/BlueGreenDeployment.html) · [Crossplay](crossplay.md) · [Release milestones](game/releases.md)

<!-- AUTHOR NOTES: Differentiate routing, exposure and inference. Don’t assume randomized download availability implies randomized actual use. -->
