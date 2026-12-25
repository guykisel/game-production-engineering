---
tags: [Reference, Workspaces, Builds]
defines: [P4 sync, head revision, have revision, opened file]
---

# Perforce P4 sync, have revisions and local files

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/p4-sync.md)</span>

A **sync** normally brings files into a [P4 workspace](p4-paths.md) and updates the server’s record of the revisions there. The **head revision** is the latest depot revision of a file. The **have revision** is the revision P4 records for that workspace. Neither is a fresh inspection of the disk.

The full record for the workspace is its [have list](../game/p4-clients.md). An **opened file** has a pending action in P4, such as edit or delete. Opening a file to listen to it in an audio player doesn’t by itself open it for edit in P4.

## One missing sound on a build worker

Suppose a worker used to have revision 7 of `Open.wav`. The build directory was replaced, but the job reused the same P4 client name. P4 can still report revision 7 even if the file is gone. A preview of a sync to that revision may show no transfer needed.

These are inspection commands for a conventional P4 workspace. Confirm the server, client and [mapping](p4-paths.md) first. Run them against the affected file, not an entire depot.

```text
p4 where //project/main/Content/Doors/Open.wav
p4 have //project/main/Content/Doors/Open.wav
p4 fstat -T headRev,haveRev,action //project/main/Content/Doors/Open.wav
p4 diff -sl //project/main/Content/Doors/Open.wav
```

| Result | Interpretation |
| --- | --- |
| `where` shows a mapping | The file has an expected location, not necessarily a local copy. |
| `have` reports `#7` | P4 records revision 7 as synced. The job might deliberately request an older revision than head. |
| `fstat` shows an `action` | The file is open in this workspace. Find out whether the job expects an edit, shelf or deletion. Preserve local work. |
| `diff -sl` reports `missing` | An unopened file expected in the workspace is absent. This comparison also distinguishes `same` and `diff` for unopened files. |

Don’t interpret an omitted result or an access error as `same`. For a reproducibility check, compare a separate fresh workspace at the intended [changelist](revisions.md). Keep the failing one intact until you know which files were local changes.

## Checking a build’s inputs

Record the client view, requested revision, any shelved changes applied and the input files the tool read. A job might read a previous export outside the mapped tree. In a stream workspace, also check whether the client uses `StreamAtChange` to select a historical view.

[CI workspace reuse](../game/ci-workspaces.md) · [P4 client types](../game/p4-clients.md) · [Clean builds and clean workspaces](clean.md)

## References

- [P4 CLI: Sync and preview mode](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_sync.html)
- [p4 have: recorded revisions](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_have.html)
- [p4 fstat: headRev, haveRev and action](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_fstat.html)
- [p4 diff: -sl for unopened files](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_diff.html)
- [Client specification and StreamAtChange](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_client.html)
