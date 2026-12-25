---
tags: [Explainer, Workspaces, Delivery]
---

# Git and Perforce on build workers

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/ci-workspaces.md)</span>

Two jobs start five minutes apart. Both ask for “latest.” A submission lands between them. Now the game and the symbols you’re trying to debug it with might come from different revisions.

[Which revision does a branch or changelist identify?](../terms/revisions.md)

## Resolve once, then distribute the identity

| Decision | Git | Perforce P4 |
| --- | --- | --- |
| What should run? | Record the exact commit, including whether it’s a proposed merge or the branch tip | Record the stream or view and sync as of a submitted changelist |
| What if it’s a review? | Fetch the exact revision under review | Record the base and the specific shelved contents applied on top; a shelf can change |
| What can be omitted? | Check whether versioning needs tags or history, and whether submodules and large files are populated | Check that the view includes tools, dependencies and required assets, not just source |
| What can run concurrently? | Use separate working trees and output paths | Use separate client identities, workspace roots and output paths |

For example, [`actions/checkout`](https://github.com/actions/checkout) fetches a single commit by default. That can compile perfectly and still leave a versioning step without the history it needs. In P4, [syncing as of a change](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_sync.html) means getting the project state at that point, not just the files touched by that change.

For a P4 review build, compare the [shelved files](../terms/p4-shelves.md) with the base the job selected. A [stream import](../terms/p4-streams.md) can bring in tools from a different path at a limited revision. If a reused client reports no updates, [check the files on disk](../terms/p4-sync.md) before accepting the workspace as complete.

## Test reuse, not just setup

Build A, then B on the same worker. Pick a B that deletes or renames a file. Compare the resulting package with B on a fresh worker. Also try a cancelled A. A successful source update doesn’t prove the previous job’s generated files are gone.

For delivery, record which artifact passed verification. Rebuilding the same revision isn’t proof you got the same bytes.

[Git worktrees](https://git-scm.com/docs/git-worktree) · [P4 client types](p4-clients.md) · [Local workflows](git-perforce.md) · [Incremental builds](incremental.md)

<!-- AUTHOR NOTES: Cover representative checkout choices. Don’t prescribe a destructive cleanup command for a working directory of unknown ownership. -->
