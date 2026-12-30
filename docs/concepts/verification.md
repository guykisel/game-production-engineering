---
tags: [Reference, Verification, Playtesting]
defines: [verification, validation]
---

# Verification and validation

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/verification.md)</span>

In systems engineering, **verification** asks whether specified requirements were met. **Validation** asks whether the result meets the needs of its intended use.

For example, a warning must appear two seconds before a bridge collapses. A recording confirms the timing. Players still miss the warning because they’re looking at the bridge, not the corner of the screen.

Both results can be true. The second gives you a reason to reconsider the requirement.

An engine feature called “data validation” might check explicit rules. Preserve the tool’s name and say what it establishes.

## Which question did the test answer?

[Unreal’s Data Validation plugin](https://dev.epicgames.com/documentation/en-us/unreal-engine/data-validation-in-unreal-engine) lets a team define rules for assets. Suppose a studio writes a rule requiring a warning sound on every collapsing bridge. Three people might say they “tested the warning”:

| Evidence | Still possible |
| --- | --- |
| The [asset rule ran](../rule.md#proving-the-unattended-check-ran) and found the required sound reference. | The installed level never triggers the sound. |
| A [recording of the session](../terms/test-evidence.md#testing-a-sound-cue) shows the cue played on time. | The music made it hard to hear. |
| Players turned back during a [playtest](../game/playtests.md). | They saw the bridge shake. The sound might have contributed nothing. |

If the question is whether the sound helps, compare otherwise similar first encounters with and without it. If the question is whether players get a fair warning by any means, turning back after seeing the bridge shake may already be useful evidence.

[SEBoK: verification](https://sebokwiki.org/wiki/System_Verification) · [SEBoK: validation](https://sebokwiki.org/wiki/System_Validation) · [Testability](testability.md) · [Playtest builds](../game/playtests.md) · [Agent feedback](../agent-feedback.md)

<!-- AUTHOR NOTES: Use the systems engineering distinction without renaming tools that already use the word validation differently. -->
