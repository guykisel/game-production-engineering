---
tags: [Explainer, AI, Measurement, Operations, Playtesting]
---

# AI and the rest of the game production workflow

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/ai-workflow.md)</span>

If AI helps a team implement twice as many ideas, how many more can it playtest?

## One change or three experiments?

Suppose three versions are ready to install. The team has one console and twenty minutes before the playtest. Installing and checking each version takes ten minutes.

- If the team plans to playtest one version, it can compare the options in the editor and install its first choice.
- If it plans to playtest all three, only two will be ready in time.
- If an assistant also helps cut setup and checks to six minutes per version, all three fit in eighteen minutes, provided the shorter check still covers what matters.

Here, console time is the [bottleneck](bottleneck.md) in getting ready. Whether there’s time to playtest all three during the session is a separate question.

## Where the work can move

These are possibilities to check in a studio, not predictions about a particular model.

| What changes | Possible benefit | What else to check |
| --- | --- | --- |
| More ideas are cheap to try | A designer tests an alternative previously left unexplored. | Did any new observation change the design decision? Record rejected alternatives too. |
| An assistant edits several assets at once | Fewer repetitive edits. | Can someone review the actual scene changes? How much [content processing](game/content-builds.md) does one request trigger? |
| More work runs in parallel | A developer can pursue another task during a build. | Did [shared queues](delivery.md#pipeline-throughput-in-one-hour) make somebody else miss a session? Include devices, accounts and reviewers. |
| An assistant writes both the change and its tests | The next edit has repeatable checks. | Could both encode the same mistaken requirement? Try a [known wrong result](validation.md) and check what the test catches. |
| People ask an assistant before asking a colleague | Fewer interruptions and quicker answers outside support hours. | Does the next person learn the same workaround? Who sees the recurring fault and can correct the underlying tool? |
| The assistant produces a local utility | Someone can solve a project-specific problem without waiting for a central team. | Can another person maintain it through a tool upgrade? Check for [other copies](role/informal-support.md) before making it a dependency. |
| An agent investigates a failure | It can gather evidence across several steps before escalating. | Can the recipient verify the [diagnosis](agent-triage.md) with their own access? Count false leads and corrections. |

## When support requests disappear

Suppose an assistant reliably tells artists how to clear a stale preview. The next morning, the same problem comes back. Central support receives fewer questions. Artists may be better off than yesterday and still spend time repeating a workaround every morning.

A different assistant might compare the requested and installed package IDs, show when they diverge and help the project file one reproducible report. The second workflow creates **more** visible support work. It may also make a durable fix possible.

To distinguish those outcomes, sample recent previews, including ones with no ticket. Ask whether the next edit appeared correctly without intervention. Obtain examples voluntarily. The team doesn’t need everyone’s private prompts to find out whether the tool still breaks.

## Revisit the conclusion when the workflow changes

For one real decision, record the previous workflow, who could use the new one, the model and tools available, what they could access and the date. Pick a result someone can verify: for example, how many intended changes reached a playable review with the right content. Track active effort, [elapsed time](hidden-work.md), retries and new operating costs separately.

Keep two questions apart. Did comparable work become easier? What work did the team start attempting that it would previously have skipped? A larger set of harder experiments can change the average even when individual tasks get easier.

Recheck when a model, permission, test environment or project constraint changes enough to affect the answer. An agent that can now run a device check changes the calculation. It still needs evidence about what players noticed.

[Timing a playtest](agent-impact.md) · [What studies actually measured](sources/agents.md#effects-beyond-code-generation) · [Introductions for different audiences](sources/index.md#introductions-to-share)
