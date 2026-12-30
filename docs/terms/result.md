---
tags: [Reference, Verification, Measurement]
defines: [result]
---

# Result

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/result.md)</span>

A result belongs to a particular operation. “Success” after copying a save means something different from “success” after loading it and finding the earned item.

## Follow one result upstream

Suppose a dashboard shows a passing handheld upgrade. Open the [report](report.md) and follow it back:

1. Which package, device, save and attempt produced the observation?
2. What did the [assertion](test-evidence.md) compare with the expected value?
3. Did the game restore the original character or [start a new one](../game/verification-maintenance.md)?

A check that only asks whether a character can move will accept either outcome. A passing result for that check can accompany a broken upgrade.

## No result, failed result or failed job?

A worker that couldn’t install the game gives you no verdict about the save. A running game that lost the item gives you evidence of a defect. Both can turn the [job](job.md) red. Keep the reason alongside the status so the tester knows whether to repair the setup or investigate the game.

[When a successful suite contains no passing tests](../sources/test-reports.md#when-success-includes-a-skip)
