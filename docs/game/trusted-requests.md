---
tags: [Explainer, Operations, Supply chain]
---

# Verifying urgent release requests

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/trusted-requests.md)</span>

**Verify the request through a trusted route you already know before using privileged access.** The message could come from a compromised account. Or the lead might really be asking, but referring to a different candidate or audience.

Suppose a message asks you to move a package from internal testing to a public channel. Open the release record through your usual route. Check the approved package ID, destination and person authorized to make the decision. Resolve a mismatch with the release owner using an independent contact route. Don’t rely on a link or phone number in the message itself.

If you suspect compromise, use the designated security reporting process promptly. If an active incident calls for [emergency action](../role/authority.md), follow the agreed procedure. Urgency alone doesn’t grant approval.

## Why polished messages tell you little

The [UK National Cyber Security Centre assessment](https://www.ncsc.gov.uk/report/impact-ai-cyber-threat-now-2027) describes attackers using AI for social engineering. Its forecasts aren’t a measured attack rate for game studios. A convincing message deserves the same checks whether a person or a model wrote it.

[CISA’s guidance on phishing-resistant authentication](https://www.cisa.gov/sites/default/files/publications/fact-sheet-implementing-phishing-resistant-mfa-508c.pdf) covers options such as FIDO and WebAuthn. They help protect sign-in. They can’t determine whether a signed-in colleague meant to approve this package.

[Live deployment access and secrets](live-access.md) · [Incident response for internal services](../incidents.md)
