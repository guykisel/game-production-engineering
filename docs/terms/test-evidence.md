---
tags: [Reference, Verification]
defines: [test oracle, assertion, test double, stub, fake, mock, test isolation, test coverage]
---

# Test oracles, assertions and test doubles

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/test-evidence.md)</span>

A **test oracle** is a way to decide whether observed behavior is correct. It might be a rule, a known result or a person judging what they hear. An **assertion** checks a specific condition. An assertion can implement part of an oracle and still miss the defect a player notices.

## Testing a sound cue

Suppose a player should hear a warning before a bridge collapses. A test checks that the game requested the correct sound. It passes even when another sound drowns out the warning.

| Substitute for the audio system | What it can establish |
| --- | --- |
| Stub that always returns “ready” | The game takes the intended path when audio is ready. |
| Fake that keeps a simplified queue of sounds in memory | The game adds the warning and cancels it when the encounter resets. |
| Mock that expects one request for the warning | The game made the expected call with the expected arguments. |

These are **test doubles**, substitutes for part of the system. Teams use the names differently. None of these examples plays audio. Checking the actual mix on a device answers a different question. A [playtest](../playtest.md) can reveal whether people act on the cue.

## Isolation and coverage

**Test isolation** means keeping other runs from changing the result. A sound left in a shared queue can make the next test pass for the wrong reason. Start with a known queue and verify which request produced the observation.

**[Coverage](../concepts/coverage.md "Executing the warning code and checking the warning on every device are different claims.")** describes what the tests exercised relative to a stated set. Executing every line of the warning code doesn’t mean checking every language or audio device. Ask what would happen if the warning were silent. Which check would fail?

[Test cases and levels](tests.md) · [Passing retries](../flaky.md) · [Maintaining automated checks](../game/verification-maintenance.md)

## References

- [Barr and colleagues: The Oracle Problem in Software Testing (abstract consulted)](https://doi.org/10.1109/TSE.2014.2372785)
- [Martin Fowler: Test Double](https://martinfowler.com/bliki/TestDouble.html)
- [Google Testing Blog: Increase Test Fidelity by Avoiding Mocks](https://testing.googleblog.com/2024/02/increase-test-fidelity-by-avoiding-mocks.html)
