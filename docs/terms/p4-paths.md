---
tags: [Reference, Workspaces, Content]
defines: [Perforce P4, P4, depot, depot path, client view, client root, P4 workspace]
---

# Perforce P4 depots, workspace views and paths

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/p4-paths.md)</span>

In **Perforce P4**, a **depot** stores versioned files. A **workspace** (also called a client) has a name, a local root folder and a **view** that maps depot paths to workspace paths. A file can exist in the depot without being mapped into a particular workspace.

## Three names for one file

Suppose the workspace is named `art_7`, its root is `D:/Work`, and its view contains this mapping:

```text
//project/main/Content/... //art_7/Game/Content/...
```

The `...` wildcard can cover several directory levels. With just that mapping, the sound has these names:

| Name | Example |
| --- | --- |
| Depot path | `//project/main/Content/Doors/Open.wav` |
| Client path | `//art_7/Game/Content/Doors/Open.wav` |
| Local path | `D:/Work/Game/Content/Doors/Open.wav` |

The first two both start with `//`. The second names a workspace, not a new copy in another depot. Another artist can use a different root folder for the same depot file.

## What does `p4 where` tell you?

In the intended workspace, `p4 where //project/main/Content/Doors/Open.wav` reports the mapping. It doesn’t check that the file exists. With multiple mappings, inspect exclusions as well as inclusions. If you use a [stream](p4-streams.md), its rules help determine the view.

If the game can’t find the sound, compare the expected local path with the mapping before asking someone to sync again. If you don’t have P4 access, send the scene name, what you heard and the [version you tried](../working/builds.md). The person checking the workspace needs to know which version to investigate.

[What actually synced](p4-sync.md) · [File paths and permissions](files.md) · [Git and P4 at the workstation](../game/git-perforce.md)

## References

- [P4 CLI: Views and mapping rules](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/views.html)
- [P4 CLI: p4 where](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_where.html)
- [P4 CLI: Client root and view](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_client.html)
