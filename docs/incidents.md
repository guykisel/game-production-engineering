---
tags: [Worked example, Operations]
---

# Incident response for internal services

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/incidents.md)</span>

An internal failure may need a coordinated response when it blocks time-sensitive work or affects several teams. [Incident response steps](practice/incident.md).

Check who already has a usable copy and whether the next session depends on a fix they don’t have yet.

The distribution service is down. On Tuesday the test group already has the right package. On Wednesday the group is waiting for a fix to a crash that blocks the entire session.

Same fault, different urgency. Ask which decision is blocked, when the delay becomes costly and whether a tested alternative can get the right version there in time.

If somebody can restore the session with a fallback, track that separately from repairing the service. Those clocks can stop hours apart.

## Background

[Proactive alerting](game/alerting.md) · [Operating a game pipeline](game/operations.md) · [Packaging and installing a game](game/packaging.md) · [Service level objectives](concepts/slo.md)

## Related questions

- [What changes between a prototype and a dependable release?](release.md)
- [What keeps a working pipeline working?](service.md)
- [When does a failure become actionable?](diagnosis.md)

<!-- AUTHOR NOTES · Decision · proposed, not copy
What consequence changes the urgency of restoring an internal path?

- Classify by blocked outcomes, time sensitivity, reachable alternatives and who can restore service. Define escalation and communication separately.
- A recovery dependency can matter even when it does not serve traffic. Separate notification from intervention and remediation.
- Synthetic: A release path is unavailable. On a quiet day a tested alternative exists. During a time-sensitive fix the same fault may determine recovery time.
- Push back: Not every degraded service warrants interruption. A page with no possible responder action adds harm. Decide coverage based on realistic mitigation.
- Check: Name a fallback, when it was last exercised, who can invoke it, and what waiting until staffed hours changes.
- Figure idea: Matrix: urgency × usable fallback. Avoid copying any real severity policy.

Source leads (verify before citing):
- Google SRE · Monitoring Distributed Systems (2016): Symptoms vs causes and the cost of alerts.
  https://sre.google/sre-book/monitoring-distributed-systems/
- Google SRE · Postmortem Culture (2016): Action items and discoverability across teams.
  https://sre.google/sre-book/postmortem-culture/
- SRE Workbook · Implementing SLOs (2018): Using service objectives to prioritize work, not universal targets.
  https://sre.google/workbook/implementing-slos/
-->
