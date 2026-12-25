---
tags: [Reference, Verification, Playtesting]
---

# How fresh is a fresh test account?

> [!WARNING]
> **Generated draft · needs rewrite**

The test calls `SignInAnonymouslyAsync()` on every run. Does it get a new player every time? Check whether the device retained a sign-in token and whether the backend loaded a profile created by the previous attempt.

## Read the return path

[Unity Authentication](https://docs.unity.com/ugs/en-us/manual/authentication/manual/use-anon-sign-in) says a cached session token can recover an existing player, even one who used a platform account. Its [profile documentation](https://docs.unity.com/ugs/en-us/manual/authentication/manual/profile-management) explains how to separate saved values on the device. Switching local profiles and resetting a backend record are different operations.

[PlayFab’s login result](https://learn.microsoft.com/en-us/rest/api/playfab/client/authentication/login-with-custom-id?view=playfab-rest) offers a contrasting example: `NewlyCreated` describes a master player account. It doesn’t assert that every game service started empty.

## Ask what the platform lets you prepare

- [Google Play Games Services](https://developer.android.com/games/pgs/test) documents enabling testers for unpublished changes. Access to a test version doesn’t establish a fresh game profile.
- [Apple’s sandbox settings](https://developer.apple.com/help/app-store-connect/test-in-app-purchases/manage-sandbox-apple-account-settings/) include clearing purchase history. That operation has a narrower scope than resetting a game’s first session.
- [Firebase’s Authentication emulator](https://firebase.google.com/docs/emulator-suite/connect_auth) can help test an account flow locally, but its documentation lists differences from production, including message delivery and rate limiting.

These are alternatives from different systems. None establishes that a given game has a supported way to provision fresh accounts at CI scale.

**Useful failure to rehearse:** the job creates an account, then crashes before recording success. What would the next run need to observe to prove it exercised creation rather than recovery?

## In the guide

- [Where do we get a new player for every test?](../game/new-player.md)
- [Testability](../concepts/testability.md)
- [The pipeline is in the cloud. Where’s the console?](../game/console-lab.md)
- [All source trails](index.md)

<!-- AUTHOR NOTES: Keep the evidence tied to the named population and product. -->
