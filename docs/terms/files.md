---
tags: [Reference, Workspaces, Builds]
defines: [file system, directory, path, absolute path, relative path, file permission]
---

# File systems, paths and permissions

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/files.md)</span>

A **file system** organizes [files](file.md "Two files at the same relative location can contain different bytes.") in directories (folders). A **[path](path.md "A file location, not a chain of dependent tasks.")** tells a program where to look. An **absolute path** starts from a particular root. A **relative path** needs a starting location.

| Path | What it depends on |
| --- | --- |
| `D:/Game/Audio/hello.wav` | A Windows drive and folder layout. Another machine’s `D:` might contain different files. |
| `Audio/hello.wav` | The base folder the tool uses. It might be the project root, the folder containing a settings file or the [working directory](execution.md). |
| `//project/main/Audio/hello.wav` in P4 | A [depot path](p4-paths.md). The workspace mapping determines the corresponding local path. |

## Names and access

If a scene asks for `Audio/Hello.wav` but the file is `Audio/hello.wav`, a case-insensitive lookup can succeed where a case-sensitive lookup fails. Check the spelling stored in the project and in the actual [workspace](worker.md). Case behavior can vary even between directories on the same operating system.

**Permissions** determine which operations an identity can perform. A build account might be able to read a source file but unable to create the converted output. Permission to read from a depot doesn’t grant write access to a local folder or a network share.

For a failed import, keep the original error, requested operation and resolved path in the approved diagnostic record. Compare them under the identity that ran the job. Opening a similarly named file as a different user answers a different question.

[Partner access](../game/partners.md) · [P4 file types and open state](p4-types.md)

## References

- [Microsoft: Naming files, paths and namespaces](https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file)
- [Microsoft: Directory case sensitivity](https://learn.microsoft.com/en-us/windows/wsl/case-sensitivity)
- [Microsoft: File security and access rights](https://learn.microsoft.com/en-us/windows/win32/fileio/file-security-and-access-rights)
- [Python pathlib: Working with filesystem paths](https://docs.python.org/3/library/pathlib.html)
