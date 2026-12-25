---
tags: [Worked example, Collaboration, Operations]
---

# Why did a five-minute fix take a day?

> [!WARNING]
> **Generated draft · needs rewrite**

Was someone working on the fix for a day, or waiting for the next chance to hand it over? Compare when the report arrived with the publisher’s working hours. Then check whether the report included enough information to reproduce the problem without another round trip.

A partner tests a new editor plugin at 16:05 UTC. The team that can publish a replacement works 08:00–16:00 UTC. The partner works 16:00–00:00 UTC.

Tomorrow at 08:00 the maintainer reads “editor won’t open.” Which editor revision? Which plugin binary? The partner comes back at 16:00, just as the maintainer finishes. One missing fact has cost another handoff.

Try including the editor version, target, plugin version and a shareable reproduction with the first report. If the maintainer can verify the fix independently, a corrected package can be waiting at the next shift change.

A handoff can also work in your favor: the next team can test while the first sleeps. That only works if they have the inputs, access and authority to proceed.

[External dependencies](game/supply-chain.md) · [Partner workspaces](game/partners.md) · [Actionable failures](diagnosis.md)

<!-- AUTHOR NOTES: Illustrative UTC windows, not claims about locations or real support arrangements. No promise that automation eliminates supplier dependencies. -->
