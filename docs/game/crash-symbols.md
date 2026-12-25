---
tags: [Explainer, Builds, Verification, Operations]
defines: [symbolication, debug symbols, stack trace, crash symbols]
---

# Missing symbols in a native crash report

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/crash-symbols.md)</span>

If a crash report shows addresses instead of function names, identify the executable or library for one unreadable frame. Check whether the reporting system has matching debug information for that exact file.

A **stack trace** lists calls active on a thread. Each entry is a frame. **Symbolication** translates instruction addresses into names and, when available, source locations. It can tell you where the game stopped. A fault earlier in the session may have caused the crash.

## One unreadable library

Suppose a playtest report shows `HarborGame!LoadLevel` followed by `AudioBridge+0x1840`. The first frame has a name. The second gives an offset into a library. A successful symbol upload for the game executable says nothing about that library.

[Sentry’s native event details](https://docs.sentry.io/platforms/native/data-management/debug-files/identifiers/) list loaded images and their debug identifiers. Here an image means a loaded executable or library. Compare the library’s identifier with the debug file retained by the build that produced it. The [Sentry CLI reference](https://cli.sentry.dev/commands/debug-file/) describes `sentry debug-file check <path>` for inspecting a file locally.

| Observation | Next check |
| --- | --- |
| The report lists a different identifier from the archive | Trace the [installed package](../trace.md) and the exact library it shipped. A hotfix may have replaced just that library. |
| The identifiers match but the service has no file | Check the upload result, destination and whether the reporting service can still retrieve the file. |
| Function names appear but file and line numbers don’t | Check what information the build retained. A symbol table alone may be all that was provided. |
| The report contains no usable frames | Check how the crash was captured. Debug files can’t supply a missing record of the thread’s state. |

## What the build must retain

Keep the package identity, architecture, loaded module identifiers and location of the matching debug files together. Include libraries supplied by other teams. If a vendor keeps its own symbols, establish what identifier and evidence it needs for an investigation. Check access and retention before deleting old build outputs.

- **Windows:** [Visual Studio requires matching PDB files](https://learn.microsoft.com/en-us/visualstudio/debugger/specify-symbol-dot-pdb-and-source-files-in-the-visual-studio-debugger?view=vs-2022). Rebuilding the same revision doesn’t establish that a new PDB matches the old binary.
- **Android native code:** [Android’s release build settings](https://developer.android.com/build/include-native-symbols) distinguish `SYMBOL_TABLE` for function names from `FULL` for names, files and line numbers. Check the setting and what the input libraries contained.
- **Unreal Engine:** If no report arrived at all, first check the [packaged game’s Crash Reporter configuration](https://dev.epicgames.com/documentation/en-us/unreal-engine/crash-reporting-in-unreal-engine). Symbol upload and crash collection are separate steps.

## Check a release candidate

Use an approved test report from the exact [installed build](test-packaging.md). Pick a frame from the executable and another from a shipped library. Verify what a responder can resolve using the retained files, without access to the original build worker. Record which modules remain unreadable.

[Debug files can expose source paths](https://docs.sentry.io/platforms/native/data-management/debug-files/file-formats/). Bundling source text is a separate decision. Review what can leave the build environment before uploading either.

[Missing failure events](failure-events.md) · [Rebuilding an old release](offline-builds.md) · [Launch failure after successful packaging](../role/index.md#example-successful-package-launch-failure)
