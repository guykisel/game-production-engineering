---
tags: [Explainer, Operations, Verification]
defines: [Five Whys, 5 Whys, postmortem]
---

# We fixed the incident. What now?

> [!WARNING]
> **Generated draft · needs rewrite**

Did the service recover, or did one team find a workaround? Are queued jobs still stuck? If QA used yesterday’s package, the session may be over and today’s change still untested.

Confirm recovery with the affected group. Tell everyone who changed plans what’s safe to resume, what’s unresolved and who has it. Check temporary permissions, disabled checks and missed work. Arrange relief for responders before asking them to write a detailed report.

## Why did the wrong build reach the session?

Suppose a client showed an old texture. Asking why uncovered an older pack on the device. Why was it there? An interrupted install left the previous pack mounted.

That’s useful. But would fixing interrupted installs catch the next case where a package **itself** contains stale content? Ask another question: **Why did the session start without anyone noticing?** The readiness check compared the executable version, not the loaded content.

| Question | Action to try | How to verify |
| --- | --- | --- |
| Why did the old pack stay active? | Handle an interrupted update explicitly. | Interrupt a test update and inspect what mounts next. |
| Why didn’t we notice? | Check the loaded content ID before the session. | Pair the right executable with a deliberately old test pack. Does the check catch it? |

[Five Whys](https://www.ihi.org/library/tools/5-whys-finding-root-cause) can get you past the first explanation. Five isn’t a stopping rule. Draw branches, check each claim against evidence and ask the people who saw different parts. [One critique](https://psnet.ahrq.gov/issue/problem-5-whys) explains why a single chain can oversimplify a complex failure.

## Leave something the next responder can use

For a significant incident or near miss, record impact, timeline, what helped, what made the failure possible and what’s still uncertain. Ask what information made each action reasonable at the time. Pick a follow-up with an owner, a review date and a way to tell whether it worked. A merged fix is not the result of that test.

[Google SRE: postmortems](https://sre.google/sre-book/postmortem-culture/) · [Decision record](../decision.md) · [Sources and limitations](../sources/people.md)
