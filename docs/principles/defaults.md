---
tags: [Explainer, Workspaces, Collaboration]
defines: [golden path]
---

# Supported defaults and self-service

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/principles/defaults.md)</span>

A project that needs a particular exporter version can declare it once. The editor can select that version when the project opens and show which one it selected. Each artist no longer has to remember which version goes with which branch.

A **golden path** is a supported way to complete a common task. [Spotify’s account](https://engineering.atspotify.com/2020/08/how-we-use-golden-paths-to-solve-fragmentation-in-our-software-ecosystem) describes how teams documented recommended ways to build software. A studio can also put the recommendation in a project template, a launcher or the tool itself.

## Defaults and exceptions

Suppose a project needs exporter 2.4 and its release branch still needs 2.3. Choosing the newest installed version would make the normal development case easy and the release case unreliable.

- **Normal use:** resolve the tool from the open project and branch. Show the active version and where the setting came from.
- **Missing version:** offer the approved installation route. If no compatible version is available, explain what’s missing before writing any files.
- **Investigation:** let an authorized user try a different version in an isolated output directory. Mark the result and keep the override out of the next ordinary export.

A preference for yesterday’s experiment can become [hidden state](../game/tool-releases.md). Switch branches and reopen the editor to check what actually runs. Test whether the command-line export makes the same choice.

## Test self-service

Ask someone who rarely exports an asset to try it with normal permissions. Observe where they have to consult a colleague, copy a path or guess which version ran. Try again when the preferred version is missing.

If the operation still needs approval, allow the requester to prepare and inspect the result, see who can approve it and follow its status. Self-service needn’t include authority to publish.

Count [failed and abandoned attempts](../practice/before-support.md) as well as completed exports. Fewer requests to the tools team might mean people have learned to ask the artist sitting next to them.

[Jakob Nielsen’s usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) describe error prevention, recognition rather than recall and user control. These are design prompts. The export test checks how well a particular default works.

[Sources on supported workflows](../sources/tools.md#supported-workflows-and-automation) · [General principles](index.md) · [Pipeline usability](../game/pipeline-usability.md) · [Interfaces for automation](interfaces.md)
