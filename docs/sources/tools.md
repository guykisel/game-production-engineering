---
tags: [Reference, Collaboration, Operations, Systems]
---

# Testing and adoption of development tools

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/tools.md)</span>

A tool can run faster without reducing the time a person spends on the task. Adoption and workflow timing provide different evidence.

## Start with the user

[Guerrilla’s Horizon tools deck](https://gdcvault.com/play/1024685/Creating-a-Tools-Pipeline-for) (GDC 2017), PDF pages 28 and 100, contrasts an early test of a framework with an audio team and a later workflow for interactive conversations. [Philip Bloom’s workflow reduction deck](https://gdcvault.com/play/1026253/Tools-Tutorial-Day-Analyzing-for) (GDC 2019), pages 5–14 and 25, suggests tracing the steps back to the user’s intent and revisiting the workflow after simplifying it.

[Measuring the User Experience on a Large Scale: User-Centered Metrics for Web Applications](https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/) (Rodden et al., CHI 2010, abstract) describes the HEART framework and mapping product goals to metrics. For an editor, distinguish use of the preview button from success in checking an edit. The paper concerns web applications, not game studios.

## Matching tools to tasks

[David Lightbown, Tools Development at Ubisoft](https://gdcvault.com/play/1022338/Tools-Development-at-Ubisoft-Building) (2015, PDF pp. 42–54) illustrates what watching level designers work can reveal about repeated dialogs. Check the units before reusing the estimate. Five dialogs per minute for four hours is 1,200 per person, close to the 1,250 on the slide. At three seconds each that’s about an hour per person if the dialogs block work throughout. Verify both the rate and the interruption before treating it as recoverable time.

These research leads were checked at abstract level:

- [Goodhue and Thompson, Task-Technology Fit and Individual Performance](https://doi.org/10.2307/249689). The authors distinguish use from fit and report moderate support for their model from over 600 individuals at two companies. A requirement to use the studio’s only importer tells you little about its fit.
- [DeLone and McLean, The DeLone and McLean Model of Information Systems Success](https://doi.org/10.1080/07421222.2003.11045748). A review and revision of a framework for defining success. Ask whose outcome a proposed measure represents.
- [Noda and colleagues, DevEx: What Actually Drives Productivity](https://doi.org/10.1145/3595878). The measurement framework combines developer feedback with engineering system data. [Try the approach on a slow texture preview](../practice/tool-fit.md) and check which parts transfer to artists.

## Supported workflows and automation

[Spotify’s Golden Paths](https://engineering.atspotify.com/2020/08/how-we-use-golden-paths-to-solve-fragmentation-in-our-software-ecosystem) started with a tutorial for a supported workflow. [Nielsen’s usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) suggest a further question: which choices could the tool show or make safely instead of asking people to remember them? Try the [exporter branch switch](../principles/defaults.md). A company account and design heuristics don’t establish that a given default saves time.

[Google SRE on automation](https://sre.google/sre-book/automation-at-google/) describes both removing routine interventions and amplifying mistakes. Compare [eliminating the step](../principles/work.md) with automating it. For a task that remains, the [Command Line Interface Guidelines](https://clig.dev/) cover noninteractive use and structured output. The [Rust compiler’s JSON documentation](https://doc.rust-lang.org/rustc/json.html) gives a concrete example of an evolving format. Try the [interrupted check](../principles/interfaces.md) before using a tool’s report to approve a build.

## Diagnostic usability

[GCC’s diagnostic guidelines](https://gcc.gnu.org/onlinedocs/gccint/Guidelines-for-Diagnostics.html) recommend describing the problem in terms of the user’s code and giving actionable locations. [Clang’s examples](https://clang.llvm.org/diagnostics.html) show source ranges and suggested edits. For a generated game file, the corresponding location might be a material setting in the editor.

- [On Designing Programming Error Messages for Novices: Readability and its Constituent Factors](https://doi.org/10.1145/3411764.3445696) — Denny et al. (2021, abstract). Length, jargon, sentence structure and vocabulary affected readability ratings. The participants were novice programmers, not experienced users of a game pipeline.
- [Do Enhanced Compiler Error Messages Help Students? Results Inconclusive.](https://doi.org/10.1145/3017680.3017768) — Pettit et al. (2017, abstract). Favorable reports didn’t translate into a measurable benefit on the study’s repeated-error measure. Test what the recipient does next as well as what they think of the message.
- [Every build you break: developer-oriented assistance for build failure resolution](https://doi.org/10.1007/s10664-019-09765-y) — Vassallo et al. (bibliographic record only). Further reading for comparing assistance during a build failure with compiler diagnostics.

## Invisible work

- [Layers of Silence, Arenas of Voice: The Ecology of Visible and Invisible Work](https://doi.org/10.1023/A:1008651105359) — Star and Strauss (1999, bibliographic record only). Search terms for further research include *articulation work* and *invisible work*.
- [Invisible Labor in Open Source Software Ecosystems](https://doi.org/10.1145/3757417) — Meluso et al. (2025, abstract). In a survey of 142 respondents, framing affected how people assessed visibility. Ask for a concrete recent example before suggesting what might be hidden. Don’t transfer an open source estimate to a studio.
- [The SPACE of Developer Productivity](https://www.microsoft.com/en-us/research/publication/the-space-of-developer-productivity-theres-more-to-it-than-you-think/) — Forsgren et al. (abstract). The framework distinguishes several dimensions of productivity. A single activity count misses work such as helping a colleague interpret a failure.

## Operations overload and capability traps

[Learned Helplessness and the Ops Death-Spiral](https://cutle.fish/blog/learned-helplessness-and-the-ops-death-spiral/) — John Cutler (2017, article read). Look for the point where increased tracking makes planned work more visible while maintenance goes underground. Cutler connects this to local workarounds that add future complexity. He proposes limiting concurrent work and assessing the capabilities a team sustains. This is a practitioner’s account, not evidence that a particular team is helpless or that all local development increases costs.

Cutler links to [DevOps Topologies](https://web.devopstopologies.com/), which credits Matthew Skelton and Manuel Pais. [Skelton’s original 2013 post](https://blog.matthewskelton.net/2013/10/22/what-team-structure-is-right-for-devops-to-flourish/) has later updates pointing to the 2019 book. This is a direct reading path from operational pressure to team design. Cutler’s article predates the book.

Two related research leads, not citations from Cutler:

- [Capability Traps and Self-Confirming Attribution Errors in the Dynamics of Process Improvement](https://doi.org/10.2307/3094806) — Repenning and Sterman (2002, abstract). A study of two processes at one firm and a dynamic model relate delays in seeing benefits to how managers and workers explain poor performance. Use it to generate competing explanations, not to infer anyone’s motives.
- [Overcoming the Improvement Paradox](https://web.mit.edu/jsterman/www/EMJPaper.html) — Keating et al. (1999, abstract). Two of the same researchers explore why an initially successful improvement may be hard to sustain. Check how other parts of the organization respond to newly available capacity.

## When recovery hides the problem

[Tucker and Edmondson, Why Hospitals Don’t Learn from Failures](https://doi.org/10.2307/41166165) (abstract) describes qualitative field research on nurses’ responses to process failures in nine hospitals. The authors model how recurring small problems can erode effectiveness without prompting organizational learning. The transferable question is what happens **after** local recovery. Hospital risks and staffing practices aren’t estimates for game studios.

Consider five projects that independently discover a reliable way around a broken installer. The workarounds may be worth keeping. To investigate further:

- [Shifting the Burden](https://thesystemsthinker.com/shifting-the-burden-the-helen-keller-loops/) describes a systems thinking pattern. Check whether relying on a workaround actually weakens the ability or incentive to address the underlying problem. Repetition alone doesn’t establish that effect.
- [Donella Meadows, Leverage Points](https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/) discusses information flows, rules and goals as places to intervene. Would showing the installer owner all five projects’ recovery work change a decision? If the owner already knows, check who can reprioritize the fix.
- [Google SRE, Embracing Risk](https://sre.google/sre-book/embracing-risk/) describes using an error budget to make tradeoffs between reliability and change explicit. Check whether the measured outcome includes manual recovery. A deadline met through repeated intervention can leave the entire budget intact.

These are different ways to investigate the same case, not independent demonstrations that a particular intervention works.

## Team Topologies and platforms

- [Skelton and Pais, Team Topologies](https://teamtopologies.com/book) (second edition, 2025) and [official concepts](https://teamtopologies.com/key-concepts). Book description and framework overview inspected, not the full book. The authors clarify that a platform can be a grouping of teams. [Martin Fowler’s explanation](https://martinfowler.com/bliki/TeamTopologies.html) discusses how collaboration can change as a platform matures. These explain the same framework, not separate evaluations.
- [Team API template](https://github.com/TeamTopologies/Team-API-template/blob/e5e2aa287421ffd7e55f72816316cc655510662b/README.md) (README inspected, CC BY-SA 4.0). Compare the stated interface with how people actually obtain support. The guide’s preview example is original, not a reproduction of the template.
- [Creditas on managing team cognitive load](https://teamtopologies.com/industry-examples/creditas-managing-team-cognitive-load-with-team-topologies-for-fast-flow-of-value). This fintech case describes conversations and a short survey that pointed to unclear team scope and frequent coordination around tightly coupled software. Practitioner account hosted by the framework’s proponents, not a controlled comparison.
- [DORA 2024 report summary](https://dora.dev/research/2024/dora-report/) reports potential productivity benefits alongside risks to change stability and throughput with internal developer platforms. It doesn’t test Team Topologies or establish what structure a studio should adopt.

## Peer help and local tools

- [Super Users and Local Developers](https://doi.org/10.4018/joeuc.2006100101) — Asand and Morch (2006, abstract). An interview study of an accounting firm describes trained users mediating between colleagues and a local developer. Look for both assigned and emergent support roles. The study doesn’t establish a typical studio hierarchy.
- [Open Source Technical Support: A Look at Peer Help-Giving](https://doi.org/10.1109/HICSS.2006.370) — Singh, Twidale and Rathi (2006, abstract). Analysis of discussion boards describes repeated exchanges to obtain diagnostic details. A question for internal support: which details have already been established but get lost in the handoff?
- [Patterns of sharing customizable software](https://doi.org/10.1145/99332.99356) — Mackay (1990, abstract). At two research sites, a small group accounted for much of the sharing of customization files. Follow a local workaround from its author to the people who adapt it for colleagues. Sharing alone establishes neither approval nor a lack of it.
- [IBM’s definition of shadow IT](https://www.ibm.com/think/topics/shadow-it) concerns technology outside IT oversight. Check the actual authority delegated to a project before using that label.

## Ticket clocks

[Zendesk first reply time](https://support.zendesk.com/hc/en-us/articles/4408821871642-Understanding-ticket-reply-time) measures from ticket creation to the first public agent response in the ordinary requester-created case. [Jira Service Management](https://support.atlassian.com/jira-service-management-cloud/docs/set-up-sla-conditions/) lets teams specify when measurement starts, pauses and stops. Check the configured events and calendar before comparing reports. Neither manual estimates how long people troubleshoot before seeking help or how often they solve the problem without a ticket.

## Maintenance and software evolution

[Programs, life cycles, and laws of software evolution](https://doi.org/10.1109/PROC.1980.11805) by Lehman and [Software aging](https://doi.org/10.1109/ICSE.1994.296790) by Parnas discuss pressure to keep changing software and the long-term health of a product (abstracts). A useful application is to check whether a working pipeline can accommodate a new target or toolchain. Neither abstract establishes a replacement interval or a staffing ratio.

[HashiCorp’s resource drift tutorial](https://developer.hashicorp.com/terraform/tutorials/state/resource-drift) demonstrates a change made outside Terraform and how to detect it. Compare the [build machine example](../service.md#software-entropy-and-configuration-drift). A tool that compares managed resources won’t necessarily notice a missing installer until something tries to retrieve it.

## How Lehman’s laws changed

- **Where did “entropy” come from?** Herraiz et al., [The evolution of the laws of software evolution](https://doi.org/10.1145/2543581.2543595) ([open manuscript](https://oa.upm.es/20813/1/herraiz_csur.pdf), Tables I and II). The review reproduces the 1974 formulation in terms of entropy and the 1978 version in terms of structural complexity as a program changes. These early formulations were checked through the review, not the original lecture.
- **What did the researchers measure?** Lehman et al., [Metrics and laws of software evolution: the nineties view](https://doi.org/10.1109/METRIC.1997.637156) ([author copy](https://users.ece.utexas.edu/~perry/work/papers/feast1.pdf), Tables 1–3). The authors compare earlier IBM OS/360 observations with preliminary work on a financial transaction system. They track size in modules over releases. The growth model offers indirect evidence about constraints on growth, not a direct measure of the effort to make a particular change.
- **Which findings held up?** Herraiz et al., sections 6.2 and 7.2–7.3, discuss mixed results for increasing complexity. Their Linux example shows how a project-wide growth curve can hide different patterns within modules. For the underlying case, see [Israeli and Feitelson](https://doi.org/10.1016/j.jss.2009.09.042) (citation checked; interpretation from the review).
- **Do results depend on the definition?** [Neamtiu, Xie and Chen](https://doi.org/10.1002/smr.564) (abstract) examined 705 releases across nine open source projects. Only continuing change and continuing growth held for all nine under their tests. Some other findings changed with the measure chosen. This study is included in the review above.
- **Does the same pattern hold for shared and project-specific code?** [Industrial software product lines study](https://doi.org/10.1016/j.jss.2016.07.038) ([repository abstract](https://repositorio.ufba.br/handle/ri/21027)) reports mixed findings for continuing change and increasing complexity across assets in medical and financial software. Compare a studio’s shared build tools with individual projects’ rules before drawing a studio-wide conclusion.

## Follow the pipeline’s own development loop

[Automated Testing and Profiling for Call of Duty](https://gdcvault.com/play/1025324/Automated-Testing-and-Profiling-for) (GDC 2018), pages 35–37 and 52, puts local script debugging, versioned configuration and proof builds alongside the difficulty of debugging live servers.

Six years later, [Activision’s MergeBot deck](https://gdcvault.com/play/1034772/MergeBot-Activision-s-Merge-and) (GDC 2024), pages 18 and 22–23, describes layers of automated and manual conflict resolution followed by pre-submit testing on Compass. A resolved merge still leaves a decision about where to fix a failed check. The talks describe related tooling, not two independent surveys.

## What can we infer about organization?

[An empirical study of Windows Vista](https://www.microsoft.com/en-us/research/publication/the-influence-of-organizational-structure-on-software-quality/) found organizational measures useful for predicting failure-prone binaries in that project. That doesn’t tell a game team how to organize or prove a reorganization would improve quality.

[Mission Kontrol](https://gdcvault.com/play/1035569/Tools-Summit-Mission-Kontrol-Revolutionizing) (GDC 2025, abstract) is a lead on a tool that serves several disciplines. Which parts of its workflow were common enough to share?

## In the guide

- [Build pipeline usability](../game/pipeline-usability.md)
- [Capability traps and the Ops death spiral](../concepts/capability-trap.md)
- [Team Topologies](../concepts/team-topologies.md)
- [Informal support networks and shadow IT](../role/informal-support.md)
- [Troubleshooting before a support ticket](../practice/before-support.md)
- [Hidden costs of a working pipeline](../hidden-work.md)
- [Lehman’s laws of software evolution](../concepts/software-evolution.md)
- [Maintenance of production pipelines](../service.md)
- [Observability of game production workflows](../game/observability.md)
- [Tool releases and installed versions](../game/tool-releases.md)
- [Development and testing of the build system](../game/build-system-sdlc.md)
- [Scale errors after an exporter update](../tool-merge.md)
- [Handoffs between production systems](../arrows.md)
- [All source trails](index.md)

<!-- AUTHOR NOTES: Keep observations separate from the questions they suggest. Update source locators when changing editions. -->
