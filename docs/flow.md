# Can a faster build leave throughput unchanged?

<!-- AUTHOR NOTES · Model · proposed, not copy
Which quantity improved: a job, a response time, or verified work per day?

- Use consistent units and system boundaries. Latency concerns one outcome; throughput counts completions per time; utilization concerns occupied capacity.
- In stable flow, mean work in progress = effective arrival rate × mean time inside. A relationship, not a prescription to keep every worker busy.
- Synthetic: Four verified changes per hour averaging 1.5 hours inside a stable system implies six changes in flight on average. Twenty jobs can belong to one change.
- Push back: An accumulating backlog, abandoned edits or mismatched start/end populations break the shortcut. Counting retries as new features changes the unit.
- Check: Reconcile admitted, completed, dropped and outstanding candidates. Can the same graph be drawn in jobs and in changes?
- Figure idea: Two counters beside one clock; small table preferable to an equation-only page.

Source leads (verify before citing):
- Larson & Odoni · Urban Operations Research §4.4: Little’s law and consistent system boundaries.
  https://web.mit.edu/urban_or_book/www/book/chapter4/4.4.html
- Forsgren et al. · SPACE (2021): Multiple dimensions of developer productivity, not a single score.
  https://www.microsoft.com/en-us/research/publication/the-space-of-developer-productivity-theres-more-to-it-than-you-think/
-->

## Related questions

- [Why can a build queue grow before the farm is full?](queue.md)
- [When does batching make failures harder to own?](batch.md)
- [Did the pipeline improve, or did the workload change?](mix.md)
