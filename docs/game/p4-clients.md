---
tags: [Explainer, Workspaces, Capacity]
defines: [have list, partitioned workspace]
---

# Choosing a P4 workspace type for CI

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/p4-clients.md)</span>

P4 keeps a **have list**: the revisions it records as synced to a workspace. When many build clients sync large trees concurrently, updates to the shared `db.have` table can contend. A **partitioned workspace** moves that bookkeeping into a per-client table. It doesn’t split the project into smaller downloads.

[How P4 maps depot paths](../terms/p4-paths.md) · [How to check what’s on disk](../terms/p4-sync.md)

## Does the job need to open or submit files?

For conventional depots, the [P4 Server 2026.2 administration guide](https://help.perforce.com/helix-core/server-apps/p4sag/current/Content/P4SAG/performance.readonly.html) distinguishes these cases:

| Client `Type` | Have table | Journaled and recoverable have list? | Example |
| --- | --- | --- | --- |
| `writeable` | Shared | Yes | General-purpose workspace |
| `readonly` | Per client | No | Short-lived job that only syncs inputs |
| `partitioned` | Per client | No | Short-lived automation that opens or submits files |
| `partitioned-jnl` | Per client | Yes | Workspace that needs isolation and recoverable have-list state |

Writing build outputs to local disk is different from opening files for edit in P4. A job that compiles and uploads a package elsewhere might only need `readonly`. Client type doesn’t grant depot permissions.

## Setting up a worker

1. Confirm the deployed server version and recovery requirements. For all three per-client types, the P4 administrator configures `client.readonly.dir` on the **server** for the independent tables.
2. In the [client spec](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_client.html), set `Type` explicitly. Give each concurrent workspace its own client name and root. Map the required files with a stream or view.
3. Verify the saved spec and sync a known revision. Test a second sync and a replacement worker. Don’t pair an empty disk with a have list that says everything is present.
4. Retire disposable client records along with the workspaces. Check for outstanding work before cleanup.

If file transfer dominates, investigate [proxy placement](perforce.md) instead. Compare concurrent sync times and server contention before changing the whole fleet.

[CI workspace setup](ci-workspaces.md) · [Cold workers](../elastic.md)

**Source trail:** [Validation of build worker images](../sources/workers.md)

<!-- AUTHOR NOTES: Check version-specific support, replication and recovery in the deployed topology. Recovery column refers to have-list records, not unsaved edits or depot file durability. -->
