---
tags: [Reference, Delivery, Content]
defines: [version]
---

# Version

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/version.md)</span>

Two testers both report version 1.4. One sees yesterday’s event. Before reinstalling anything, find out what the label identifies.

## One label, several records

- **Source revision:** which recorded inputs the build used. A moving [branch name](revisions.md) can point somewhere else by the time someone reads the report.
- **Package identifier:** which output was distributed for a target. One revision can produce several [packages](package.md).
- **Displayed version:** what the player can read. On [Android](https://developer.android.com/studio/publish/versioning), `versionName` is a user-facing string and `versionCode` is an integer used to compare versions. Don’t sort the displayed strings to infer installation order.
- **Active content and server:** what the game loaded and connected to. A scheduled event can change without replacing the client.

An invented report: “Both devices show 1.4. Both launched package 72. One loaded content A and the other B.” Compare the content selection before blaming the program. If the content matches too, check [server and account state](../game/internal-delivery.md#which-environment).

For an older save, also record the [format the reader must understand](serialization.md). The save format needn’t change with every release.
