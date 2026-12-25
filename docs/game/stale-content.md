---
tags: [Explainer, Content, Verification, Workspaces]
---

# Yesterday’s texture is still in the game

> [!WARNING]
> **Generated draft · needs rewrite**

You replaced the red sign with a blue one. The editor shows blue. QA still sees red on the console. Someone suggests clearing the shared cache.

**Keep the failing package.** If a rebuild makes the problem disappear, you’ll want something to compare it with. Start at the device and work backwards until you find where the two versions diverge.

## What can you check before rebuilding?

1. **What ran?** Compare the [launched package and mounted content](packaging.md) with the intended versions. Check for an older patch or downloadable pack taking precedence. If the versions differ, investigate delivery before changing the cook.
2. **What shipped in that package?** Look up the sign’s asset identifier in the package inventory. Inspect the actual target variant if possible. A matching filename doesn’t prove the pixels changed. If the right asset is present, check which material and variant the game selected.
3. **What reached staging?** If the package contains red, inspect the corresponding cooked output. Blue in the cook but red in the package? Check the [selection rules](selection.md), staging path and packaging inputs. Two jobs may be [sharing an output directory](../terms/worker.md).
4. **What did the cook read?** Check the source revision, imported asset, target profile and tool version. Was conversion skipped, restored from a cache or executed? Those are [different paths](incremental.md).

For Unreal, [Asset Audit and chunk assignments](https://dev.epicgames.com/documentation/en-us/unreal-engine/cooking-content-and-creating-chunks-in-unreal-engine) can help trace where content is meant to go. They don’t tell you what a particular console mounted. If you can’t inspect a boundary, record it as unknown.

## If you still suspect reuse

Keep the revision, target and tools fixed. Try a separate empty output directory with the same cache settings. If the sign stays red, repeat with another empty output directory and bypass just the suspect cache layer if the tool permits. Check the log to confirm the bypass. Avoid deleting a shared cache other people depend on.

Blue only on the bypass run is a reason to inspect the [cache key and stored result](../concepts/cache.md). It isn’t proof of corruption. The key might omit a dependency, or the conversion might produce a different result each time.

## Copy into a handoff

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

[Clean builds](../terms/clean.md) · [Which cache?](../terms/caches.md) · [Cache operations](cache-operations.md)

<!-- AUTHOR NOTES: Synthetic scenario, not a report about a particular engine, title or device. -->
