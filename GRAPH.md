# Knowledge map

> [!WARNING]
> **Generated draft · needs rewrite**

Read left to right: established knowledge → game production system → worked example.
These are sample paths, not prerequisites. The [catalog](docs/concepts/index.md) links to the sources and each entry lists where it is used.

```mermaid
flowchart LR
    vcs[Version control] --> assets[Game version control]
    assets --> setup[First verified change]
    buildDeps[Build dependencies] --> code[Game code builds]
    buildDeps --> cook[Content builds and cooks]
    code --> time[Time to package]
    cook --> time
    path[Critical path] --> time
    queue[Queueing] --> farm[Game build farms]
    farm --> wait[Playtest deadline]
    ci[Continuous integration] --> checks[Integrating game changes]
    checks --> gate[Blocking a change]
    precision[Precision and recall] --> gate
```

## Adding material

1. **Could an existing reference explain the whole thing?** Link it from a short [concept entry](docs/concepts/queueing.md). Keep the assumptions that change the answer.
2. **What would a game team need to know beyond that?** Describe the inputs, outputs and boundaries of a [game system](docs/game/build-farms.md). Name the engine when behavior depends on it.
3. **Would a concrete decision make the distinction clearer?** Try a [worked case](docs/workers.md) where changing one fact changes the recommendation.

Working backwards is useful too. A question about a missed playtest might uncover a missing definition of worker eligibility. Fill the gap where it belongs and link both ways. No need to invent another article.

## Labels

The first tag is the page’s primary purpose. The remaining tags identify topics, independent of its place in the navigation. For example:

```yaml
---
tags: [Worked example, Capacity, Playtesting]
---
```

Use the [topic guide](docs/topics.md) for existing labels. Leave navigation pages untagged. Classify the main contribution, not every paragraph: recommendations in a worked example don’t make it a viewpoint. Mark hypotheses, evidence and recommendations where they appear. Draft status belongs in the separate warning.
