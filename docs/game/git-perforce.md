---
tags: [Explainer, Workspaces, Collaboration]
---

# Git and Perforce at the workstation

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/git-perforce.md)</span>

In Git, checking out a branch selects it and updates tracked files as needed. In a Perforce editor integration, checking out a file may open it for editing.

[P4V: which copy can someone else retrieve?](../terms/p4-shelves.md) · [P4 paths and mappings](../terms/p4-paths.md)

Consider a shared Git remote and a conventional P4 depot. These are example workflows, not the only ones.

| Task | Git | Perforce P4 |
| --- | --- | --- |
| Get a working copy | Clone a repository and check out a revision | Define a client workspace and sync its mapped files |
| Change a file | Edit it, then stage the changes to include | Open it for edit in a pending changelist, then edit it |
| Record work before sharing | Commit to local history | Save locally; a pending changelist alone doesn’t upload the edited contents |
| Make work available for review | Push a branch to a shared remote | Shelve the files on the server |
| Publish to the shared line | Update the shared branch, often through a reviewed merge | Submit a changelist to the depot |

A [Git commit](../terms/revisions.md) can exist only on your laptop. A P4 pending changelist can have a number on the server while the only copy of your new scene is still on your workstation. Ask a second person to retrieve the actual bytes.

Opening a file for edit doesn’t necessarily lock out other editors. Check the [file type and locking policy](../terms/p4-types.md) before relying on exclusive access.

[Git local operations](https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F) · [Git staging](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository) · [P4 edit](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_edit.html) · [Shelve](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_shelve.html) · [Submit](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_submit.html)

[CI workspaces](ci-workspaces.md) · [Game assets](version-control.md) · [Partner access](partners.md)

<!-- AUTHOR NOTES: These steps are not command translations. Shelving is not equivalent to local history. Excludes distributed P4 and specialized Git hosting workflows. -->
