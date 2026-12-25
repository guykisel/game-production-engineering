---
tags: [Reference, Systems]
defines: [enabling system]
---

# Enabling systems

> [!WARNING]
> **Generated draft · needs rewrite**

An **enabling system** helps people develop, test, deliver or maintain another system. Which system you’re studying matters.

Take the running game as the system of interest. The build farm enables its development. A matchmaking service required to start a match is part of its operational environment. Drawing both as “infrastructure” hides that difference.

Now study the farm itself. How do you test an upgrade to its scheduler? The test environment is an enabling system for the farm.

[SEBoK: Enabling System](https://sebokwiki.org/wiki/Enabling_System_%28glossary%29) · [Who builds the build system?](../game/build-system-sdlc.md) · [Game build farms](../game/build-farms.md) · [The arrows between the boxes](../arrows.md)

<!-- AUTHOR NOTES: Consider when the boundary moves: a tool used to publish an event versus the service that evaluates it during play. -->
