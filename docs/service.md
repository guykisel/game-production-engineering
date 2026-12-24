# What keeps a working pipeline working?

<!-- AUTHOR NOTES · Bridge · proposed, not copy
Why can the same executable deliver worse service tomorrow?

- Benchmark under fixed inputs, then vary demand, target mix, user behavior and downstream dependencies. Define a service promise around a user outcome.
- Distinguish shipping a change, maintaining compatibility and operating it through demand swings. Name who can respond and who can improve the system.
- Synthetic: A 12-minute job is still 12 minutes. Five teams now submit at once before the same session. The runtime benchmark remains green.
- Push back: A low-use prototype may need only a documented fallback. An accountable owner is not the same as a dedicated department or 24-hour coverage.
- Check: Ask what deteriorates without a code change and who notices before the next scheduled use. Choose a service window that matters.
- Figure idea: Reuse the playtest comparison from the service side. Do not add a topology diagram.

Source leads (verify before citing):
- SRE Workbook · Implementing SLOs (2018): Using service objectives to prioritize work, not universal targets.
  https://sre.google/workbook/implementing-slos/
- SRE Workbook · Data Processing Pipelines (2018): End-to-end measurement; a data record is not a creative experiment.
  https://sre.google/workbook/data-processing/
-->

## Related questions

- [Would another build worker save this playtest?](workers.md)
- [When is an internal failure an incident?](incidents.md)
- [Why does recovery keep displacing prevention?](toil.md)
