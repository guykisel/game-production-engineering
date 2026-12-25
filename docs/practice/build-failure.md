---
tags: [Explainer, Builds, Verification, Operations]
defines: [differential diagnosis, build failure analysis]
---

# Differential diagnosis of a failed build

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/practice/build-failure.md)</span>

If you received a failure notification, first check [whether the job examined your change](../working/blocked.md). If you can’t open the job, share the approved link with the team responsible, say what’s blocked and give the next deadline. You don’t need to reproduce a failure on a machine you can’t access.

Find the failed attempt and the output it was supposed to produce. Preserve its records before retrying. A **differential diagnosis** lists plausible explanations and the observations that would help distinguish them.

Suppose the last line says `Packaging failed: missing Harbor.bundle`. The packager expected a file containing the harbor level. The message tells you where the file was needed. It doesn’t tell you where it went missing.

## Follow the missing file

Start with the package job’s input list. Match the [target, input revision and attempt](../trace.md) for each record. When one attempt consumes another’s output, check that handoff explicitly. A manifest is a list of files a step expects or reports producing.

| Possible explanation | What to look for | What would change the investigation? |
| --- | --- | --- |
| This target shouldn’t include the harbor | Compare the release requirements with the selected [packaging profile](../game/packaging.md). | If the harbor is intentionally absent, check why the package still requires it. |
| The [cook](../game/content-builds.md) didn’t produce the bundle | Check the cook’s completion record and output manifest. | If the manifest lists the bundle, check whether the file actually reached storage. |
| Publication failed | Compare the producer’s file digest (a checksum) with the digest of the stored [artifact](../artifact.md). | A matching object at the requested location shifts attention to retrieval. |
| The package job requested a different output | Compare its requested object ID with the producer’s published ID. | If the IDs match, check the download result and local path. |
| The worker lost the file after download | Compare the verified download with the packager’s input directory and any cleanup record. | If the file is still there, check the path, letter case and access under the account running the tool. |

A missing manifest leaves the producer’s result unknown. If the [worker stopped](../terms/failure.md) before reporting, ask the scheduler how the task ended. If people routinely have to reconstruct this sequence, have the job [link the records by attempt](../principles/work.md#collect-once-use-where-needed) before its worker disappears. A second failure while uploading diagnostics can obscure the first one.

## One run, two attempts

In this example, attempt 1 published object `H17` with the bundle. Attempt 2 requested `H16`. The store reports that `H16` doesn’t exist. The package step then reports a missing file.

The confirmed difference is the object ID. Check which record supplied `H16` to the package job. Rebuilding the level would not explain that selection. If the release plan actually specified `H16`, investigate its availability instead. The newest object isn’t necessarily the right one.

## Check version control contents and history

Read the packaging rule and profile at the revision the job actually used. A branch tip can move while the job waits. Check the [worker’s checkout](../game/ci-workspaces.md) for a proposed merge, a shelf applied on top of the base, or a missing file. Compare the tracked profile with the generated manifest and the actual request. A command-line override can change the selection without changing a tracked file.

For example, suppose Git tags `passed` and `failed` identify comparable inputs. These read-only checks answer different questions:

```sh
git show failed:Build/Handheld.ini
git diff passed failed -- Build/Handheld.ini
git log -p -G 'BundleSource' passed..failed -- Build/Handheld.ini
```

[Show](https://git-scm.com/docs/git-show) reads the stored file. [Diff](https://git-scm.com/docs/git-diff) compares the two states. [Log with `-G`](https://git-scm.com/docs/git-log) finds changes with matching added or removed lines in that history range. A setting can change and then revert, leaving no difference at the endpoints. A shallow checkout may lack the history needed for this check.

With Perforce, [p4 describe](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_describe.html) shows the files in a submitted changelist. [p4 print](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_print.html) reads a specified depot file revision. A file can affect the build without appearing in the triggering changelist.

For example, suppose the last good job synced at submitted change 120 and the first bad one at 125. For a conventional depot path, these read the profile as it stood at each point without changing your workspace:

```text
p4 print -q //project/main/Build/Handheld.ini@120
p4 print -q //project/main/Build/Handheld.ini@125
```

Use the [depot path mapped by each job](../terms/p4-paths.md). The [selector `@125`](../terms/revisions.md#perforce-p4-changelists) can return a file last modified in an earlier change. `@=125` asks a different question. Check for [local edits](../terms/p4-sync.md) or a [shelf](../terms/p4-shelves.md) before concluding the job read the submitted version.

If the approved profile specified H17 but the generated manifest selected H16, investigate the generation step and its inputs. The last person to edit the profile didn’t necessarily cause the failure.

## Scope and recovery

If several unrelated changes fail on the same worker image, compare against an unaffected pool and [check the scope of the incident](../incidents.md). A common image is a lead. The jobs might also share a storage service.

Record what failed, which evidence rules out an explanation and the next check. If it’s safe to run the job again, preserve [both attempts](../role/retries.md). A passing retry can restore delivery without explaining the failure.

[Failure events across tools](../game/failure-events.md) · [Agent-assisted investigation](../agent-triage.md) · [Writing a useful diagnostic](../diagnosis.md) · [Evidence and limitations](../sources/failures.md)
