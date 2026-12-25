# Browse by topic

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/topics.md)</span>

[FAQ by situation](start.md) · [Glossary](glossary.md) · [Reference catalog](concepts/index.md) · [Worked examples](cases.md)

## Building the game

- **Builds:** [Code builds](game/code-builds.md), [incremental compilation](game/incremental.md), [C++ profiling](game/profiling-builds.md) and [dependencies](concepts/build-graph.md).
- **Content:** [Asset cooking](game/content-builds.md), [package selection](game/selection.md) and [missing assets](game/stale-content.md).
- **Workspaces:** [Version control](concepts/version-control.md), [derived data](game/workspaces.md) and [the first verified change](onboarding.md).
- **Supply chain:** [Third-party dependencies](game/supply-chain.md), [provenance](concepts/provenance.md) and [offline builds](game/offline-builds.md).

## Build speed and reliability

- **Capacity:** [Build farms](game/build-farms.md), [queues](concepts/queueing.md), [bottlenecks](bottleneck.md) and [critical paths](path.md).
- **Cache operation:** [Reuse conditions](cache.md), [shared cache operation](game/cache-operations.md) and [interpreting hit rates](cache-coverage.md).
- **[Team Topologies](concepts/team-topologies.md):** platform teams, project responsibilities and how teams interact.
- **[Informal support and shadow IT](role/informal-support.md):** teammates, project specialists, central teams and local tools.
- **[Pipeline usability](game/pipeline-usability.md):** [Interpreting errors](diagnosis.md) and [work that isn’t recorded](hidden-work.md), including [troubleshooting before a ticket](practice/before-support.md).
- **Build failures:** [Diagnosis](practice/build-failure.md), [failure events](game/failure-events.md) and [assistance from agents](agent-triage.md).
- **Operations:** [Running an internal service](service-behind.md), [service objectives](concepts/slo.md), [proactive alerting](game/alerting.md), [automated backouts](game/backout.md), [incident response](practice/incident.md) and [recovery](rollback.md).

## Testing and delivery

- **Verification:** [Integration](game/integration.md), [false alarms](validation.md), [crash symbols](game/crash-symbols.md), [multiplayer tests](game/multiplayer-tests.md) and [network conditions](game/network-tests.md).
- **Playtesting:** [Session preparation](playtest.md#before-the-session), [version tracking](trace.md) and [testing deadlines](workers.md).
- **Delivery:** [Packaging](game/packaging.md), [patch sizes](patch-size.md), [older clients](release.md) and [access to live systems](game/live-access.md).

## Working together

- **[Raising a problem with leadership](practice/raise.md):** [Planning an investigation](role/mandate.md) and [taking over from automation](practice/takeover.md).
- **Collaboration:** [Production engineering roles](role/index.md), [stakeholders](practice/stakeholders.md), [cross-team communication](practice/talk.md) and [emergency authority](role/authority.md).
- **Systems:** [Software evolution](concepts/software-evolution.md), [the factory analogy](factory.md), [handoffs](arrows.md), [pipeline operations](game/operations.md) and [capability assessment](maturity.md).
- **Measurement:** [Build pipeline timeline](flow.md#try-different-stage-times), [workflow observability](game/observability.md), [build farm indicators](game/indicators.md), [telemetry cardinality](game/telemetry-cardinality.md), [workload mix](mix.md) and [interpreting evidence](practice/evidence.md).
- **Economics:** [Break-even analysis](value.md), [cost transfers](cost-transfer.md) and [the decision worksheet](decision.md).
- **AI:** [Effects across the workflow](ai-workflow.md), [agent feedback](agent-feedback.md), [coding time and playtests](agent-impact.md) and [research on developer outcomes](sources/agents.md).

## Page types

- **Reference:** a brief definition with sources for further reading.
- **Model:** a relationship that depends on stated assumptions.
- **Explainer:** how a particular game production system works.
- **Worked example:** a hypothetical case showing what follows from a set of facts.

These labels describe the purpose of a page. They don’t certify that its claims have been reviewed.
