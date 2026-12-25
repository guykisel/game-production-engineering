---
tags: [Explainer, Verification, Measurement]
defines: [latency, jitter, packet loss]
---

# Testing latency, jitter and packet loss

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/network-tests.md)</span>

Equal average [network](../terms/network.md) delays can produce different arrival patterns. In this example a server sends four updates at 50 ms intervals. Each connection has an average one-way delay of 40 ms.

![With constant delay, updates arrive at 40, 90, 140 and 190 ms. With alternating 20 and 60 ms delays they arrive at 20, 110, 120 and 210 ms.](../figures/jitter.svg)

On the second connection, the client waits 90 ms, gets two updates just 10 ms apart, then waits another 90 ms. Whether the player sees a hitch depends in part on how the client buffers and displays movement.

**Latency** is delay. Specify one-way or round trip. **Jitter** here means variation in packet delay. **Loss** means a packet doesn’t arrive. A fixed delay tests none of the variation, and randomly dropping isolated packets can miss the effect of several losses in a row.

## What did the client actually receive?

Start with a repeatable action, like opening a door and immediately walking through. Try a slow upstream path, a burst of delayed downstream updates and a short interruption. Check the client’s view, the server’s decision and whether they agree again afterward.

Record where the delay was added and the observed arrival gaps. Don’t accidentally add the whole round-trip budget in each direction. Real links change over time; a few presets are examples to test, not a model of every player’s connection.

[Unreal network emulation](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-network-emulation-in-unreal-engine) · [RFC 3393 on packet delay variation](https://www.rfc-editor.org/rfc/rfc3393.html) · [Multiplayer tests](multiplayer-tests.md)

**Source trail:** [A match, an allocation and a connection](../sources/matchmaking.md)

<!-- AUTHOR NOTES: Four synthetic packets, no loss or reordering. The illustration shows delay variation, not an estimate of a standardized jitter statistic. -->
