---
tags: [Reference, Systems, Delivery]
defines: [protocol, IP address, DNS, port, request, response, timeout, packet]
---

# Network addresses, requests and timeouts

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/network.md)</span>

A **protocol** is a set of rules for exchanging information. A **packet** is a unit of data carried by a network. One application message can travel in many packets. A game launcher might use HTTP to ask for a download and a different protocol to join a match.

## Reading a download URL

Consider the fictional address `https://builds.example.org:8443/game/42`.

- `https` specifies HTTP over a protected connection.
- `builds.example.org` names a host. The Domain Name System (**DNS**) can translate that name into one or more **IP addresses** used to route traffic.
- `8443` is a **port** number. Together with the address and transport protocol, it helps direct traffic to the intended endpoint.
- `/game/42` identifies a resource to the service. It needn’t be a [file path](files.md) on the server.

A **request** asks the service for something. A **response** reports a result. Receiving an HTTP error response means something answered. It might be an intermediary rather than the service that stores the game. Successful name lookup alone says nothing about whether you can download it.

## A timeout is a limit on waiting

Suppose a launcher requests a new test session and gives up after ten seconds. The server may have created the session even though the reply never arrived. Before asking it to create another, look up the original request or use a supported [retry mechanism](../role/retries.md) that prevents duplicate effects.

For a slow download, distinguish time to connect, time to the first byte and sustained [transfer rate](io.md). For a running match, check [delay, variation and loss](../game/network-tests.md) separately.

[Network dependencies during development](../game/distributed-dependencies.md) · [Clients and servers](client-server.md)

## References

- [MDN: How the Internet works](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/How_does_the_Internet_work)
- [MDN: Parts of a URL](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_URL)
- [MDN: HTTP requests and responses](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)
- [AWS Builders’ Library: Timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
