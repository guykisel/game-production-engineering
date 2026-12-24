# When is a worker actually ready?

<!-- AUTHOR NOTES · Domain · proposed, not copy
Why might an idle machine not shorten the queue?

- Distinguish provisioned, eligible, synchronized and ready. Platform support, tools, source state, storage and warmed inputs all matter.
- A clean workspace reduces contamination risk. Reusing one can skip substantial transfer. Specify the required state rather than treating either as inherently correct.
- Synthetic: A fresh worker needs 16 minutes to prepare; a compatible warm worker becomes free in 6. Both execute in 12. If exclusive, waiting for the latter finishes 10 minutes earlier.
- Push back: Reusing stale state risks correctness. Extra workers may help later jobs even if they do not rescue this one. First-time local setup is a different population.
- Check: Separate cold starts from warm runs; record preparation, source sync and remaining work, including unsuccessful first setup attempts.
- Figure idea: Compare assignment-to-ready with ready-to-result, same unit and start time.

Source leads (verify before citing):
- Epic · Horde build automation (UE 5.9): Graphs, pools, workspaces and artifact transfers; describes capabilities, not results.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-build-automation-for-unreal-engine
- Epic · Automation Test Framework (UE 5.9): Test design guidance on ordering, parallelism and cleanup.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/automation-test-framework-in-unreal-engine
- Bazel · Remote caching: Action inputs, outputs and environment; sharing limitations.
  https://bazel.build/remote/caching
-->

## Related questions

- [Would another build worker save this playtest?](workers.md)
- [When is it safe to reuse an artifact?](cache.md)
- [When can someone new make their first verified change?](onboarding.md)
