---
tags: [Worked example, Content, Verification]
---

# Platform-specific asset validation

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/rule.md)</span>

A rule about a missing asset depends on whether the target requires that file or supplies a replacement.

Assume the pause menu must always have a resume icon. The target excludes the original asset. Here are three tests for a proposed rule:

| Replacement information | Expected result |
| --- | --- |
| Complete list, no replacement | Report a conflict. |
| Valid target-specific icon | Allow the substitution. |
| Variant generated later | Defer the decision. |

Now change only the exclusion list. Does the checker revisit the menu even though nobody edited it?

One more test belongs elsewhere: a perfectly loadable icon that says “Quit” instead of “Resume.”

[When to stop checking and when to collect more errors](principles/feedback.md)

## Background

[Game content builds and cooks](game/content-builds.md) · [Static analysis](concepts/static.md)

## Related questions

- [What has to happen before a change is playable?](artifact.md)
- [What can we know before the build?](preflight.md)
- [Who checks the validator?](validation.md)

**Source trail:** [From a CI job to a missing game asset](sources/lint.md)

<!-- AUTHOR NOTES · Worked example · proposed, not copy
How would a precise asset rule avoid blocking a legitimate change?

- Synthetic contract: the screen requires an icon. Evaluate the effective target exclusion and any substitution. A path match alone proves nothing about runtime selection.
- Check the saved candidate, including config-only edits and affected consumers. On-disk edges do not establish all runtime references. Prefer a native validator.
- Synthetic: Four fixtures: excluded with no alternative → contradiction; known substitute → no finding; generated variant → unknown; changed exclusion only → revisit consumers.
- Push back: Packaging can succeed with absent optional content. A present but visually wrong icon is a different test. The example is not a reproduced engine bug.
- Check: Can editor and command-line validation see equivalent inputs? What exactly would the diagnostic identify and how would the author recheck it?
- Figure idea: Three adjacent rows with the same original path and differing target rules. Highlight the valid lookalike.

Source leads (verify before citing):
- Epic · Project settings (UE 5.9): Directories to Never Cook; not sufficient proof of a runtime failure.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/project-section-of-the-unreal-engine-project-settings
- Epic · GetDependencies (UE 5.9): On-disk dependency boundary; not all in-memory or runtime behavior.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/AssetRegistry/IAssetRegistry/GetDependencies
- Epic · Data Validation (UE 5.9): Save-time and command-line paths; verify enabled rule sets.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/data-validation-in-unreal-engine
-->
