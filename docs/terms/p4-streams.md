---
tags: [Reference, Workspaces, Collaboration]
defines: [P4 stream, stream spec, stream view, integration, resolve]
---

# P4 streams, imports and integration

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/p4-streams.md)</span>

A **P4 stream** describes a line of development, the paths it uses and how changes flow between related streams. P4 generates a [workspace view](p4-paths.md) from the stream specification. Inspect the stream rules before editing a generated mapping.

## Which paths belong to the stream?

Suppose two games use the same audio tools. The game team wants to work on its own sounds and use a known version of the tools. A stream can include both without treating them the same way.

| Path type | What it permits, subject to access and other stream rules |
| --- | --- |
| `share` | Sync and submit files and integrate changes with the parent. |
| `isolate` | Sync and submit in this stream, without that integration with the parent. |
| `import` | Sync files from another location without submitting to them through this path. An import can specify a changelist limit. |
| `import+` | Unlike `import`, allow submission to the mapped source. Other consumers may see the change. |
| `exclude` | Leave those files out of this stream’s view. |

If the tools stream has a new exporter but the game workspace still gets the old one, check the import path and its revision limit. A fresh sync can produce exactly the intended older version. Changing the import can affect everyone using the stream.

## Moving a fix between lines

**Integration** in P4 propagates changes between file histories. Suppose a release branch needs a sound fix already in the mainline. The team selects the source and destination, schedules the merge and **resolves** any outstanding choices about what the destination should contain. The resulting files still need to be checked and submitted. A clean merge can still leave the game using the wrong sound.

Check the destination’s [submitted history](revisions.md) and [the build that used it](../game/ci-workspaces.md). A source changelist alone isn’t evidence that the fix reached the release branch.

[File types and exclusive editing](p4-types.md) · [Overlapping game updates](../game/release-trains.md)

## References

- [P4 CLI: Stream Paths, ParentView and Remapped fields](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_stream.html)
- [P4 CLI: Stream-associated clients and StreamAtChange](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_client.html)
- [P4 CLI: p4 merge](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_merge.html)
- [P4 CLI: p4 resolve](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_resolve.html)
- [P4 CLI: File revision and integration history](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_filelog.html)
