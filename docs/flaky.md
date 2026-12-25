---
tags: [Worked example, Verification, Operations]
defines: [flaky test, intermittent failure, test order dependency]
---

# Interpreting a passing retry

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/flaky.md)</span>

If a test failed and then passed on a rerun, compare the two attempts. A change in [test order or saved state](terms/test-evidence.md#isolation-and-coverage) can explain the difference even when the code is identical.

For example, a mission test leaves a checkpoint behind. A second test expects a fresh player. Rerun the second test alone on a clean worker and the evidence disappears.

Keep the first failure. Try both orders on fresh fixtures, then repeat with shared state. If only one ordering fails, you have a more specific lead than “flaky.”

[Keep and report the evidence from retries](role/retries.md)

## Related terms: intermittent test failures

- **Intermittent failure:** the failure occurs on some runs. A **flaky test** gives inconsistent results under apparently identical conditions. The cause can be in the game, the test or its environment.
- **Test order dependency:** the outcome depends on which tests ran first. A fixed order can reproduce the failure every time.
- **[False positive](terms/failure.md):** a check rejects a valid change. A passing retry alone does not establish that the first result was wrong.

## Background

[Suite size and false alarms](suite.md) · [Missing test results after a retry](game/test-reports.md)

[Integrating game changes](game/integration.md) · [Continuous integration](concepts/ci.md)

## Related questions

- [When does a failure become actionable?](diagnosis.md)
- [When does batching make failures harder to own?](batch.md)
- [Who checks the validator?](validation.md)

<!-- AUTHOR NOTES · Practice · proposed, not copy
How can a team distinguish an intermittent product defect from an unreliable test?

- A rerun can change scheduling, data, dependency versions, machine state and timing. Preserve the evidence from the failed run.
- Separate test isolation, product nondeterminism and machine or service faults. Don't equate intermittency with harmlessness.
- Synthetic: A test passes alone and fails after a neighbor touches shared state. Repeat in both orders with isolated fixtures before concluding either test is wrong.
- Push back: An isolated fixture can hide a real concurrency failure. Keep a representative integration check. Passing again is not resolution.
- Check: Track first-attempt results, repeats, environmental changes, repair ownership and missed regressions. If quarantined, what restores coverage?
- Figure idea: A two-by-two table: alone/after neighbor × clean/shared state. No made-up production rates.

Source leads (verify before citing):
- Epic · Automation Test Framework (UE 5.9): Test design guidance on ordering, parallelism and cleanup.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/automation-test-framework-in-unreal-engine
- Fowler · Eradicating Non-Determinism in Tests (2011): Isolation, asynchronous behavior and trust in test results.
  https://www.martinfowler.com/articles/nonDeterminism.html
- Meta Engineering · Probabilistic flakiness (2020): Test histories and a statistical approach to unreliable signals.
  https://engineering.fb.com/2020/12/10/developer-tools/probabilistic-flakiness/
-->
