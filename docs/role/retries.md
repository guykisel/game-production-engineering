---
tags: [Worked example, Verification, Measurement, Operations]
---

# Reporting failures and retries

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/role/retries.md)</span>

Record first-attempt failures separately from final results. A passing retry does not establish whether the first failure was a false alarm.

A drop in support requests after enabling retries can reflect automatic recovery rather than fewer failures.

## Which problem should we take to which team?

Suppose each check gets at most one retry, always after a first failure. Count one logical check per request and record each attempt separately. Here’s an invented weekly report.

| Check | Requests | Failed first | Recovered | Still failed | Extra worker time |
| --- | ---: | ---: | ---: | ---: | ---: |
| Content scan | 1,000 | 80 | 79 | 1 | 40 min |
| Party creation | 100 | 20 | 18 | 2 | 100 min |
| Device setup | 40 | 10 | 6 | 4 | 50 min |

Content scan recovered most often. Device setup had the highest first-failure rate (25%) and the most unresolved failures. Party creation consumed the most retry time. None of those rankings tells you whether the game lost a player’s save.

For a top-ten report, state what you sorted by, show the denominators and link to representative first failures. Group by failure signature, target and worker as well as test name. If five unrelated tests started failing on one device, send one investigation to the device team before filing five test bugs.

## Make the next action obvious

> Party creation timed out on 20 of 100 requests. Eighteen passed on retry. Can the services team compare the first attempts with the service logs? Here are three request IDs and the times QA observed the timeout.

If the service had already created the party, repeating the request could have side effects. Agree on how to tell what completed before changing the retry policy. Don’t page someone for every recovered attempt. Escalate promptly if the first failure points to harm the retry could hide.

Retries can increase load or repeat side effects. An [idempotent](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2) operation has the same intended effect when repeated. A new attempt on a clean worker can [remove the conditions that exposed a defect](../flaky.md).

[The playtest decision](index.md) · [Google and AWS on retries](../sources/discipline.md) · [Statistics and mathematics for build engineers](math.md)
