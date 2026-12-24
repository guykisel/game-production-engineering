# Game Production Engineering

<!-- AUTHOR NOTES: Opening page. Keep the factory analogy optional. Replace the provisional routes once there is prose. -->

## Start with a question

- [Would another build worker save this playtest?](workers.md)
- [Did the pipeline improve, or did the workload change?](mix.md)
- [Can this icon ship on the target?](rule.md)
- [What would make another week of engineering worthwhile?](value.md)

![Two builds submitted at 1:40 both finish at 2:10. Removing the wait saves only the first playtest.](figures/playtest.svg)

## Start with the work

- [The Game Studio as a Factory](factory.md)
- [What counts as a successful playtest build?](playtest.md)
- [Where does the feedback loop actually end?](loop.md)
- [Can a faster build leave throughput unchanged?](flow.md)
- [Why can a build queue grow before the farm is full?](queue.md)
- [When does batching make failures harder to own?](batch.md)

## From edit to playable artifact

- [What has to happen before a change is playable?](artifact.md)
- [When is a worker actually ready?](workspace.md)
- [Which work actually controls the finish time?](path.md)
- [Would another build worker save this playtest?](workers.md)
- [When is it safe to reuse an artifact?](cache.md)
- [When can someone new make their first verified change?](onboarding.md)

## Trust and operations

- [What keeps a working pipeline working?](service.md)
- [What did the green retry prove?](flaky.md)
- [When does a failure become actionable?](diagnosis.md)
- [When is an internal failure an incident?](incidents.md)
- [What changes between a prototype and a dependable release?](release.md)
- [Why does recovery keep displacing prevention?](toil.md)

## Measurement and investment

- [How do you follow a change across tools?](trace.md)
- [Did the pipeline improve, or did the workload change?](mix.md)
- [When is waiting actually expensive?](attention.md)
- [What would make another week of engineering worthwhile?](value.md)
- [When should we stop optimizing?](margin.md)
- [When should teams share the machinery?](sharing.md)

## Verification and agents

- [What can we know before the build?](preflight.md)
- [Can this icon ship on the target?](rule.md)
- [Who checks the validator?](validation.md)
- [AI wrote the fix. How does it know it worked?](agent-feedback.md)
- [When should an agent’s advice become a rule?](automation.md)
- [Do more edits turn into more playable changes?](delivery.md)
