---
tags: [Model, Measurement, Verification]
defines: [coverage, code coverage, branch coverage, platform coverage, client coverage]
---

# Coverage

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/coverage.md)</span>

“We covered every platform” can be true even when nobody tested the upgrade that failed. Ask **what had to be covered** and **what counted as covering one of those things**.

## Two devices and two saves

Suppose a studio supports two kinds of device and saves from two previous releases. Players can upgrade from either release on either device. The team requires a separate check for each combination.

| Device | Save from release 1 | Save from release 2 |
| --- | --- | --- |
| Desktop | Passed | Not run |
| Handheld | Not run | Passed |

- **Platform coverage:** both device types appear, 2 of 2.
- **Save version coverage:** both versions appear, 2 of 2.
- **Combination coverage:** only two of four required upgrades ran.
- **Pass rate among completed checks:** both passed, 2 of 2.

Those four numbers describe the same afternoon. If the handheld reader mishandles only the older format, neither pass can reveal it. Repeating the desktop check ten times won’t fill that gap.

Now suppose release 1 never existed on handheld. Can a player move a desktop save there? If so, keep the check. If that combination really can’t occur and isn’t supported, record why it’s outside the plan. The same two results now cover two of three required upgrades.

## Which coverage report do you have?

| What you’re counting | Evidence for one item | What can still be missing |
| --- | --- | --- |
| [Code coverage](../sources/test-reports.md#executed-code-and-checked-behavior) | A statement ran or a branch was taken. | The test never checked the restored inventory. |
| [Required checks](../game/test-reports.md#three-pass-rates-for-one-candidate) | A result matches the planned case, package and device. | The plan omitted a supported upgrade. |
| [Known faults detected](precision.md) | A test rejected a sample containing a known defect. | An unfamiliar defect might go undetected. |
| [Cache client coverage](../cache-coverage.md) | An eligible build contacted the intended cache. | A client can make requests and never get a useful hit. |

## Start with the missing row

Write down the cases you expect **before** opening the results. A list built from the report can’t show a device that never reported. Then check [what a passing test actually observed](../game/verification-maintenance.md "A playable character might be a new profile rather than the one the player saved.").

For more than two settings, [covering every pair](https://guykisel.github.io/knowledge/pairwise/) can reduce the number of runs while leaving some combinations untested. The choice depends on which interactions matter. [Ratios and denominators](https://guykisel.github.io/knowledge/denominator/) explains why two percentages with the same numerator can answer different questions.
