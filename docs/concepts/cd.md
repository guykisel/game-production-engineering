---
tags: [Reference, Delivery]
defines: [CD, continuous delivery, continuous deployment]
---

# Continuous delivery and deployment

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/cd.md)</span>

**Continuous delivery** keeps software ready to release on demand. **Continuous deployment** commonly means automatically deploying each qualifying change to production. The abbreviation CD can mean either.

A team can deploy continuously **to an internal test environment** and still choose when to release to players. Say which environment receives the change. An automatic test deployment alone doesn’t show that the game is ready for public release.

## References

- [Martin Fowler, Continuous Delivery](https://martinfowler.com/bliki/ContinuousDelivery.html)
- [DORA, Continuous delivery](https://dora.dev/capabilities/continuous-delivery/)
- [Google SRE, Release Engineering](https://sre.google/sre-book/release-engineering/)

## Used in

[Internal delivery and playtest builds](../game/internal-delivery.md) · [Packaging and installing a game](../game/packaging.md) · [Integrating game changes](../game/integration.md) · [Release readiness and version compatibility](../release.md)

<!-- AUTHOR NOTES: Keep this a reference entry. Put the game-specific interpretation on the linked pages. -->
