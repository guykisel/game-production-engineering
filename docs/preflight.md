---
tags: [Worked example, Content, Verification]
---

# Checks before a build

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/preflight.md)</span>

A **preflight check** that runs before a build can identify problems visible in source files. It cannot confirm the contents of a package that has not been produced.

For example, a menu requires an icon in a folder excluded from one target. Rejecting the change before a [cook](game/content-builds.md) requires evidence that the target has no valid replacement. A checker that only sees a file path lacks that evidence.

Keep **known conflict**, **no conflict found** and **missing evidence** distinct. The last result can route the change to a stronger check without asking an artist to fix something that might be valid.

## Run static analysis locally and early in CI

Run fast, reliable [static analysis](concepts/static.md) checks locally for immediate feedback. Run the same checks again as an initial [CI](concepts/ci.md) stage on the exact revision or proposed merge being tested. Share the checker, tool version and rules so the author can reproduce a finding without waiting for another CI run.

Suppose the menu passed locally. Another change removed the replacement icon before the two changes were combined. CI can catch the conflict in the proposed merge even if both authors ran the check. It also covers changes submitted without a local check.

If the conflict makes the target unusable, [fail fast](principles/feedback.md#fail-fast-or-report-all-errors): report the affected menu and skip the expensive cook for that target. Keep collecting independent findings. Analysis that needs generated files or a full build belongs later, once those inputs exist.

[Which checks should run first?](game/test-selection.md) · [SEGA’s preflight rollout and its limits](sources/unreal-fest.md#which-checks-should-run-before-submission)

## Background

[Game content builds and cooks](game/content-builds.md) · [Integrating game changes](game/integration.md) · [Static analysis](concepts/static.md)

[Preflight checks and deployment metrics](sources/measurement.md)

## Related questions

- [But the build will catch that](build-will-catch-it.md)
- [Can this icon ship on the target?](rule.md)
- [Who checks the validator?](validation.md)
- [AI wrote the fix. How does it know it worked?](agent-feedback.md)

<!-- AUTHOR NOTES · Decision · proposed, not copy
Can an early check safely reject a candidate without reproducing the whole pipeline?

- Identify the earliest available evidence for each failure class. Distinguish a sufficient reason for rejection, no finding and insufficient evidence. Unknown routes to a stronger check.
- An early negative is useful even if success proves very little. Keep the authoritative target path and creative evaluation separate.
- Synthetic: A required reference points to excluded content. The dependency exists now, but target substitutions might not yet have been resolved.
- Push back: If an existing command already rejects it cheaply, expose that result sooner. If a later stage creates the relevant facts, move the check there instead.
- Check: How often is the cause both expensive and knowable from the saved snapshot? What does every clean edit pay?
- Figure idea: Decision tree: complete facts? → proven conflict? → reject, defer, or no finding. Label all outcomes.

Source leads (verify before citing):
- Epic · Data Validation (UE 5.9): Save-time and command-line paths; verify enabled rule sets.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/data-validation-in-unreal-engine
- Sadowski · Static Analysis (2020): Review advice vs gates, actionability and effective false positives.
  https://abseil.io/resources/swe-book/html/ch20.html
- Tannenbaum · Continuous Integration (2020): Trade-offs in pre- and post-submit coverage.
  https://abseil.io/resources/swe-book/html/ch23.html
- Hines · TestMonkey (GDC 2023, abstract): Local vs remote tests and presenting results; no independent outcomes.
  https://gdcvault.com/play/1029379/Tools-Summit-TestMonkey-Automated-Testing
-->
