---
tags: [Reference, AI, Verification, Measurement]
---

# Evidence for AI-assisted software development

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/agents.md)</span>

A passing patch, an earlier finish for a developer and a playable change reaching QA are different study outcomes.

## Follow a score back to its tests

[SWE-bench’s dataset guide](https://www.swebench.com/SWE-bench/guides/datasets/) identifies tests expected to go from failing to passing and tests expected to keep passing. Its [evaluation guide](https://www.swebench.com/SWE-bench/guides/evaluation/) explains applying generated patches in containerized environments. These make a repeatable check possible. They don’t guarantee the check expresses every acceptable solution.

[OpenAI’s audit of SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) describes cases where tests rejected valid alternatives. The audit targeted a subset that models frequently failed. Its reported fraction of flawed cases isn’t an estimate for the entire benchmark, let alone game builds.

## Follow a result into the next study

[METR’s early 2025 study](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) reported that 16 experienced contributors took 19% longer on average with AI available across a study of 246 tasks in familiar projects. [Its 2026 follow-up on study design](https://metr.org/blog/2026-02-24-uplift-update/) explains how reluctance to work without AI changed who volunteered and which work entered the study. Don’t turn the older number into a forecast for current tools.

**Game-specific question:** If an agent can edit the level script but can’t launch the target build, what evidence distinguishes “fixed the reference” from “the encounter is playable”? Trace a change from the first edit to the first useful observation on the target. Count retries and unresolved changes too.

## In the guide

- [Coding time and time to playtest](../agent-impact.md)
- [Verification of agent-generated changes](../agent-feedback.md)
- [Change volume and verification capacity](../delivery.md)
- [Validation of automated checks](../validation.md)
- [All source trails](index.md)

<!-- AUTHOR NOTES: Keep the evidence tied to the named population and product. -->
