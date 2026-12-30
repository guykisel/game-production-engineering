---
tags: [Reference, Workspaces, Collaboration]
defines: [revision, branch, commit, changelist, merge, branch tip]
---

# Revisions, branches and changelists

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/revisions.md)</span>

A **revision** identifies a recorded state. The unit matters: a file, a project snapshot and an installed [game](game.md "Here the game means the installed software, not the whole project.") can have different identifiers. A **branch** is a line of development. Its current end, or **tip**, can move while a build is running.

## Which version?

Two players see client 42 on the title screen. One hears a new warning and the other hears the old one. Before asking either person to reinstall, separate three records:

- **Input revision:** which source files went into the job? A [build run](build.md#which-build-was-that) can produce several outputs from one revision.
- **Installed package:** which output reached each device? A display label may be shared across platforms.
- **Active content and service:** which [content update](updates.md) loaded and which server answered? Either can change without replacing the client program.

For a [scheduled playtest](../game/internal-delivery.md#one-change-several-destinations), record the combination at launch and when the problem occurs. The launcher listing the next morning may already point somewhere else.

## Git commits

A Git **commit** records a snapshot of tracked content along with history information. A branch name normally points to a commit. A **merge** brings development histories together. A change committed on a feature branch needn’t be part of the main branch yet.

Suppose a job checks out commit A from `main`. A teammate adds commit B before the job finishes. Checking `main` afterward shows B. To reproduce what the job read, start with A and check for [other inputs in its workspace](../game/workspaces.md).

## Perforce P4 changelists

A **changelist** groups file changes. A pending changelist can have a number before any of its edits are submitted. A submitted changelist records the changes together. Each file also has its own revision numbers.

Suppose `door.png` changed in submitted changelist 120 and hasn’t changed since. Changelist 125 changed only a sound. For ordinary submitted history:

- `door.png#3` specifies the third revision of the file.
- `door.png@125` asks for the revision in effect just after change 125. Here it’s the one submitted in 120.
- `door.png@=125` asks specifically for the file in change 125. There’s no match in this example.

A change being available for review doesn’t tell you whether it reached the [shared line](../game/git-perforce.md) or [the build someone played](../working/builds.md).

[P4V and shelved changes](p4-shelves.md) · [Streams and integration](p4-streams.md) · [Head and have revisions](p4-sync.md)

## References

- [Pro Git: Branches in a nutshell](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell)
- [Git: Merge](https://git-scm.com/docs/git-merge)
- [P4: Changelists](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_change.html)
- [P4: File specifications and revision selectors](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/filespecs.html)
