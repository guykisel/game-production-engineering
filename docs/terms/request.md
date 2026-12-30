---
tags: [Reference, Systems, Operations]
defines: [request]
---

# Request

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/request.md)</span>

A request asks another person or system to do something. The designer presses Preview once. The editor sends a message, loses the reply and sends another. How many requests did the team receive?

- **User intent:** one preview of one [change](change.md).
- **Network traffic:** two attempts to ask for it. A single [request](network.md#reading-a-download-url) can travel in several packets.
- **Scheduled work:** check the [job history](automation.md#from-submission-to-a-playable-build) before assuming zero, one or two jobs. The service might recognize the second attempt as a repeat.

An HTTP [202 Accepted](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3) response means the request was accepted for processing. It doesn’t promise a successful preview. Follow the [identifier](signals.md#one-installation-several-observations) through to the device.

A [pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests) proposes merging changes. It can stay open through several edits and many automation requests. Count those separately when estimating demand.
