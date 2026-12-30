---
tags: [Explainer, Content, Verification, Workspaces]
defines: [stale assets, stale content]
---

# Diagnosing stale content in a game build

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/stale-content.md)</span>

Keep the failing package for comparison. Start at the device and work backwards until the installed data differs from the expected version.

An old texture on a console is one example of **stale content**. The editor shows an updated blue sign, but the game still displays the original red sign. Clearing the shared [cache](../terms/caches.md "Was the reused item the source file or the processed texture?") before comparing the two can remove evidence.

## If you can see the problem but not the build records

Keep the version that shows the problem if you can. Note what you expected, what appeared instead, where you saw it and the device or build label you can see. If the editor looks right, say so. [Ask which version included the edit](../working/builds.md#is-my-change-in-the-build) before clearing anything. You don’t need to identify a faulty cache to report a red sign that should be blue.

## Related terms: stale assets and wrong variants

- **Stale assets** are older versions of the intended files. Compare the [installed package and mounted content](packaging.md) with the requested revision.
- **Wrong asset selection** can show the wrong texture even on a console with an up-to-date package. Check which [variant](selection.md) the material references.
- A **stale cache entry** can supply an old result for changed inputs. Check [which inputs the cache key covers](../cache.md) before discarding the entry.

## What can you check before rebuilding?

1. **What ran?** Compare the [launched package and mounted content](packaging.md) with the intended versions. Check for an older patch or downloadable pack taking precedence. If the versions differ, investigate delivery before changing the [cook](content-builds.md).
2. **What shipped in that package?** Look up the sign’s asset identifier in the package inventory. Inspect the actual target variant if possible. A matching filename doesn’t prove the pixels changed. If the right asset is present, check which material and variant the game selected.
3. **What reached staging?** If the package contains red, inspect the corresponding cooked output. Blue in the cook but red in the package? Check the [selection rules](selection.md), staging path and packaging inputs. Two jobs may be [sharing an output directory](../terms/worker.md).
4. **What did the cook read?** Check the source revision, imported asset, target profile and tool version. Was conversion skipped, restored from a cache or executed? Those are [different paths](incremental.md).

The steps above describe boundaries in the data flow. Engines can combine them or use different names. Check the [texture import or cook settings](content-builds.md#texture-settings-by-engine) and the [export or build profile](packaging.md#engine-workflows) that produced this package.

For Unreal, [Asset Audit and chunk assignments](https://dev.epicgames.com/documentation/en-us/unreal-engine/cooking-content-and-creating-chunks-in-unreal-engine) can help trace where content is meant to go. They don’t tell you what a particular console mounted. If you can’t inspect a boundary, record it as unknown.

## If you still suspect reuse

Keep the revision, target and tools fixed. Try a separate empty output directory with the same cache settings. If the sign stays red, repeat with another empty output directory and bypass just the suspect cache layer if the tool permits. Check the log to confirm the bypass. Avoid deleting a shared cache other people depend on.

Blue only on the bypass run is a reason to inspect the [cache key and stored result](../concepts/cache.md). It isn’t proof of corruption. The key might omit a dependency, or the conversion might produce a different result each time.

## Copy into a handoff

Use this list for the first investigation. If you need it again, use it as a specification for what the tools should collect.

```text
Expected change and target:
Source revision / tool version:
Package requested / actually launched:
Content mounted (including patches):
Last boundary known correct / first known wrong:
Evidence saved / still unknown:
One variable to change next / what the result would tell us:
```

For example: “Blue in the handheld cook, red in the package. We saved both inventories. Next: package the same cook into a job-specific staging directory. No recook.”

## Automate the handoff

Collecting the evidence by hand once or twice can help you work out what matters. [Automate the recurring parts](../toil.md#when-to-automate) before the third investigation. If the build already records the revision, tool version and package ID, include them in the report from the start.

Capture the launched package and mounted packs on the device when the game runs. A later install can erase that evidence. Keep the requested package separate from what actually launched. If the device didn’t report a version, show it as unknown.

That leaves the investigator to explain the discrepancy and choose the next check.

[Test the generated report](../principles/work.md#collect-once-use-where-needed) · [Clean builds](../terms/clean.md) · [Types of cache](../terms/caches.md) · [Cache operations](cache-operations.md)

<!-- AUTHOR NOTES: Synthetic scenario, not a report about a particular engine, title or device. -->
