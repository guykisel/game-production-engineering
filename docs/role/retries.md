---
tags: [Worked example, Verification, Measurement, Operations]
---

# The retry trap

> [!WARNING]
> **Generated draft · needs rewrite**

A retry gets QA moving again. Yesterday, six people asked for help. Today, nobody did. Did the underlying problem go away, or did you stop hearing about it?

If repeating the operation is safe and useful, keep the recovery. **Keep the first failure too.** A passing retry tells you the next attempt passed. It doesn’t tell you whether the first failure was a false alarm.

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

> Party creation timed out on 20 of 100 requests. Eighteen retries passed, but we can’t tell whether they joined an existing party. Could the harness owner record created versus reused in the next run? QA needs that distinction to assess first-time play.

That’s a small improvement you can demonstrate: can QA tell which path ran without calling you? Review the next report with the services team to see whether timeouts continue. Don’t page someone for every recovered attempt. Escalate promptly if the first failure points to harm the retry could hide.

Retries can increase load or repeat side effects. A new attempt on a clean worker can [erase the conditions that exposed a defect](../flaky.md). If it doesn’t establish the required result, don’t count it as proof.

[The playtest decision](index.md) · [Google and AWS on retries](../sources/discipline.md) · [Which data should I trust?](math.md)
