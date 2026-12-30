---
tags: [Reference, Workspaces, Builds]
defines: [tool]
---

# Tool

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/tool.md)</span>

“Update the export tool” could mean a menu command, the program it starts or the library that program loads. Start with the part that produced the incorrect file.

## One button, two exports

An artist and a build worker both export the same animation. The artist uses an editor extension. The worker invokes a command directly. The two exports differ. Compare:

1. The source asset and its [import settings](assets.md).
2. The actual [executable and arguments](execution.md), working directory and selected settings.
3. The [libraries](libraries.md) loaded by each process and the output the next step read.

If both use the same exporter but the editor supplies a different frame range, reinstalling the exporter won’t align the results.

A **toolchain** is a set of tools used together, such as a compiler and linker. A **tool release** identifies what someone published. [Check which version ran](../game/tool-releases.md) before assuming every person and machine received it.
