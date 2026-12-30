---
tags: [Reference, Systems, Builds, Operations]
defines: [API, service, webhook, trigger, polling, scheduler, background job]
---

# APIs, webhooks and build triggers

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/automation.md)</span>

A **[service](service.md "Here a caller asks software for work. The wider promise to players may involve several services.")** performs work for callers. An **application programming interface (API)** defines how software can ask for work or information. An API can be a function in a library or a request to a network service. A **trigger** ties an event to an action.

## From submission to a playable build

| Step | Evidence that the step happened |
| --- | --- |
| A [change](change.md "Submission puts the edit in shared history. A running game might not contain it.") is submitted. | Its identifier appears in the shared history. |
| An automation service learns about it. | The service records the event or finds the change during a scan. |
| The service asks for a build. | The build system accepts the request and returns a job identifier. |
| A scheduler assigns the [job](job.md "A retry can use another worker without being a new request."). | A suitable [worker](worker.md) records that it started the attempt. |

A **background job** can continue after the caller stops waiting. A **scheduler** chooses when and where eligible work runs. An accepted [request](request.md "Acceptance and completion are different events.") doesn’t establish that a worker started, much less that anyone can install a build.

## Webhooks, polling and P4 triggers

A **webhook** sends an HTTP request to a configured receiver when an event occurs. **Polling** means asking periodically what changed. A periodic check can also find submissions that should have started work but didn’t. Check for existing requests before scheduling replacements.

A P4 server trigger runs a configured command at a defined point. In the conventional submission path, the distinctions matter:

- `change-submit` runs before file transfer. It can’t examine the new file contents.
- `change-content` runs after transfer but before commit. A content check here can still reject the submission.
- `change-commit` runs after commit. It can notify a build service about a submitted change. A failed notification doesn’t undo the submission.

Don’t start a release build merely because a pre-commit check saw a pending change. For preflight, identify the [shelved inputs](../game/ci-workspaces.md) separately. For distributed P4 deployments, check the additional edge trigger stages in the manual.

[Following a missing job](../game/distributed-dependencies.md) · [Noticing a missed delivery](../game/alerting.md) · [Network timeouts](network.md)

## References

- [P4 Server: Triggering on submit and populate](https://help.perforce.com/helix-core/server-apps/p4sag/current/Content/P4SAG/scripting.triggers.submits.html)
- [GitHub: About webhooks](https://docs.github.com/en/webhooks/about-webhooks)
- [MDN: API](https://developer.mozilla.org/en-US/docs/Glossary/API)
- [Azure Architecture Center: Queue-based load leveling](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling)
