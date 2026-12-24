# Purpose and scope

> [!WARNING]
> **Generated draft · needs rewrite**

When someone says “the [build](terms/build.md) is ready,” does that mean the code compiled, a package is available, or the requested version is on the test devices? Three people can give three different answers without disagreeing about what happened.

This guide brings together the working knowledge of **game DevOps and game production engineering**. It’s for people who build and run these systems and for the people who depend on them, from a technical artist waiting on a cook to a producer planning a playtest.

## What we’re trying to collect

Some of this knowledge lives in engine manuals. Some turns up in talks, articles and conversations when a team has to solve a particular problem. The aim here is to connect those pieces, explain the handoffs and give people a way to translate between teams’ vocabularies.

Start with what practitioners using different tools can broadly agree on. Where practices differ, describe the conditions that make each one reasonable. A [local definition](terms/index.md) is a reading aid, not a proposed industry standard.

## Where we draw the boundary

[DevOps](https://learn.microsoft.com/en-us/devops/what-is-devops) connects development and operations. The [Game DevOps community’s description](https://github.com/Game-DevOps/readme) includes build and test automation, version control, tools and infrastructure. We use **game production engineering** to put the whole process of making, testing and delivering a change in view. These names overlap. Neither implies a particular job title or department.

- How an artist gets a revised texture into a playable build belongs here. How to paint that texture belongs elsewhere.
- How a team verifies a live event before enabling it belongs here. Designing the game economy is a different subject.
- The cost of keeping a build service dependable belongs here, including which other work that investment displaces.

## What to expect

[References](concepts/index.md) point to existing explanations. [Game systems](index.md#game-production-systems) connect the pieces. [Worked examples](cases.md) test a decision against a specific set of assumptions. A [viewpoint](factory.md) makes an argument the reader is free to reject.

The guide is independent, incomplete and open to correction. A generated draft hasn’t yet had a human take responsibility for its wording or conclusions.

## Other useful starting points

- [Unreal Engine production pipeline](https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-your-production-pipeline-in-unreal-engine): engine-specific tooling and workflows.
- [AWS Games Industry Lens](https://docs.aws.amazon.com/wellarchitected/latest/games-industry-lens/cloud-game-development-cgd.html): infrastructure for distributed game development, from a cloud provider’s perspective.
- [Awesome Game Production](https://github.com/vhladiienko/awesome-game-production): a broader reading list for producers.
