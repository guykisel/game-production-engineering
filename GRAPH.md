# Knowledge map

> [!WARNING]
> **Generated draft · needs rewrite**

Read left to right: established knowledge → game production system → worked example.
These are sample paths, not prerequisites. The [catalog](docs/concepts/index.md) links to the sources and each entry lists where it is used.

```mermaid
flowchart LR
    vcs[Version control] --> assets[Game version control]
    assets --> setup[First verified change]
    graph[Build dependencies] --> code[Game code builds]
    graph --> cook[Content builds and cooks]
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
