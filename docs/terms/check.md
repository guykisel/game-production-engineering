---
tags: [Reference, Verification, Delivery]
defines: [check]
---

# Check

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/check.md)</span>

“Add a check for missing dialogue” leaves three decisions open. Which lines need voices? When should the tool look? What happens when it finds a gap?

| Part of the check | Example |
| --- | --- |
| Rule | Every voiced line needs a recording for each supported spoken language. |
| Execution | Compare the dialogue list with the recordings selected for this package. |
| [Result](result.md) | The French recording for line 18 is missing. |
| [Gate](lint.md) | Warn during editing. Block the French voice package before distribution. |

A team can change the gate without changing what the tool detects. It can also run the same rule over different inputs. A green check on the English package gives no answer about French.

## A check in the interface

A [GitHub check run](https://docs.github.com/en/rest/checks/runs) can represent an entire [test suite](tests.md). Open the details. Did the expected cases run? Could a missing recording have changed the verdict? Try a [known violation and a valid example](../rule.md#proving-the-unattended-check-ran) before relying on the result.
