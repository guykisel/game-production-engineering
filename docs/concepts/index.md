# Reference catalog

> [!WARNING]
> **Generated draft · needs rewrite**

Short definitions and sources for established concepts. Each entry links to the parts of the guide that use it.

[Source trails](../sources/index.md) connect these concepts to studio accounts, slide decks, code and counterexamples.

## Laws and rules of thumb

| If you’re asking… | Start here | What kind of claim? |
| --- | --- | --- |
| Why do we keep trying the same fix? | [Familiar solutions and other traps](traps.md) | Research and informal analogies |
| Am I asking about a proposed fix instead of the problem? | [XY problem](xy-problem.md) | Troubleshooting heuristic |
| Why are waits growing so fast? | [Queueing rule of thumb](queueing.md) | Approximate intuition; exact numbers for a specific model |
| When will the backlog clear? | [Lindley’s recursion](lindley.md) | Queue accounting for successive arrivals or batches |
| How much work is in flight? | [Little’s law](little.md) | Relationship between long-run averages |
| How much time could this optimization save? | [Amdahl’s law](amdahls-law.md) | Fixed-workload bound |
| Why does this interface look like the handoff between teams? | [Conway’s law](conways-law.md) | Organizational observation |
| Would adding people help us ship sooner? | [Brooks’s law](brooks-law.md) | Scheduling heuristic |
| Why did the score improve but the service get worse? | [Goodhart’s law](goodharts-law.md) | Warning about incentives and measurement |
| Can one new tool fix the whole process? | [No Silver Bullet](no-silver-bullet.md) | Historical argument |

## Software delivery

- [Version control](../concepts/version-control.md)
- [Build targets and dependency graphs](../concepts/build-graph.md)
- [Build caches](../concepts/cache.md)
- [Continuous integration](../concepts/ci.md)
- [Continuous delivery and deployment](../concepts/cd.md)
- [Hermetic and reproducible builds](../concepts/reproducibility.md)
- [Provenance](../concepts/provenance.md)

## Time and capacity

- [Queueing and utilization](queueing.md)
- [Amdahl’s law](amdahls-law.md)
- [Little’s law](../concepts/little.md)
- [Critical path](../concepts/critical-path.md)
- [Bottlenecks and constraints](../concepts/constraints.md)

## Evidence and measurement

- [Static analysis](../concepts/static.md)
- [Precision and recall](../concepts/precision.md)
- [Simpson’s paradox](../concepts/mix.md)
- [Distributed traces](../concepts/traces.md)
- [Testability](testability.md)
- [Verification and validation](../concepts/verification.md)
- [Goal, question, metric](../concepts/measurement.md)
- [Goodhart’s law](../concepts/goodharts-law.md)

## Operations and economics

- [Service level objectives](../concepts/slo.md)
- [Operational toil](../concepts/toil.md)
- [Marginal analysis](../concepts/marginal.md)
- [Economies of scale](../concepts/scale.md)
- [Unit cost and cost transfer](../concepts/unit-cost.md)

## Systems and software

- [Conway’s law](conways-law.md)
- [Brooks’s law](brooks-law.md)
- [Enabling systems](../concepts/enabling-systems.md)
- [No Silver Bullet](../concepts/no-silver-bullet.md)

<!-- AUTHOR NOTES: A catalog entry is enough when a good explanation already exists elsewhere. -->
