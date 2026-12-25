---
tags: [Reference, Systems, Measurement, Operations]
---

# Evidence behind the maturity matrix

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/maturity.md)</span>

A team can have a carefully documented process that fails during an outage. Another team may recover quickly because one particular person happens to be available. Neither observation tells us how the next release will go.

## Why assess one capability at a time?

[CMMI distinguishes capability levels from maturity levels](https://cmmiinstitute.com/learning/appraisals/levels), including the distinction between an individual practice area and a broader appraisal. The [CNCF platform engineering model](https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/) recommends considering aspects independently and accounting for the cost of advancing them. [DORA’s catalog](https://dora.dev/capabilities/) offers practices to investigate.

[Martin Fowler’s critique](https://martinfowler.com/bliki/MaturityModel.html) includes a useful warning from Jason Yip: a sequence that helps people learn needn’t rank how effective they are. A small team might start with a difficult recovery exercise because losing its only build machine would end the project.

Our [matrix](../maturity.md) uses original examples of increasingly demanding evidence. It isn’t a CMMI appraisal, a DORA rating or a validated predictor of studio performance.

## Which evidence would settle a disagreement?

- **Frequency:** [DORA’s CI guidance](https://dora.dev/capabilities/continuous-integration/) recommends a build and automated checks for each commit. Check what those jobs exercise before assuming every revision produced a console package.
- **Timeliness:** [Implementing SLOs](https://sre.google/workbook/implementing-slos/) separates the desired indicator from what can actually be measured. [Commit to playtest](../game/assessment.md) applies that distinction to missing launches and uploads.
- **Access:** [GitHub deployment protection](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) documents options, not anyone’s effective production access. Compare the configuration with the release record and a controlled rehearsal.
- **Credentials:** [OWASP’s Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) covers least privilege, auditing, rotation and revocation. [Live deployment access](../game/live-access.md) applies those questions to game delivery. Platform requirements still matter.

**Open question:** If a release engineer and a playtest organizer assess the same missed session separately, do they find the same gap? A disagreement may reveal an unobserved handoff rather than a need for finer scoring.
