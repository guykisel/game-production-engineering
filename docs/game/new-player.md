---
tags: [Explainer, Verification, Playtesting]
defines: [NPE, new player experience]
---

# Account state in new player tests

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/new-player.md)</span>

A fresh profile and a first-time player are different test conditions. Reinstalling the game can leave server data intact. A returning tester may remember the tutorial.

An automated **New Player Experience (NPE)** test can consume an unused account on its first run.

For example, a test signs in, creates a profile and crashes before the tutorial. After a fix, a retry with the same account finds an existing profile.

**You’ve already used up your new player.** The retry might pass without ever running the code you fixed.

## What has to be fresh?

A [clean build](../terms/clean.md#a-clean-test-of-what "A new machine doesn’t make this account a first-time player.") worker gives you a clean machine, at best. It doesn’t give you a new platform identity, an unlinked game account or an empty progression record. Even local files can come back through [cloud saves](https://partner.steamgames.com/doc/features/cloud).

Start with the transition you need to observe. For first login, can you tell whether the backend **created** a profile or **loaded** one? For example, [PlayFab’s login result](https://learn.microsoft.com/en-us/rest/api/playfab/client/authentication/login-with-custom-id?view=playfab-rest) includes `NewlyCreated` for the master player account. That doesn’t tell you whether a separate game service created a character or granted starter items.

## If there’s no account factory

- **A few approved unused accounts:** Reserve them for runs that need the real first login. Record consumption even when the test fails. Ten unused accounts buy at most ten first logins, not ten parallel tests forever.
- **A supported test reset:** Verify what it resets. Clearing tutorial progress might let you replay the tutorial without exercising account creation.
- **Neither:** Test later steps from a known fixture. Report first login as untested. If every candidate needs that evidence, account provisioning is a prerequisite for the pipeline.

Keep a separate [playtest](playtests.md) question: would someone who has never played know what to do next?

[Testability](../concepts/testability.md) · [Testing without a display or GPU](headless.md) · [Console labs](console-lab.md) · [The green retry](../flaky.md)

**Source trail:** [Test accounts and first-time player state](../sources/accounts.md)

<!-- AUTHOR NOTES: Invented account lifecycle. Distinguish server-side state from installed state and human familiarity. Never assume permission to create, reset or recycle platform identities. -->
