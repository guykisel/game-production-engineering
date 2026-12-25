---
tags: [Worked example, Verification, Capacity]
---

# Early detection of packaging errors

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/build-will-catch-it.md)</span>

A packaging error caught before submission costs less waiting time than the same error reported at the end of a long build.

In a packaging manifest, an editor renames a group to `movies` but leaves one reference to `cinematics`. The packager will reject the unknown group as soon as it starts. Unfortunately, it’s [two in the afternoon and the Macs are an hour behind](capacity-ceiling.md).

If the valid groups are already known, the editor could tell you on save:

> Unknown group `cinematics` on line 8. Available groups: `movies`, `audio`, `textures`.

You could fix it before submitting. The next person in line might benefit too, if that saves a failed attempt on a scarce worker. The check doesn’t have to reformat your file, rename anything for you or block your submission.

## Is it worth another check?

First see whether the packager can check the manifest on its own. Running the same check earlier avoids maintaining two lists of valid names.

If the build already gives that answer locally in a second, another tool might add nothing. And if plugins register groups later, a local checker with an incomplete list could send you chasing a perfectly valid name.

Try one rule without blocking anyone. Look at how often people can act on it sooner, how often it’s wrong and what it costs on every clean edit. Decide whether to keep the rule before deciding whether to enforce it.

[Linting versus formatting](terms/lint.md) · [Checks before a build](preflight.md) · [Validation of automated checks](validation.md) · [Software Engineering at Google: Static Analysis](https://abseil.io/resources/swe-book/html/ch20.html)

**Source trail:** [From a CI job to a missing game asset](sources/lint.md)

<!-- AUTHOR NOTES: Fictional manifest. Keep the late check authoritative. Evaluate latency, false alarms and the maintenance cost of duplicated logic separately. -->
