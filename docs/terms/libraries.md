---
tags: [Reference, Builds, Delivery]
defines: [linker, linking, library, static library, shared library, dynamic library, DLL, symbol]
---

# Linking, libraries and loading

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/libraries.md)</span>

A **library** provides code or data that other programs can use. A **linker** connects references in [compiled files](compilation.md) to the definitions that supply them. A **symbol** is a name used to identify something such as a function or variable in those files.

Suppose a game calls `PlayCreak`. The compiler accepts the call because it has seen the function’s declaration. Where does the implementation come from?

- **Static linking:** the linker can take the required object files from a static library and incorporate their code into the output. The player doesn’t need that archive to run the game.
- **Dynamic linking:** a separate shared library supplies the implementation. The system may load it at launch or when a feature first needs it. A Windows dynamic-link library is a **DLL**.

## Three failures with different remedies

| Symptom | First distinction to check |
| --- | --- |
| Compiler doesn’t recognize the function | Was its declaration visible when this file was compiled? |
| Linker reports an unresolved external symbol | Did the link include a matching definition or the right information for importing it? Check the target and function signature. |
| Game launches on the developer’s machine but reports a missing DLL on a test device | Did the [installation](../role/index.md#example-successful-package-launch-failure) supply the required runtime library and its dependencies? |

A library with the right filename can still be for the wrong processor or lack the function this version needs. [Debug symbols](../game/crash-symbols.md) help interpret a crash. They don’t supply missing executable code.

## References

- [GCC: Link options and library search](https://gcc.gnu.org/onlinedocs/gcc/Link-Options.html)
- [Microsoft: Linker tools error LNK2019](https://learn.microsoft.com/en-us/cpp/error-messages/tool-errors/linker-tools-error-lnk2019?view=msvc-170)
- [Microsoft: DLLs and static linking](https://learn.microsoft.com/en-us/cpp/build/dlls-in-visual-cpp?view=msvc-170)
