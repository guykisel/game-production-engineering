---
tags: [Reference, Workspaces, Collaboration]
defines: [P4V, shelf, shelving, unshelving, pending changelist, submitted changelist]
---

# P4V, pending changes and shelved files

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/p4-shelves.md)</span>

**P4V** is Perforce’s visual client. Saving an asset, opening it for edit, shelving it and submitting it are different operations. A changelist number alone doesn’t tell another person which edits they can retrieve.

## Which sound did the reviewer hear?

Suppose an audio designer replaces a creak with a quieter recording. Another designer wants to try it before it reaches the rest of the team.

| State | What another person can retrieve |
| --- | --- |
| Saved locally, file open in a pending changelist | An ordinary sync still gets the submitted recording. A pending file list isn’t a backup of the edit. |
| Shelved | A copy of the selected work is on the server for authorized review. An ordinary sync still gets the submitted version. |
| Edited again after shelving | The workspace and shelf can contain different recordings under the same changelist number. |
| Submitted | The submitted revision is in the depot. Another workspace still needs the right mapping and revision to receive it. |

**Unshelving** brings shelved work into a workspace without submitting it. Check for local work first. For a build review, use an isolated workspace and record the base revision and the actual shelved inputs. A shelf can be replaced. A successful test of an earlier shelf doesn’t verify the later edit.

## What to check in P4V

- In the Pending view, distinguish the files open in the workspace from the shelved copies. Check that the sound and any [import settings](assets.md) needed to play it are both included.
- If the reviewer can’t find a submitted file, distinguish an icon for **not mapped** from one for **not latest**. The first points to the [view](p4-paths.md); the second concerns the [synced revision](p4-sync.md).
- Use **Diff Against** to choose the versions being compared. A byte difference alone won’t tell you which recording sounds right. Audition the matching game build.

If you only have the game launcher, ask for the review build and the scene where you can hear the change. You don’t need a source workspace to [confirm the intended result](../working/builds.md).

[Locking and exclusive edits](p4-types.md) · [Preflight checks](../preflight.md) · [What a CI job should record](../game/ci-workspaces.md)

## References

- [P4V: Shelve and unshelve files](https://help.perforce.com/helix-core/server-apps/p4v/current/Content/P4V/files.shelve.html)
- [P4V: Submit files](https://help.perforce.com/helix-core/server-apps/p4v/current/Content/P4V/files.submit.html)
- [P4V: File status icons](https://help.perforce.com/helix-core/server-apps/p4v/current/Content/P4V/using.icons.html)
- [P4V: Diff files and folders](https://help.perforce.com/helix-core/server-apps/p4v/current/Content/P4V/files.diff.html)
- [P4 CLI: Creating and replacing a shelf](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_shelve.html)
