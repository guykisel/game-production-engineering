---
tags: [Reference, Systems, Collaboration]
defines: [Einstellung effect, law of the instrument, Maslow’s hammer, attribute substitution, Type III error, solution-first thinking, premature optimization, Chesterton’s fence, yak shaving, bike-shedding, bikeshedding, Parkinson’s law of triviality]
---

# Common errors in problem framing

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/traps.md)</span>

A familiar solution can narrow the search for causes. In the [XY problem](xy-problem.md), the proposed fix replaces the original problem in a request for help.

For example, more workers could reduce a queue. They would not correct a preview button that requests a full release package or a shortage of test devices.

## Why this solution?

| Idea | What it might look like here | A question to try |
| --- | --- | --- |
| Einstellung effect | More workers helped last time. We keep exploring ways to add them and overlook a preview path that skips packaging. | If we couldn’t buy another worker, what would we try? |
| Law of the instrument, or Maslow’s hammer | We know how to run distributed builds, so every delay becomes a distribution problem. | Which part of the wait could this tool actually change? |
| Solution-first thinking | We’ve picked a dashboard and are now looking for reasons the art team needs one. | What decision can’t the artist make today? |
| Premature optimization | We tune header parsing before checking whether the artist’s edit triggers compilation. | Does the [expensive operation](../game/profiling-builds.md) run on this path? |

## Did the question change?

**Attribute substitution** is a model of judgment. Without noticing, we may answer an easier question instead. “Can artists iterate quickly?” becomes “Are the builds I remember fast?” Deliberately using build time as a limited proxy is different. State what it leaves out.

**Type III error** has several meanings. In the problem-framing sense, imagine a careful, correct analysis of compiler [throughput](little.md) commissioned to explain a delay that occurs entirely *after* compilation. The calculation can be right and the problem choice wrong.

## Where did the meeting go?

- **Bike-shedding** (Parkinson’s law of triviality): we spend the meeting choosing colors for the status page and leave without deciding who responds to a failed release. If the colors make the warning unreadable, that detail matters. Ask what it changes for the reader.
- **Yak shaving:** to reproduce a missing icon, we decide to rebuild the editor, which needs a new SDK, which needs a worker image update. Could we inspect the existing package first? Some chains really are necessary. Keep the original goal visible.
- **Chesterton’s fence:** before deleting the slow validation step, find the failure it was meant to catch. Does that failure still matter? Can a cheaper check catch it? Understanding a constraint doesn’t oblige us to keep it forever.

[Evidence, origins and limits](../sources/people.md) · [Look for contrary evidence](../practice/evidence.md) · [Ask why without stopping at one cause](../practice/after.md)
