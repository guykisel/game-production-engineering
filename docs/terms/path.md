---
tags: [Reference, Systems, Workspaces]
defines: [path]
---

# Path

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/path.md)</span>

“The path changed” means little without the endpoints. A file may have moved, the order of operations may have changed or a player may have found another way through the level.

- **File path:** where the program looks. A [relative path](files.md) depends on a starting directory. In Perforce, [depot, client and local paths](p4-paths.md#three-names-for-one-file) can name the same file.
- **URL path:** the part such as `/game/42` in a [download address](network.md#reading-a-download-url). A service can generate the response without a matching folder on disk.
- **Graph path:** a sequence of connected [nodes](node.md). The [critical path](../concepts/critical-path.md) in a schedule controls the earliest finish under the model’s assumptions.
- **Gameplay path:** the route taken through an encounter. A test that follows the bridge never exercises the ferry.

Suppose moving a texture breaks only the ferry crossing. The file path explains why the texture can’t load. The gameplay path explains why the bridge test passed. Speeding up the critical path would only deliver that same incomplete answer sooner.
