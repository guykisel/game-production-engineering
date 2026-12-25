---
tags: [Worked example, Verification, AI]
---

# Converting code review findings into automated checks

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/automation.md)</span>

A repeatable check needs a specific failure condition and examples of valid changes it must accept.

Before adding another paragraph to the agent’s instructions, see whether the engine already exposes a check for references to excluded assets.

If you write one, give it a counterexample: a menu that legitimately replaces the asset on the shipping target. Keep the example with the test so a later simplification doesn’t quietly outlaw the exception.

“Is this icon readable over moving water?” needs different evidence. Counting references won’t settle it.

## Background

[Integrating game changes](game/integration.md) · [Game content builds and cooks](game/content-builds.md) · [Static analysis](concepts/static.md) · [Precision and recall](concepts/precision.md)

## Related questions

- [Who checks the validator?](validation.md)
- [Can this icon ship on the target?](rule.md)
- [What would make another week of engineering worthwhile?](value.md)

<!-- AUTHOR NOTES · Trade-off · proposed, not copy
Should we repeat a judgment on each change or invest in a reusable check?

- Distinguish explicit stable contracts from ambiguous intent. Compare existing tools, deterministic rules, selective model review and human judgment.
- A model can help draft a rule; it should not be its sole oracle. Have someone independent define counterexamples and the exception policy.
- Synthetic: A repeated complaint about a prohibited path might become a cheap check. Whether the art direction is appropriate for the scene still needs judgment.
- Push back: A rare rule can age faster than it pays back. An agent changing its own allowlist can make the dashboard greener without improving the game.
- Check: What repeats under equivalent inputs? Which costs recur per candidate, per version and per disputed finding?
- Figure idea: Comparison table: reuse a check, author a rule, review individually, or leave alone.

Source leads (verify before citing):
- OpenAI · Harness engineering (Feb 2026): One team’s custom linters and constraints; no isolated estimate of benefit.
  https://openai.com/index/harness-engineering/
- Sadowski et al. · Tricorder (ICSE 2015, abstract): Integration and evaluation of analyzers in actual developer workflows.
  https://research.google/pubs/tricorder-building-a-program-analysis-ecosystem/
- Sadowski · Static Analysis (2020): Review advice vs gates, actionability and effective false positives.
  https://abseil.io/resources/swe-book/html/ch20.html
-->
