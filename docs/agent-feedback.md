# AI wrote the fix. How does it know it worked?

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

## Related questions

- [What can we know before the build?](preflight.md)
- [When should an agent’s advice become a rule?](automation.md)
- [Do more edits turn into more playable changes?](delivery.md)
