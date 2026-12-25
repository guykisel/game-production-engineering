# Purpose and scope

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/scope.md)</span>

Game production engineering covers the systems used to make, test, deliver and support games. This guide describes those systems for people who operate them and people who depend on them.

## Sources and terminology

Some of this knowledge lives in engine manuals. Some turns up in talks, articles and conversations when a team has to solve a particular problem. The aim here is to connect those pieces, explain the handoffs and give people a way to translate between teams’ vocabularies.

Start with what practitioners using different tools can broadly agree on. Where practices differ, describe the conditions that make each one reasonable. A [local definition](terms/index.md) is a reading aid, not a proposed industry standard.

## Engine and tool differences

Build steps, defaults and output files vary by engine, tool version, target platform and project settings. For example, a [content build](game/content-builds.md) may convert a texture during import or during a later cook. The engine guides linked beside each example describe the specific procedure. Check the version and configuration used by the project before applying it.

## Similar terms {#put-the-useful-check-first}

The same word can refer to different operations. For example, [build](terms/build.md) can mean a job, a step in that job or the package it produces. When the distinction changes the answer, a short note links to the other meaning.

## Why pick a definition?

If one person times “the build” until compilation finishes and another stops the clock when QA can play, they can spend an hour disagreeing about a number that both measured correctly.

We give those events different names so we can talk about the gap. Your team doesn’t need to rename anything. When quoting a tool or a source, we keep its vocabulary and explain how it maps to ours.

Some choices are deliberately arbitrary. Our [team size bands](terms/size.md) put 99 and 100 people in different groups. That’s convenient for comparison, not evidence that hiring one more person changes how a studio works. If the distinction matters, use the actual count and say who was included.

A term earns a page when two plausible meanings would change a decision. Otherwise a sentence where the term comes up is usually enough.

## Where we draw the boundary

[DevOps](https://learn.microsoft.com/en-us/devops/what-is-devops) connects development and operations. Here, **game DevOps** includes build and test automation, version control, tools and infrastructure. We use **game production engineering** to put the whole process of making, testing and delivering a change in view. These names overlap. Neither implies a particular [job title or department](terms/roles.md).

- How an artist gets a revised texture into a playable build belongs here. How to paint that texture belongs elsewhere.
- How a team verifies a live event before enabling it belongs here. Designing the game economy is a different subject.
- The cost of keeping a build service dependable belongs here, including which other work that investment displaces.

## What to expect

[References](concepts/index.md) define terms and link to sources. [Game systems](index.md#game-production-systems) describe how the parts work together. [Worked examples](cases.md) illustrate a result under stated assumptions.

The guide is independent, incomplete and open to correction. The AI-generated notice marks a page awaiting human review and acceptance.

See [how agents can help draft a page](sources/writing.md) and [how to read the evidence](sources/index.md#how-to-read-the-evidence). A human decides whether to accept the result.

[Suggest a correction or a new topic](https://github.com/guykisel/game-production-engineering/issues/new). If a definition doesn’t work in your context, a public counterexample helps. Please don’t post private material.

## Other useful starting points

- [Unreal Engine production pipeline](https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-your-production-pipeline-in-unreal-engine): engine-specific tooling and workflows.
- [AWS Games Industry Lens](https://docs.aws.amazon.com/wellarchitected/latest/games-industry-lens/cloud-game-development-cgd.html): infrastructure for distributed game development, from a cloud provider’s perspective.
- [Awesome Game Production](https://github.com/vhladiienko/awesome-game-production): a broader reading list for producers.
