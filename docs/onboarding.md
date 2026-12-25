---
tags: [Worked example, Workspaces]
---

# Time to the first verified change

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/onboarding.md)</span>

A working editor is one step in onboarding. A first verified change also tests access, submission, automation and delivery of the result.

Ask someone new to change the color of a sign, build the level and show the change in a running copy. Give them a safe place to do it.

A 40-minute download looks like an obvious target. But suppose it runs unattended while three separate five-minute setup tasks each require help from someone in a different time zone. Which step determines when the sign changes?

Write down where the person had to stop and who could unblock them. Keep the exercise about the setup, not the new hire.

## Background

[Brooks’s law](concepts/brooks-law.md)

[Game version control](game/version-control.md) · [Game workspaces and derived data](game/workspaces.md) · [Distributed traces](concepts/traces.md)

## Related questions

- [When is waiting actually expensive?](attention.md)
- [How do you follow a change across tools?](trace.md)
- [When should teams share the machinery?](sharing.md)

<!-- AUTHOR NOTES · Decision · proposed, not copy
What does a successful setup script leave untested?

- Choose a useful destination: obtain the right revision, open a representative asset, make a safe edit, see it work. Track waits for help separately from script runtime.
- The maintainer's already-configured machine is a weak test of first use. Count documentation gaps and where somebody else had to intervene.
- Synthetic: One path needs a 40-minute unattended download. Another needs three five-minute interventions, each requiring a different person. Which delays the first useful change?
- Push back: First-day delays may come from scheduling, not tooling. Don't infer ability from time-to-first-change or collect individual rankings.
- Check: Walk through a clean setup with a volunteer using synthetic inputs. Ask what they would have done without a helper; include abandoned attempts.
- Figure idea: Two lanes for active setup and external dependencies. No new figure if the example is enough.

Source leads (verify before citing):
- DevEx author interview (2023): Surveys and observations complement system data. Practitioner discussion.
  https://newsletter.pragmaticengineer.com/p/developer-productivity-a-new-framework
- Forsgren et al. · SPACE (2021): Multiple dimensions of developer productivity, not a single score.
  https://www.microsoft.com/en-us/research/publication/the-space-of-developer-productivity-theres-more-to-it-than-you-think/
- Epic · Horde build automation (UE 5.9): Graphs, pools, workspaces and artifact transfers; describes capabilities, not results.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-build-automation-for-unreal-engine
-->
