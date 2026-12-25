---
tags: [Explainer, Playtesting, Economics]
---

# The game studio as a factory

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/factory.md)</span>

The factory analogy distinguishes **designing a game** from **maintaining the systems used to produce it**. In car manufacturing, the second responsibility includes the assembly line and its robots. In game development, it includes the tools that export assets, build the game, install it on devices and reset test sessions.

For example, a designer comparing three versions of an encounter needs the same export, build and installation steps for each version. Automating those steps can leave more time to compare designs.

## Limits of the analogy

Build count measures activity. Three builds might contain three different designs or three attempts to fix packaging for one design. The build count alone does not distinguish those cases.

[Production engineering roles](role/index.md) · [Enabling systems](concepts/enabling-systems.md) · [Playtest readiness](playtest.md)

[Handoffs between production systems](arrows.md) · [Costs transferred between teams](cost-transfer.md)

## Background

[Playtest builds](game/playtests.md) · [Operating a game pipeline](game/operations.md) · [Marginal analysis](concepts/marginal.md)

## Related questions

- [What counts as a successful playtest build?](playtest.md)
- [What keeps a working pipeline working?](service.md)
- [When should teams share the machinery?](sharing.md)

<!-- AUTHOR NOTES · Optional introduction · proposed, not copy
Which parts of creative work benefit from repeatable production machinery?

- Separate creative choices from repeatable handoffs. The studio chooses what to try; the machinery can shorten the trip from intent to evidence.
- A factory analogy predicts flow, rework and constraints. It cannot tell a designer which idea is worth pursuing.
- Synthetic: Two teams ship the same number of builds. One repeatedly tests different ideas; the other repeatedly repairs the same packaging defect.
- Push back: Does a faster path create useful choices or just pressure to produce more candidates? A discarded idea can be a valuable result.
- Check: What would a designer want to learn more often? Which repeated steps keep them from trying?
- Figure idea: Two parallel tracks: variable creative choices above a repeatable prepare → verify → deliver path. Keep optional.

Source leads (verify before citing):
- Forsgren et al. · SPACE (2021): Multiple dimensions of developer productivity, not a single score.
  https://www.microsoft.com/en-us/research/publication/the-space-of-developer-productivity-theres-more-to-it-than-you-think/
- Keating et al. · Overcoming the Improvement Paradox (1999, abstract): System feedback can erase apparent improvement. Non-game settings.
  https://web.mit.edu/jsterman/www/EMJPaper.html
-->
