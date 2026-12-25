---
tags: [Explainer, Verification, Playtesting]
---

# Automating the New Player Experience

> [!WARNING]
> **Generated draft · needs rewrite**

The tutorial test passes every night. It walks straight to the lever, pulls it and goes through the door. Then someone plays for the first time and spends five minutes trying to open the door by hand.

The script knew where the lever was.

## What does “new” mean?

A fresh install, a new account and a person who’s never played are three different things. [Steam Cloud](https://partner.steamgames.com/doc/features/cloud), for example, can restore saved files before a session starts. Reinstalling the game doesn’t guarantee a first run.

| Starting state | What to check |
| --- | --- |
| Fresh install, new test account | Can the player get from launch to the first playable action? |
| Same device, different account | Does the second player get the tutorial? |
| Fresh install, returning account | Does progress resume at the expected point? |
| Quit halfway through the tutorial | Can the player recover without a missing prompt or a locked door? |

Assert the starting state before counting a pass. If the test jumps directly to the tutorial map, say what it skipped: installation, downloads, sign-in or first-run settings.

## Would someone know what to do?

Automation can check that the prompt appeared on a rendered frame, the displayed binding worked and the door opened. To learn whether the prompt made sense, give a first-time player the goal without naming the lever. Watch what they try.

If they find a repeatable dead end, add that path to the automated suite. Keep testing discoverability with people who don’t already know the answer.

[Moderated usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) · [Testing without a GPU](headless.md) · [Playtest builds](playtests.md) · [Verification and validation](../concepts/verification.md)

<!-- AUTHOR NOTES: Synthetic first-session scenario. A successful scripted path is neither a usability result nor a prediction of retention. -->
