---
tags: [Worked example, Delivery, Operations]
---

# Release readiness and version compatibility

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/release.md)</span>

A working prototype establishes little about compatibility with older clients, existing saves or the previous release.

A new event configuration loads on the current client. Yesterday’s client doesn’t recognize one of its fields. Both clients are still in use.

A syntax check can pass. A test using only the newest client can pass too. For this release, the useful test is to load the proposed configuration on the oldest supported client and check the resulting behavior.

Before widening availability, decide what result would stop the rollout. Can you revert the configuration safely after a client has saved progress under it?

A [prototype](terms/phase.md) can test one client. A [release](terms/release.md) has to account for the versions still in use.

[Preparing an R&D team for real players](practice/launch.md)

## Background

[Crossplay](crossplay.md) · [Staged rollouts](rollout.md)

[Packaging and installing a game](game/packaging.md) · [Integrating game changes](game/integration.md) · [Continuous delivery and deployment](concepts/cd.md)

## Related questions

- [When is an internal failure an incident?](incidents.md)
- [What can we know before the build?](preflight.md)
- [When should teams share the machinery?](sharing.md)

<!-- AUTHOR NOTES · Domain · proposed, not copy
Which assumptions stop being safe when players depend on the result?

- Map version identity, reproducible inputs, approval, distribution, compatibility, recovery and observability. Decide what must still work when the original author is absent.
- A narrow change can affect a wide audience. Treat data and configuration as releases when consequences justify it.
- Synthetic: A valid configuration references content only a newer client understands. Compare a format check, compatibility check and a staged rollout.
- Push back: A tiny experiment should not inherit every launch control. Some compatibility failures resist rollback; explicitly consider forward repair.
- Check: Can a second person identify the active version, affected cohort and a tested safe next step? What can be reused on the next title?
- Figure idea: A release timeline with one point where reversing becomes costly; specify the hypothetical assumption.

Source leads (verify before citing):
- Google SRE · Reliable Product Launches (2016): Reusable checks for launch readiness; not a game certification guide.
  https://sre.google/sre-book/reliable-product-launches/
- Google SRE · Release Engineering (2016): Self-service release processes and repeatable construction.
  https://sre.google/sre-book/release-engineering/
- SRE Workbook · Canarying Releases (2018): Limited exposure and evaluation before a broader rollout.
  https://sre.google/workbook/canarying-releases/
-->
