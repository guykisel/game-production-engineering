---
tags: [Worked example, Delivery, Verification]
---

# Multiplayer compatibility during updates

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/crossplay.md)</span>

A successful connection does not establish that players on different versions can complete the same activity together.

Suppose PC players can install B today. Another platform still offers only A. Both clients can join the same server, but B adds a new action that A can’t represent.

| Players in the session | Safe choice under these assumptions |
| --- | --- |
| A and A | Old rules |
| A and B | Old rules, if B still supports them |
| B and B | New rules, if the server supports them too |

Now an A player accepts an invitation halfway through a B-only match. What happens? Checking only the host’s version at match creation missed a real decision. You may need to hold the feature, restrict joining or provide a compatible mode.

If B can no longer speak the old protocol, a feature flag alone won’t restore compatibility. Decide what mixed parties can do **before** the first player updates.

[Testing matchmaking](game/matchmaking.md) · [Testing a late join](game/multiplayer-tests.md) · [Release channels](game/releases.md) · [Data-only changes](terms/updates.md) · [Experiments](rollout.md)

**Source trail:** [A match, an allocation and a connection](sources/matchmaking.md)

<!-- AUTHOR NOTES: Synthetic mixed-version case. Assume persistent state stays compatible. Separate actual vendor rules from scenario assumptions. -->
