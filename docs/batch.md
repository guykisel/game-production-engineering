---
tags: [Worked example, Builds, Verification]
---

# When does batching make failures harder to own?

> [!WARNING]
> **Generated draft · needs rewrite**

Would you still batch these changes if the first failure meant asking four people to stop what they were doing? A batch can hide which edit broke the build. It can also break only when two otherwise valid edits land together.

Four changes each need six minutes of setup. Run them together and you pay once, saving 18 machine-minutes.

Now the shared run fails to load a level. One change renamed a door. Another changed the mission that opens it. Both pass against the old version of the other. Rerunning each change in isolation won’t reproduce the failure.

Keep the exact combined revision and the last passing one. They’re useful even if you eventually decide to shrink the batch.

## Background

[Integrating game changes](game/integration.md) · [Game build farms](game/build-farms.md) · [Continuous integration](concepts/ci.md)

## Related questions

- [When does a failure become actionable?](diagnosis.md)
- [Why can a build queue grow before the farm is full?](queue.md)
- [How do you follow a change across tools?](trace.md)

<!-- AUTHOR NOTES · Trade-off · proposed, not copy
Should the service combine more changes in each run?

- A shared setup amortizes work. A wider candidate set can increase who must investigate and how long changes wait to enter a batch.
- Separate how many changes are checked from how many can explain a symptom. Preserve the last known good revision and relevant input set.
- Synthetic: Four independent changes pay six minutes of setup each or six together. Gross setup saved: 18 machine-minutes, before attribution or retries.
- Push back: Parallel setup can save no elapsed time when combined. A deterministic fingerprint can still identify one change; a shared outage may implicate none.
- Check: For comparable batches, compare wait to first check, runner cost, suspect count, time to ownership and escapes.
- Figure idea: One group of four changes entering a shared job; branch to one known cause versus four suspects.

Source leads (verify before citing):
- Tannenbaum · Continuous Integration (2020): Trade-offs in pre- and post-submit coverage.
  https://abseil.io/resources/swe-book/html/ch23.html
- Epic · Horde build health (UE 5.9): Fingerprints, spans and attribution; grouping remains an inference.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-build-health-for-unreal-engine
-->
