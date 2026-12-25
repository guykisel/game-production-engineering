---
tags: [Reference, Builds, Content]
defines: [dependency discovery, invalidation, generated code, intermediate file, timestamp, cache key]
---

# Dependency discovery and invalidation

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/invalidation.md)</span>

A build step depends on anything that can affect its result. **Dependency discovery** finds inputs such as the headers a compiler actually read. **Invalidation** means deciding a previous result can no longer be assumed usable.

## Generating a dialogue lookup table

Suppose a tool reads `lines.csv` and writes `LineIds.h`. This header is **generated code**: another program writes it. It’s also an **intermediate file**, the output of one step and the input to [compilation](compilation.md).

```text
lines.csv + generator + settings → LineIds.h
Dialogue.cpp + LineIds.h         → Dialogue.obj
```

The build needs to know two things: generate the header before compiling the first time, and reconsider the object file if the header changes later. A compiler can report included headers in a dependency file. If `LineIds.h` doesn’t exist yet, discovering it during compilation may be too late to schedule its creation. A developer’s old output can hide that omission until a fresh worker starts.

## What changed?

| Mechanism | Evidence | Limitation |
| --- | --- | --- |
| Modification timestamp | An input has a later recorded modification time than an output. | A copied or restored file can keep an older time. A newer timestamp needn’t mean different contents. |
| Content comparison | The [file hash](archives.md) differs. | Unchanged source bytes say nothing about a changed generator or language setting. |
| Cache key | An identifier built from the inputs and operation matches a previous result. | An omitted input can make two different operations look identical. |

P4’s `+m` [file type modifier](p4-types.md) preserves a file’s original modification time on sync. Don’t infer submission order from that time. Check the [revision](revisions.md) and the rule the build actually used.

[Checking incremental results](../game/incremental.md) · [Cache reuse](../concepts/cache.md) · [Build graph](../concepts/build-graph.md)

## References

- [MSBuild: Input and output timestamps](https://learn.microsoft.com/en-us/visualstudio/msbuild/incremental-builds?view=visualstudio)
- [GCC: -M and -MD dependency output](https://gcc.gnu.org/onlinedocs/gcc/Preprocessor-Options.html)
- [Ninja: Header dependencies and missingdeps](https://ninja-build.org/manual.html)
- [Bazel: Action cache and content-addressable storage](https://bazel.build/remote/caching)
- [P4 CLI: Preserve original modtime](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/file.types.synopsis.modifiers.html)
