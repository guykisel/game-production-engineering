---
tags: [Worked example, Builds, Content]
---

# Conditions for artifact reuse

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/cache.md)</span>

An earlier result can be reused when the relevant inputs match and the result comes from a trusted source. A matching source revision alone may omit compiler or environment changes.

Try two edits to a texture build. First change an unrelated sound. Then leave the pixels alone and change the target’s compression settings.

If the sound doesn’t affect the texture, you’d like a [cache hit](terms/clean.md) on the first edit. If the new settings change the required output, you need a different result on the second. A [cache](terms/caches.md) keyed only on image bytes gets the second case wrong.

Compare against a clean conversion. A high hit rate by itself can’t distinguish useful reuse from stale output.

## Background

[Game workspaces and derived data](game/workspaces.md) · [Game content builds and cooks](game/content-builds.md) · [Build caches](concepts/cache.md)

## Related questions

- [Why don’t you set up a cache?](game/cache-operations.md)
- [When a cache hit costs more than a miss](slow-hit.md)
- [Which work actually controls the finish time?](path.md)
- [When is a worker actually ready?](workspace.md)
- [Who checks the validator?](validation.md)

<!-- AUTHOR NOTES · Practice · proposed, not copy
What has to be equivalent for the previous answer to remain valid?

- An input fingerprint is a claim about dependencies. Include relevant tool versions, target settings and generated inputs, not just the file that changed.
- Too broad an input set wastes compute. Too narrow can silently return the wrong output. Separate validity from transfer cost.
- Synthetic: An image change leaves audio untouched unless a shared generated manifest affects both. Changing only the target profile can invalidate the image without changing its bytes.
- Push back: A correct remote hit may be slower than cheap local work. A high hit rate alone can't establish either speed or correctness.
- Check: Sample expected hits and misses against independent builds, comparing meaningful output not incidental timestamps. Track download, unpack and recomputation separately.
- Figure idea: Small matrix: edit × expected rebuild. Include a config-only edit and a legitimate hit.

Source leads (verify before citing):
- Bazel · Remote caching: Action inputs, outputs and environment; sharing limitations.
  https://bazel.build/remote/caching
- Epic · Packaging your project (UE 5.9): Build, cook, stage, package and optional deployment; example vocabulary, not universal.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/packaging-your-project
-->
