---
tags: [Reference, Collaboration, Operations, Systems]
---

# Testing and adoption of development tools

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/tools.md)</span>

A tool can run faster without reducing the time a person spends on the task. Adoption and workflow timing provide different evidence.

## Start with the user

[Guerrilla’s Horizon tools deck](https://gdcvault.com/play/1024685/Creating-a-Tools-Pipeline-for) (GDC 2017), PDF pages 28 and 100, contrasts an early test of a framework with an audio team and a later workflow for interactive conversations. [Philip Bloom’s workflow reduction deck](https://gdcvault.com/play/1026253/Tools-Tutorial-Day-Analyzing-for) (GDC 2019), pages 5–14 and 25, suggests tracing the steps back to the user’s intent and revisiting the workflow after simplifying it.

## Follow the pipeline’s own development loop

[Automated Testing and Profiling for Call of Duty](https://gdcvault.com/play/1025324/Automated-Testing-and-Profiling-for) (GDC 2018), pages 35–37 and 52, puts local script debugging, versioned configuration and proof builds alongside the difficulty of debugging live servers.

Six years later, [Activision’s MergeBot deck](https://gdcvault.com/play/1034772/MergeBot-Activision-s-Merge-and) (GDC 2024), pages 18 and 22–23, describes layers of automated and manual conflict resolution followed by pre-submit testing on Compass. A resolved merge still leaves a decision about where to fix a failed check. The talks describe related tooling, not two independent surveys.

## What can we infer about organization?

[An empirical study of Windows Vista](https://www.microsoft.com/en-us/research/publication/the-influence-of-organizational-structure-on-software-quality/) found organizational measures useful for predicting failure-prone binaries in that project. That doesn’t tell a game team how to organize or prove a reorganization would improve quality.

[Mission Kontrol](https://gdcvault.com/play/1035569/Tools-Summit-Mission-Kontrol-Revolutionizing) (GDC 2025, abstract) is a lead on a tool that serves several disciplines. Which parts of its workflow were common enough to share?

## In the guide

- [Tool releases and installed versions](../game/tool-releases.md)
- [Development and testing of the build system](../game/build-system-sdlc.md)
- [Scale errors after an exporter update](../tool-merge.md)
- [Handoffs between production systems](../arrows.md)
- [All source trails](index.md)

<!-- AUTHOR NOTES: Keep observations separate from the questions they suggest. Update source locators when changing editions. -->
