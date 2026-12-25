---
tags: [Reference, Verification, Content]
---

# Visual differences between frames

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/visual.md)</span>

A difference between screenshots can reflect rendering variation or a visible defect. The comparison method affects which differences are reported.

## Follow a tool from a game to the paper

1. [Santa Monica Studio’s TestMonkey slides](https://gdcvault.com/play/1028866/Tools-Summit-TestMonkey-Automated-Testing) (GDC 2023), PDF pages 13–16 and 25–26, show visual comparisons, reference image approval and later work with NVIDIA FLIP. Look for the example isolating a rendering pass rather than comparing only the final frame.
2. [The FLIP implementation](https://github.com/NVlabs/flip) points to the [original paper](https://research.nvidia.com/publication/2020-07_FLIP) on differences perceived when alternating between images and the [HDR extension](https://research.nvidia.com/publication/2021-05_HDR-FLIP) on combining comparisons at different exposures. Choose the reference that matches the images you capture.
3. [Rare’s shader testing session](https://gdcvault.com/play/1034202/Automated-Testing-of-Shader) (GDC 2024, abstract) pairs screenshot comparisons with shader unit tests. A wrong shader calculation and a misconfigured camera can both change the picture. Which test helps you tell them apart?

**What a difference map can’t decide:** whether the new lighting is intentional, whether a warning is legible in motion or whether the frame fits a device’s time budget. Keep the capture conditions and the reason for approving a new reference alongside the result.

**Further lead:** [World of Tanks Blitz performance testing](https://gdcvault.com/play/1027489/World-of-Tanks-Blitz-The) (GDC 2021, abstract) concerns performance across mobile hardware. Don’t substitute visual agreement for evidence about frame time.

## In the guide

- [Cloud GPU tests and player hardware](../game/client-performance.md)
- [Testing without a display or GPU](../game/headless.md)
- [Users of the production pipeline](../game/customers.md)
- [All source trails](index.md)

<!-- AUTHOR NOTES: Keep observations separate from the questions they suggest. Update source locators when changing editions. -->
