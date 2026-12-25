---
tags: [Worked example, Collaboration, Operations]
---

# Handoff delays across time zones

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/handoff.md)</span>

Elapsed time includes the wait for the next person who can act. A short repair can take a working day when teams have little overlap.

A partner tests a new editor plugin at 16:05 UTC. The team that can publish a replacement works 08:00–16:00 UTC. The partner works 16:00–00:00 UTC.

Tomorrow at 08:00 the maintainer reads “editor won’t open.” Which editor revision? Which plugin binary? The partner comes back at 16:00, just as the maintainer finishes. One missing fact has cost another handoff.

Try including the editor version, target, plugin version and a shareable reproduction with the first report. If the maintainer can verify the fix independently, a corrected package can be waiting at the next shift change.

If this happens regularly, have the launcher [prepare the report](principles/work.md#collect-once-use-where-needed) before it starts the editor. Include the selected versions. Obtain the version actually loaded from the editor if available. A report that depends on the editor opening won’t cover this failure.

A handoff can also work in your favor: the next team can test while the first sleeps. That only works if they have the inputs, access and authority to proceed.

[External dependencies](game/supply-chain.md) · [Partner workspaces](game/partners.md) · [Actionable failures](diagnosis.md)

<!-- AUTHOR NOTES: Illustrative UTC windows, not claims about locations or real support arrangements. No promise that automation eliminates supplier dependencies. -->
