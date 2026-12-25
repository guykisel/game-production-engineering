---
tags: [Explainer, Operations, Collaboration, Supply chain]
defines: [break glass, emergency access]
---

# Decision authority and emergency access

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/role/authority.md)</span>

Reporting a risk does not require authority to resolve it. The response depends on the agreed decision rights and the cost of waiting.

## Speak up before you have a complete diagnosis

Suppose a candidate contains a different content pack from the one QA approved. You don’t need a director’s title to say:

> The package IDs don’t match. We can’t carry the test result over to this candidate. I recommend holding distribution. Release lead, can you confirm the hold before the scheduled rollout? I’ll compare the manifests and report back in ten minutes.

You can be firm about the mismatch and uncertain about its cause. If your assigned duty is to pause on a mismatch, **pause under that authority and announce what you did**. Waiting for a second decision nobody requires can itself cause harm.

If it isn’t your call, use the escalation route. A colleague can help you reach the right person quickly. A familiar name in a message doesn’t establish authorization. Verify unusual requests independently, especially when someone asks you to exercise elevated privileges.

## When the normal path is unavailable

“Break glass” means using a designated emergency path under agreed conditions. Suppose the identity service is down and the authorized responders can’t reach the controls needed to contain an active incident. If the emergency procedure covers this case and you’re the designated responder, use it promptly. A looming milestone by itself doesn’t grant emergency powers.

Use only the access needed, coordinate the change, preserve the audit record, verify recovery and end temporary access as prescribed. Review the use afterward. [Rehearse before an outage](../game/live-access.md) so people know what to do if the usual approver or communication channel is unavailable.

## When nobody wants the work

Two game teams might each reasonably decline a recovery rehearsal this month. Both rely on the same packaging service. Who can accept the risk that neither project can ship a patch if it goes down?

Take that decision to whoever owns the shared risk. Ask for a bounded first step: one team restores one test package without the usual maintainer. Report what it took and what remains untested. A sent warning isn’t a decision to accept a risk.

[The preparedness paradox](../concepts/preparedness.md) · [Check an urgent request](../game/trusted-requests.md)

[Incident coordination](../practice/incident.md) · [Identify the decision owner](../practice/stakeholders.md) · [Emergency access guidance](../sources/discipline.md)
