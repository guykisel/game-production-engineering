---
tags: [Reference, Workspaces, Content]
defines: [file]
---

# File

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/file.md)</span>

Two artists open `door.png` and see different images. They may be using the same name for different files, different copies of the same revision or different interpretations of identical bytes.

| Claim | A way to check it | What remains open |
| --- | --- | --- |
| Same location | Resolve the [path](path.md) from each tool’s working directory. | Another process could replace the contents between reads. |
| Same recorded file | Compare repository, file identity and [revision](revisions.md). | Local edits or checkout conversions can change the working copy. |
| Same bytes | Compare the two files byte for byte. | Import settings or color interpretation may differ. |
| Same asset | Inspect the [asset identifier](assets.md#identity-and-contents) stored in the scene. | The asset can keep its identity across edits. |

For a missing door texture, first ask which image the scene refers to. For a corrupted download, start with the bytes received. For an unexplained difference after checkout, compare [file conversion rules](https://guykisel.github.io/knowledge/policy/).
