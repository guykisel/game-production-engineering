---
tags: [Worked example, Verification, Operations]
---

# What did the green retry prove?

> [!WARNING]
> **Generated draft · needs rewrite**

Did the game recover, or did the retry remove the conditions that exposed the bug? Check whether the retry ran alone and whether it inherited a save from the first attempt.

Imagine a mission test that leaves a checkpoint behind. A second test expects a fresh player. Rerun the second test alone on a clean worker and the evidence disappears.

Keep the first failure. Try both orders on fresh fixtures, then repeat with shared state. If only one ordering fails, you have a more specific lead than “flaky.”

[Keep and report the evidence from retries](role/retries.md)

## Background

[Suite size and false alarms](suite.md)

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
