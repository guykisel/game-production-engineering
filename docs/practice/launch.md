---
tags: [Explainer, Delivery, Operations, Collaboration]
---

# Preparing an R&D project for release

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/practice/launch.md)</span>

Release requirements depend on the audience, distribution method and support commitments. A supervised demo can hide setup steps a player at home cannot perform.

Start by writing down the promise. For example: “Invited players can install Friday’s build, keep their save through Monday’s patch and reach us if something goes wrong.” If saves will be wiped, say so before anyone invests time in them.

## Rehearse the first release

Ask someone outside the prototype team to use the intended distribution route in a controlled test. Have them start with a supported device without development tools or a studio login. Where do they need help?

- **What did we distribute?** Inspect the [actual package](../game/selection.md) for required files, developer-only content and material not cleared for distribution.
- **Who can play?** Check [first login](../game/new-player.md), access restrictions, error messages and the way to request support. Verify platform, privacy, accessibility, licensing and other applicable requirements with the people responsible.
- **Who can stop the release?** Name who can pause distribution, communicate impact and authorize a fix. Decide what finding would make you postpone.

## Rehearse the second release before the first

Install the candidate, make progress, then install a small update through the intended channel. Try an interrupted update on a test device. Can you still load the save? Can support identify the installed version from a report? If the client writes a new save format, [would going back even work](../release.md)?

If the original author is the only person who can make the update, try a [handoff](cover.md). If nobody can support the proposed audience, reduce the scope of the invitation or change the date. A smaller audience doesn’t waive safety or platform requirements.

For an offline game, a clean install and a recoverable patch may tell you more than a server load test. For a shared service, add capacity, [mixed clients](../crossplay.md), live configuration and incident cover.

[Google SRE: launch planning](https://sre.google/sre-book/reliable-product-launches/) · [Capability matrix](../maturity.md) · [Find the decision makers](stakeholders.md)
