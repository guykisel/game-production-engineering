# Purpose and scope

> [!WARNING]
> **Generated draft · needs rewrite**

When someone says “the [build](terms/build.md) is ready,” does that mean the code compiled, a package is available, or the requested version is on the test devices? Three people can give three different answers without disagreeing about what happened.

This guide brings together the working knowledge of **game DevOps and game production engineering**. It’s for people who build and run these systems and for the people who depend on them, from a technical artist waiting on a cook to a producer planning a playtest.

## What we’re trying to collect

Some of this knowledge lives in engine manuals. Some turns up in talks, articles and conversations when a team has to solve a particular problem. The aim here is to connect those pieces, explain the handoffs and give people a way to translate between teams’ vocabularies.

Start with what practitioners using different tools can broadly agree on. Where practices differ, describe the conditions that make each one reasonable. A [local definition](terms/index.md) is a reading aid, not a proposed industry standard.

## Put the useful check first

Sometimes the fastest way to answer is to find out which delay matters. Don’t make someone who already knows the cause hunt for the fix.

“How do I speed up C++ compilation?” might mean “I want to try my edit sooner” or “QA needs a playable build before lunch.” A compiler improvement could help with one and make no difference to the other.

That’s the [XY problem](concepts/xy-problem.md) when the proposed fix hides the original goal. We try to name a couple of things the question might be overlooking, then answer it. You might already have [the measurements that point to compilation](game/profiling-builds.md).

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

[References](concepts/index.md) point to existing explanations. [Game systems](index.md#game-production-systems) connect the pieces. [Worked examples](cases.md) test a decision against a specific set of assumptions. A [viewpoint](factory.md) makes an argument the reader is free to reject.

The guide is independent, incomplete and open to correction. A generated draft hasn’t yet had a human take responsibility for its wording or conclusions.

See [how agents can help draft a page](sources/writing.md) and [how to read the evidence](sources/index.md#how-to-read-the-evidence). A human decides whether to accept the result.

[Suggest a correction or a new topic](https://github.com/guykisel/game-production-engineering/issues/new). If a definition doesn’t work in your context, a public counterexample helps. Please don’t post private material.

## Other useful starting points

- [Unreal Engine production pipeline](https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-your-production-pipeline-in-unreal-engine): engine-specific tooling and workflows.
- [AWS Games Industry Lens](https://docs.aws.amazon.com/wellarchitected/latest/games-industry-lens/cloud-game-development-cgd.html): infrastructure for distributed game development, from a cloud provider’s perspective.
- [Awesome Game Production](https://github.com/vhladiienko/awesome-game-production): a broader reading list for producers.
