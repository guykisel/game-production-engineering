---
tags: [Explainer, Verification, Playtesting]
defines: [NPE, new player experience]
---

# Where do we get a new player for every test?

> [!WARNING]
> **Generated draft · needs rewrite**

Do you need a person who’s never seen the tutorial, or an account the game has never seen? Reinstalling can leave the server profile intact. Creating another profile won’t make a returning tester forget where to go.

Suppose you want to run an automated **New Player Experience (NPE)** test on every build. The game has no way to generate test accounts. Someone gives you one unused account.

The first run signs in, creates a player profile and crashes before the tutorial. You fix the crash and retry. This time the game finds an existing profile.

**You’ve already used up your new player.** The retry might pass without ever running the code you fixed.

## What has to be fresh?

A clean build worker gives you a clean machine, at best. It doesn’t give you a new platform identity, an unlinked game account or an empty progression record. Even local files can come back through [cloud saves](https://partner.steamgames.com/doc/features/cloud).

Start with the transition you need to observe. For first login, can you tell whether the backend **created** a profile or **loaded** one? For example, [PlayFab’s login result](https://learn.microsoft.com/en-us/rest/api/playfab/client/authentication/login-with-custom-id?view=playfab-rest) includes `NewlyCreated` for the master player account. That doesn’t tell you whether a separate game service created a character or granted starter items.

## If there’s no account factory

- **A few approved unused accounts:** Reserve them for runs that need the real first login. Record consumption even when the test fails. Ten unused accounts buy at most ten first logins, not ten parallel tests forever.
- **A supported test reset:** Verify what it resets. Clearing tutorial progress might let you replay the tutorial without exercising account creation.
- **Neither:** Test later steps from a known fixture. Report first login as untested. If every candidate needs that evidence, account provisioning is a prerequisite for the pipeline.

Keep a separate [playtest](playtests.md) question: would someone who has never played know what to do next?

[Testability](../concepts/testability.md) · [What can we test without a GPU?](headless.md) · [Console labs](console-lab.md) · [The green retry](../flaky.md)

**Source trail:** [How fresh is a fresh test account?](../sources/accounts.md)

<!-- AUTHOR NOTES: Invented account lifecycle. Distinguish server-side state from installed state and human familiarity. Never assume permission to create, reset or recycle platform identities. -->
