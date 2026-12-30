---
tags: [Worked example, Verification, AI]
---

# Verification of agent-generated changes

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/agent-feedback.md)</span>

A passing test only covers the behavior it checks. For a change to a warning icon, the asset reference, packaged image and player response each require different evidence.

- A reference check: does the saved scene point to an existing asset?
- A [target run](terms/platforms.md#building-an-android-game-on-windows "Run the game on the intended platform, which may differ from the machine that built it."): did the packaged game load the intended icon?
- A playtest: did anyone notice it in time to turn back?

Give the [agent](terms/agent.md#coding-or-investigation-agent "Here the assistant proposes the change. A different agent may run its checks.") the cheapest check that can answer the question at hand. Ask it to report the target, result and what it couldn’t verify. A local pass leaves the last two questions open.

[Checking an agent’s diagnosis of a failed build](agent-triage.md)

## Background

[Verification and validation](concepts/verification.md)

[Integrating game changes](game/integration.md) · [Playtest builds](game/playtests.md) · [Static analysis](concepts/static.md)

## Related questions

- [What can we know before the build?](preflight.md)
- [When should an agent’s advice become a rule?](automation.md)
- [Do more edits turn into more playable changes?](delivery.md)

**Source trail:** [Did the agent solve the task, or pass the test?](sources/agents.md)

<!-- AUTHOR NOTES · Bridge · proposed, not copy
What question can the agent ask the tools it already has?

- Separate how to run a command from what passing proves. The same concise instruction may start a cheap check or queue an expensive full run.
- An agent needs observable results and a valid repair path. Specify target, revision, evidence, cost and remaining uncertainty. Stop on ambiguity instead of endless retries.
- Synthetic: A local check establishes a reference exists. A packaged run establishes that it loads on a target. A playtest asks whether people notice the cue. Choose by claim.
- Push back: Better instructions can help when the right check already exists. Slow, unreliable or incomplete verification is a different problem. Don't generalize from web tasks.
- Check: Which missing capability would change the next action: context, access to evidence, latency, or interpretation?
- Figure idea: Three rows: claim, cheapest credible evidence, what remains unknown.

Source leads (verify before citing):
- Anthropic · Claude Code best practices: Concise context and executable checks in the same guidance.
  https://code.claude.com/docs/en/best-practices
- Gloaguen et al. · Evaluating AGENTS.md (v3, 2026): Context files in coding tasks; not an evaluation of all skills or game tools.
  https://arxiv.org/abs/2602.11988
- Anthropic · Effective harnesses (2025): Browser verification exposed missed end-to-end failures; not game evidence.
  https://www.anthropic.com/research/effective-harnesses-for-long-running-agents
-->
