# Knowledge map

> **AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/GRAPH.md)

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
    goal[Goal Question Metric] --> service[Build farm indicators]
    service --> off[Farm shutdown]
    cost[Unit cost] --> farm
    farm --> spend[Cutting the budget]
    limits[Constraints] --> farm
    farm --> bottleneck[Moving the bottleneck]
```

## Explore actual links

For a small map, start with a page and its incoming and outgoing neighbors. From the repository root with the [preview environment](README.md) active, redirect the report to a disposable file outside `docs/`:

```sh
python -X utf8 tools/guide.py graph docs/game/build-farms.md > farm.gexf
python -X utf8 tools/guide.py graph > guide.gexf
python -X utf8 tools/guide.py graph --external > references.gexf
```

Open the file in [Gephi Desktop](https://docs.gephi.org/desktop/User_Manual/Import/GEXF_File_Format/) or read it with [NetworkX](https://networkx.org/documentation/stable/reference/readwrite/generated/networkx.readwrite.gexf.read_gexf.html). Neither is needed to generate the file or build the site. The export uses GEXF 1.2 for compatibility with both readers.

- `links` runs from an article to another article it links to. Repeated links to different sections count once. The small map retains links between the selected neighbors.
- `defines` runs from a page to an exact term in its [definition metadata](EDITING.md). Two labels defined on the same page need not be synonyms. A page may explain a term without declaring it.
- With `--external`, `references` runs from a page to each distinct HTTP or HTTPS link in its rendered Markdown, excluding draft notices. The exporter keeps fragments and query strings and makes no requests. Use `sources` for the same external pairs as tab-separated text across the guide.

If two articles point to one study, follow the links to see which results they use. Two URLs might also describe the same study. The graph doesn’t establish independence, support for a claim or whether a link still works.

A link can lead to an example, a contrast or a reference. It doesn't establish a prerequisite. To investigate a possible gap, run `python -X utf8 tools/guide.py suggest docs/game/build-farms.md` and check the wording before adding a link. The export excludes guesses and review status. Delete generated files after inspection. Rebuild from Markdown rather than editing the graph.

## Adding material

1. **Could an existing reference explain the whole thing?** Link it from a short [concept entry](docs/concepts/queueing.md). Keep the assumptions that change the answer.
2. **What would a game team need to know beyond that?** Describe the inputs, outputs and boundaries of a [game system](docs/game/build-farms.md). Name the engine when behavior depends on it.
3. **Would a concrete decision make the distinction clearer?** Try a [worked case](docs/workers.md) where changing one fact changes the recommendation.

Working backwards is useful too. A question about a missed playtest might uncover a missing definition of worker eligibility. Fill the gap where it belongs and link both ways. No need to invent another article.

## Editorial decisions

A reader should be able to land on any page, learn one useful thing and leave. Put the main fact or distinction in the first paragraph. Link prerequisite terms instead of making the reader complete a sequence. Keep drafts short enough to rewrite. Split a page when its parts would be useful independently, not because it hit a word count.

| Proposed material | Where it belongs |
| --- | --- |
| General explanation of continuous integration | A short [reference](docs/concepts/ci.md) pointing outwards |
| Several meanings of “live service” | A [terminology entry](docs/terms/operations.md) defining local usage and its limits |
| What an editor build can establish about a shipping build | A [game-specific explainer](docs/game/code-builds.md) |
| A calculation showing when a new worker changes a deadline | A [worked example](docs/workers.md) with stated assumptions |
| Operating a build pipeline as a service | An explanation of availability, responsibility and recovery |

A synthesis essay is a route through existing material, not a gate to it. A reader who knows game builds might need service operations explained. A service engineer might need the opposite. Avoid assumptions about either reader’s background.

The [reference catalog](docs/concepts/index.md) gives each concept, term page and source trail a short explanation and reason to read. The [glossary](docs/glossary.md) gives quick meanings, not full articles. Add a catalog entry with a new reference. Add glossary entries when a reader might reasonably need a word explained. Link both to the same page.

## Evidence and voice

- Prefer a primary source for a factual claim. Link it where the reader can see it. Say which product, version or population it covers when that changes the answer. A vendor manual shows what a tool can do; it doesn’t establish how common the practice is.
- Distinguish an observation from a model, a hypothetical example and a judgment. State what would change the answer. A worked example can establish a possibility without estimating how often it happens.
- [Give the answer first](EDITING.md#article-openings), including any condition that makes it unsafe or wrong. Explain meaningful alternatives when they change the action.
- For tool advice, [start with the cheapest useful check](EDITING.md#before-recommending-an-optimization-tool). Give the method and explain when another change would help more.
- For an investment argument, compare the next change with an alternative, including doing nothing. Count maintenance, operation and displaced work. For an engineering change, say what to measure and what could get worse.
- Prefer a concrete puzzle over a claim about what an entire industry gets wrong. Use plain language, preserve each author’s voice and stop when the point is clear. A figure should explain a distinction the reader might otherwise miss.
- Treat practitioner observations as research leads. Look for independent public engineering reports, talks, incident reviews and issue discussions that document the same mechanism. Cite what happened, the setting and any relevant follow-up. Distinguish a reported symptom from a verified cause, and a documented case from a prevalence claim. Several retellings of one incident are one example.
- Put reusable public evidence and open research questions in [source trails](docs/sources/index.md). Link back to the guide, point to a precise page or code revision where possible, and distinguish a reviewed deck from an abstract. Keep unpublished material out.
- Use public sources or independently invented examples. Never disguise a workplace incident or imply employer endorsement. The entire repository is public, including comments, pull requests and history.

## Project context

Use the [terminology guide](docs/terms/index.md) for scope. Link the first relevant use of an ambiguous term. A good entry gives the local meaning, alternatives, a boundary case and a public source. Distinguish a different spelling from a different concept. Include project characteristics only when they change the reasoning.

## Labels

The first tag is the page’s primary purpose. The remaining tags identify topics, independent of its place in the navigation. For example:

```yaml
---
tags: [Worked example, Capacity, Playtesting]
---
```

Use the [topic guide](docs/topics.md) for existing labels. Leave navigation pages untagged. Classify the main contribution, not every paragraph: recommendations in a worked example don’t change its main purpose. Mark hypotheses, evidence and recommendations where they appear. Draft status belongs in the separate draft notice.

See [the editing workflow](EDITING.md) for optional definition aliases, source discovery and whole-guide review. [Rights and credits](RIGHTS.md) distinguishes citing a work from reproducing it.

## Reviewing a metric or cost claim

Name the customer, decision, population, denominator, time window and counterexample. Would shutting down the service improve the number? Would a stronger check look worse? Separate an observed job status from the result the user needed. Keep avoided spending, machine time, active human effort and elapsed delay in their own units. Explain what would change the recommendation.

## Resolving conflicting terminology

Start with a sentence two practitioners could read differently. Find public examples of the competing meanings, preferably from the tools or communities that use them. Are these synonyms, different scopes, or different things? Preserve the original meanings, choose the least ambiguous wording for this guide and show one consequence of confusing them. See [build](docs/terms/build.md).

Link the first useful occurrence on each page. A term deserves its own entry when it affects a decision or connects several pages. Otherwise a brief explanation in place will do. Don’t make a reader follow five links to understand a sentence.

## Quick review for a substantive change

- Can a reader from an adjacent discipline understand the main distinction without reading the rest of the guide?
- Which sentence depends on a source, which follows from an example and which is a recommendation?
- Would another engine, workload or production phase change the answer? State the condition, narrow the claim or add a counterexample.

A typo fix needs none of this ceremony.

## Further reading on organization

- [SEBoK’s structure](https://sebokwiki.org/wiki/Structure_of_the_SEBoK) and [glossary](https://sebokwiki.org/wiki/Glossary_of_Terms) are models for connecting established knowledge, adjacent disciplines and competing definitions. This project has no comparable standards mandate or formal review body.
- [Red Hat’s modular documentation guide](https://redhat-documentation.github.io/modular-docs/) describes self-contained units that can serve multiple reading paths.
- [Diátaxis](https://diataxis.fr/) distinguishes looking something up from trying to understand it. This guide also needs to separate examples from viewpoints.
- [W3C SKOS Primer](https://www.w3.org/TR/skos-primer/) describes preferred labels, alternative labels, scope notes and related concepts. Plain Markdown links are enough for our purposes.
- [W3C: linking to definitions](https://www.w3.org/WAI/WCAG22/Techniques/general/G55) gives examples of putting definitions within reach without repeating them everywhere.
