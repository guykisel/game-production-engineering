---
tags: [Worked example, Builds, Content]
---

# From source change to playable build

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/artifact.md)</span>

A [playable build](terms/build.md#which-build-was-that "Check the game and content that actually loaded, not just the job that finished.") provides evidence about a change only if the installed version contains that change and the session exercises it.

An icon looks right in the editor and wrong on one device. Rebuilding everything might fix it. It might also erase the evidence.

Start at the device and work backwards:

1. Which package and content version did the game load?
2. Which variant of the icon was in that package?
3. Which source image and target settings produced it?

Stop at the first mismatch. If the device loaded the wrong package, another [cook](game/content-builds.md) of the right image won’t help.

## Background

[Game code builds](game/code-builds.md) · [Game content builds and cooks](game/content-builds.md) · [Packaging and installing a game](game/packaging.md) · [Build targets and dependency graphs](concepts/build-graph.md)

## Related questions

- [When is a worker actually ready?](workspace.md)
- [Which work actually controls the finish time?](path.md)
- [What can we know before the build?](preflight.md)

<!-- AUTHOR NOTES · Domain · proposed, not copy
What does the recipient actually need beyond compiled code?

- Map source, assets, target transformations, staging, packaging, distribution and install. Define cooking as turning source content into target-ready data, not every build operation.
- Use a graph: some work runs in parallel and some is reused. A completed job doesn't imply the right artifact reached the device.
- Synthetic: An icon previews in the editor. The desktop package contains it; a second target selects another variant. Prove which variant was loaded.
- Push back: An editor-only experiment may need no package. Avoid imposing a release path on every question.
- Check: For one asset record the intended consumer, resolved target, version used and earliest stage that can observe a mismatch.
- Figure idea: A source asset splitting into editor preview and two target outputs. Label what each can establish.

Source leads (verify before citing):
- Epic · Packaging your project (UE 5.9): Build, cook, stage, package and optional deployment; example vocabulary, not universal.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/packaging-your-project
- Epic · Horde build automation (UE 5.9): Graphs, pools, workspaces and artifact transfers; describes capabilities, not results.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-build-automation-for-unreal-engine
-->
