---
tags: [Reference, Workspaces, Content]
defines: [P4 file type, typemap, exclusive open, file lock, binary file, text file]
---

# P4 file types, typemaps and locking

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/p4-types.md)</span>

A P4 **file type** tells the server and client how to handle a file. The base type describes the content. Modifiers add behavior. For example, `binary+l` means binary content with exclusive opening for edit.

## Text and binary files

A **text file** represents characters using an encoding. A **binary file** here means a file the tools should handle as a sequence of bytes without text conversion. P4 can translate line endings for `text` files according to the workspace settings. A recording or compressed texture normally needs its bytes preserved.

Identical text can therefore occupy different numbers of bytes on two machines. If a package recipe hashes local files, check line endings before blaming a [cache](../concepts/cache.md) for two different keys.

## Opening, locking and submitting

| Mechanism | What happens to the other artist? |
| --- | --- |
| Open a file for edit, without exclusive opening | Another artist may also open it. The changes may need to be resolved later. |
| `+l` (lowercase L) | Another user can’t open the same file for edit while it’s exclusively open. |
| `p4 lock` | Prevents others from submitting changes to the locked file. This alone doesn’t prevent them from opening it for edit. |

The distinction matters for a scene that can’t be merged reliably. Preventing submission after two artists have worked all day doesn’t prevent the duplicate work. A lock also doesn’t preserve someone’s unsubmitted edits.

## A typemap is a default

A **typemap** maps filename patterns to types for newly added files. Changing the table doesn’t retype existing files. If two similar assets behave differently, compare their recorded types, not just their extensions. `p4 fstat` reports the head type in `headType`; check the [specific revision](revisions.md) if you’re investigating an older build.

Before requesting a lock change, identify the workspace that has the file open and coordinate with its owner. Someone may still be working on it.

[Asset references](assets.md) · [Game version control](../game/version-control.md)

## References

- [P4 CLI: Base file types](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/file.types.synopsis.base.html)
- [File type modifiers including +l and +m](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/file.types.synopsis.modifiers.html)
- [p4 typemap: defaults and overrides](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_typemap.html)
- [p4 lock: submission locks](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_lock.html)
- [p4 opened: files open in workspaces](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_opened.html)
- [p4 fstat: revision and open fields](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_fstat.html)
