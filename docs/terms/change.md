---
tags: [Reference, Delivery, Collaboration]
defines: [change]
---

# Change

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/change.md)</span>

A designer says “my change is in.” A teammate still sees yesterday’s jump height. Start by asking **in what?**

- **In the working copy:** an edit exists locally. A [Git diff](https://git-scm.com/docs/git-diff) compares two states. Name them before sending the comparison.
- **In review:** a [P4 shelf](p4-shelves.md) can expose an edit to reviewers while ordinary sync still retrieves the old file.
- **In the shared revision:** the recorded inputs contain the new height. A [package](package.md) assembled from an earlier revision can finish later.
- **In play:** the running game uses that height for this character and mode. A mode-specific override could still select another value.

## Counting changes

One balance adjustment can touch five files. One submission can combine two unrelated adjustments. One server setting can change play without a client update. For a claim like “we verified 40 changes,” say whether you counted submissions, independent behaviors or [versions that reached players](version.md).

[Trace an edit to the device](../trace.md) · [Code and data-only updates](updates.md)
