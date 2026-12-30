---
tags: [Explainer, Delivery, Operations]
---

# Releases across platforms and regions

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/releases.md)</span>

A [release candidate](../terms/release.md#which-release "A proposed version for a channel, not a promise that players can download it.") can be ready for one channel while another is still awaiting review. Track each supported combination separately: a PC storefront, Android, iOS, Xbox, PlayStation and Switch can each have different tools, packaging, signing, review and delivery steps.

For each channel, distinguish:

1. **Built:** the intended package exists.
2. **Cleared:** applicable checks and approvals are complete.
3. **Available:** an eligible player can obtain it.
4. **Installed:** the player’s device has it.
5. **Active:** the player can use the change.

These are questions, not always a sequence. A server-side change might activate without a client update. Preloaded content can sit on a device for weeks.

Language, territory, publisher, rating and geographic availability aren’t interchangeable. A translated string may use the same package everywhere. A region-specific partner integration may need its own build. Track the combinations that actually exist and who confirms each requirement.

[What to say in release notes and player support replies](../working/release-notes.md)

[Release trains and overlapping updates](release-trains.md) · [Internal delivery and public patch cadence](internal-delivery.md#internal-delivery-and-public-patch-cadence) · [Release states](../terms/release.md) · [Data-only updates](../terms/updates.md) · [Crossplay](../crossplay.md) · [Rollout versus experiment](../rollout.md)

**Source trail:** [Rebuilding and updating earlier releases](../sources/release.md)

<!-- AUTHOR NOTES: Do not publish private certification details or assume a particular platform cadence. Verify public requirements for the actual product and region. -->
