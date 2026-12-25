---
tags: [Explainer, Delivery, Operations, Supply chain]
---

# Live deployment access and secrets

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/live-access.md)</span>

The ability to change the live game can extend beyond deployment permissions. Configuration, event rewards and release workflows can affect players independently of a new client build.

[How to verify an urgent request before using privileged access](trusted-requests.md)

## Who can change the live game?

Pick a recent release and a live change that didn’t go through the same path. Consider client packages, servers, content, configuration and flags. Follow the decision all the way to the destination.

| Ask | Evidence to inspect privately |
| --- | --- |
| Who can request, approve and execute the change? | Effective permissions for both people and automation, including inherited roles and administrative exceptions. |
| What did the approval cover? | Candidate identity, content version, environment, region and audience compared with the actual release record. |
| Who can change the rules? | Access to edit workflows, trust policies, reviewer groups and deployment protections. |
| What happens during an incident? | How emergency access is granted, limited, logged, withdrawn and reviewed. |

For example, [GitHub environments](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) have distinct settings for preventing self-review and controlling administrator bypass. A reviewer list alone doesn’t answer either question. Check what your plan and environment actually enforce.

[When to use emergency authority](../role/authority.md)

In an authorized nonproduction rehearsal with equivalent controls, verify an allowed release succeeds and a request without the required approval is denied. Check the audit records for both. Record differences from production. Don’t experiment on players.

## What happens when a credential must change?

A secret manager tells you where one copy lives. It doesn’t tell you whether an old worker retained a copy or a scheduled job still depends on it.

- For each credential, record its purpose, owner, authorized consumers, scope, expiry and replacement procedure. Inventory references, never secret values. Check whether the secret comes from managed storage at run time or was copied into a project, script or worker image.
- Prefer narrowly scoped, short-lived workload credentials where supported. [OpenID Connect for Actions](https://docs.github.com/en/actions/concepts/security/openid-connect) can remove the need to store a long-lived cloud key. The cloud trust policy still determines which jobs can obtain access.
- For a long-lived credential, rehearse replacement and revocation with a disposable test credential. Check scheduled jobs, retries and replacement workers. Confirm the old credential no longer works. Signing identities may have platform-specific continuity and recovery requirements; follow the platform’s procedures.
- Check who can read logs and artifacts. Use synthetic markers to test redaction rather than printing real credentials.

Keep real access maps, identities, logs and incident details in approved private systems. For a public discussion, use a made-up example.

[Maturity matrix](../maturity.md) · [Sources and limits](../sources/maturity.md) · [Recovery when CI is down](../rollback.md)
