---
tags: [Worked example, Verification, Content]
---

# Early feedback and complete diagnostics

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/principles/feedback.md)</span>

Run a check at the earliest point where its inputs support a useful answer. A missing file can be obvious in the editor. Whether it has a valid [platform-specific replacement](../rule.md) may depend on a later packaging step.

A useful check can belong in more than one place. [Run fast static analysis locally and again at the start of CI](../preflight.md#run-static-analysis-locally-and-early-in-ci). The local run helps the author correct a mistake. The CI run checks the shared candidate before committing resources to a build.

## Fail fast or report all errors

Suppose a validator needs a target profile to check 200 assets. The profile determines which folders the build includes.

**If the profile can’t be read**, stop the checks that depend on it. Report the profile error once. Two hundred warnings about excluded assets would give their authors nothing reliable to fix. Independent checks, such as filename validation, can continue.

**If the profile loads and 12 independent references are broken**, show the first result as soon as it’s available and keep checking the rest. Stopping at each error could require 12 runs just to discover the list. If several references point to one missing file, group them and keep the list of affected assets.

A release can be blocked as soon as one required check fails while useful diagnostics continue. Cancel the remaining work if it can no longer inform a decision or would delay a more useful run.

## Follow the fix

Link each finding to the source object and rule. Give the author a way to repeat the affected check without rebuilding the whole game. When the shared profile changes, revisit assets that depend on it even if their authors didn’t edit them.

Compare time to the [first useful result](../loop.md) and time until the author has corrected **all** the affected references. A change that improves the first number can make the second worse. Include the time spent on [false alarms](../validation.md).

[General principles](index.md) · [Actionable messages](../diagnosis.md) · [Reporting incomplete checks](interfaces.md)
