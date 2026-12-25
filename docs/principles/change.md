---
tags: [Worked example, Operations, Builds]
defines: [blast radius]
---

# Changing a shared production system

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/principles/change.md)</span>

Before replacing a shared tool, identify who needs the old behavior, how to try the new version on a small scale and how to recover if the change fails halfway through.

## Limit the damage

Suppose a new importer writes a different format to a shared cache. Trying it on one worker limits how many workers run the new code. It doesn’t limit how many read the files it writes.

The **blast radius** is the extent of the harm a failure can cause. Follow shared outputs, credentials and configuration as well as deployments. In this example, one writer could affect every reader.

| Stage | Try | Check before expanding |
| --- | --- | --- |
| Isolated | Give the new importer a separate cache location. | Can it import representative assets and produce a playable build? |
| Mixed versions | In a disposable test area, have each version read the other’s outputs. | Does an incompatible entry get rejected and rebuilt, or silently reused? |
| Limited rollout | Move one project to the new format with separate storage. | Can the team switch back without relying on an unavailable service or a full studio rebuild? |

Isolation has a cost. A new cache can mean a surge in [work on misses](../game/cache-operations.md). Check capacity before moving the next group.

## Rehearse recovery

Switch the worker back after the new importer has written data. Verify the resulting package. If the new tool also rewrites source assets, restoring the executable alone won’t restore the old inputs. Keep a [recovery path](../rollback.md) for those files and check for edits made since the conversion.

## Retire the old path

Find consumers that don’t run every day, including release branches and external partners. A quiet week doesn’t establish that the old version is unused. Check what a supported patch build would need. Retain the ability to reconstruct it if required, even after ending routine support for the old service.

[General principles](index.md) · [Build system lifecycle](../game/build-system-sdlc.md) · [Software evolution](../concepts/software-evolution.md) · [Tool versions in use](../game/tool-releases.md)
