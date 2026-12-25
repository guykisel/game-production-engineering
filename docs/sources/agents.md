---
tags: [Reference, AI, Verification, Measurement]
---

# Evidence for AI-assisted software development

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/agents.md)</span>

A passing patch, an earlier finish for a developer and a playable change reaching QA are different study outcomes.

## Effects beyond code generation

These results describe particular tools, tasks and populations. Use the date to identify the work, not to rank the tools. A completion assistant, a conversational tutor and an agent with permission to run builds provide different interventions.

| Question | Evidence inspected | Limits for a studio |
| --- | --- | --- |
| Can developers complete more tasks? | [Three field experiments](https://www.microsoft.com/en-us/research/publication/the-effects-of-generative-ai-on-high-skilled-work-evidence-from-three-field-experiments/) (2025, research abstract). Randomized access to code completion across three companies. The pooled analysis of 4,867 developers reports about 26% more completed tasks, with substantial uncertainty in the individual experiments. | Completed tasks aren’t playable changes. Compare the [METR study below](#follow-a-result-into-the-next-study) before generalizing to experienced maintainers. |
| Who answers questions and what work gets attempted? | [How AI is transforming work at Anthropic](https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic) (2025, company research article). Survey of 132 engineers and researchers, 53 interviews and usage analysis. Some respondents described asking the tool first and attempting work they would otherwise have skipped. | One vendor studying its own early adopters. Reported changes in mentoring and collaboration are leads for local observation, not estimates for other workplaces. |
| Can someone explain the change afterward? | [Anthropic’s coding skills study](https://www.anthropic.com/research/AI-assistance-coding-skills) (2026, research article). In a randomized exercise with 52 developers learning the Python library Trio, average immediate quiz scores were 50% with assistance and 67% without. The difference in completion time wasn’t statistically significant. | The quiz concerned a newly learned library. It didn’t measure long-term skill loss or an experienced team’s ability to maintain its game. This and the workplace report come from the same organization. |
| How does the surrounding system matter? | [DORA’s 2025 report summary](https://dora.dev/research/2025/dora-report/) frames AI as amplifying existing organizational strengths and weaknesses. [DORA’s measurement guide](https://dora.dev/insights/measurement-frameworks/) distinguishes surveys and tool records. | Treat amplification as a hypothesis about a particular workflow. An assistant might remove an existing constraint instead of increasing demand on it. |

For an illustrated practitioner account, [Kief Morris, Humans and Agents in Software Engineering Loops](https://martinfowler.com/articles/exploring-gen-ai/humans-and-agents.html) (2026) separates decisions about the outcome from the nested activities that produce software. Try drawing the loop for a single playtest. Which observations require a player? Which can an agent obtain without one?

## When people have to take over

[Lisanne Bainbridge, Ironies of Automation](https://doi.org/10.1016/0005-1098%2883%2990046-8) (1983, paper inspected, especially sections 1.1 and 2.2) separates retaining skills through practice from keeping track of the current state. Someone who usually monitors a process may have to reconstruct it at the moment intervention matters most. The paper concerns industrial control. A stalled install may be safe to pause in ways a physical process isn’t. [Strauch’s retrospective](https://doi.org/10.1109/THMS.2017.2732506) (abstract) traces the argument back to Rasmussen’s work on operators.

- **How much control does the operator retain?** Endsley and Kiris, [The Out-of-the-Loop Performance Problem](https://doi.org/10.1518/001872095779064555) (1995, abstract). In a navigation experiment, poorer awareness of the situation corresponded to slower decisions after automation failed. It doesn’t establish a recovery time for a build service.
- **Which decision moved to the tool?** [Parasuraman, Sheridan and Wickens](https://doi.org/10.1109/3468.844354) (2000, abstract) distinguish acquiring information, analyzing it, choosing an action and executing it. [Onnasch et al.](https://doi.org/10.1177/0018720813501549) (meta-analysis abstract, 18 experiments) report better routine performance but worse performance on failures with higher automation. They flag the step from analyzing information to choosing actions. The synthesis cites the earlier navigation study; don’t count the two as independent confirmations.
- **Better than which alternative?** [Vaccaro, Almaatouq and Malone](https://pmc.ncbi.nlm.nih.gov/articles/PMC11659167/) (2024, methods, results and limitations inspected) analyzed 106 experiments published from January 2020 through June 2023. On average, people with AI did better than people alone but worse than the better solo performer in each comparison. Most outcomes concerned decisions among predefined options. This doesn’t predict performance with current coding agents or authorize autonomous action. Compare a proposed assistant with the actual existing workflow.
- **How can teams practice?** [Google SRE on training for on-call](https://sre.google/sre-book/accelerating-sre-on-call/) describes role-playing incidents and having the learner lead while an experienced responder observes. Try the [timed-out install](../practice/takeover.md) with someone who didn’t write the bot. The exercise checks a handoff, not the reliability of a real device.

For a broader engineering checklist, [SEBoK on human systems integration](https://sebokwiki.org/wiki/Human_Systems_Integration) includes training and evaluation of the people who operate and maintain a system. The UK Health and Safety Executive discusses [workload in routine and emergency conditions](https://www.hse.gov.uk/humanfactors/topics/workload.htm) and [time to act on an alarm](https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm). Compare the time available with the time the responder needs. These industrial examples don’t set a response target for game builds.

## Follow a score back to its tests

[SWE-bench’s dataset guide](https://www.swebench.com/SWE-bench/guides/datasets/) identifies tests expected to go from failing to passing and tests expected to keep passing. Its [evaluation guide](https://www.swebench.com/SWE-bench/guides/evaluation/) explains applying generated patches in containerized environments. These make a repeatable check possible. They don’t guarantee the check expresses every acceptable solution.

[OpenAI’s audit of SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) describes cases where tests rejected valid alternatives. The audit targeted a subset that models frequently failed. Its reported fraction of flawed cases isn’t an estimate for the entire benchmark, let alone game builds.

## Follow a result into the next study

[METR’s early 2025 study](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) reported that 16 experienced contributors took 19% longer on average with AI available across a study of 246 tasks in familiar projects. [Its 2026 follow-up on study design](https://metr.org/blog/2026-02-24-uplift-update/) explains how reluctance to work without AI changed who volunteered and which work entered the study. Don’t turn the older number into a forecast for current tools.

**Game-specific question:** If an agent can edit the level script but can’t launch the target build, what evidence distinguishes “fixed the reference” from “the encounter is playable”? Trace a change from the first edit to the first useful observation on the target. Count retries and unresolved changes too.

## In the guide

- [AI and the rest of the game production workflow](../ai-workflow.md)
- [Coding time and time to playtest](../agent-impact.md)
- [Verification of agent-generated changes](../agent-feedback.md)
- [Change volume and verification capacity](../delivery.md)
- [Validation of automated checks](../validation.md)
- [All source trails](index.md)

<!-- AUTHOR NOTES: Keep the evidence tied to the named population and product. -->
