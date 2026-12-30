---
tags: [Reference, Delivery, Content]
defines: [package]
---

# Package

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/package.md)</span>

“The package installed” can mean the developer has a new importer or the player has a new game. Name the destination before asking someone to repeat the install.

## In a development project

A [package manager](../game/package-management.md) can bring a library or tool into the project. [Unity’s package documentation](https://docs.unity3d.com/6000.0/Documentation/Manual/Packages.html) distinguishes package formats, including [asset packages](https://docs.unity3d.com/6000.0/Documentation/Manual/AssetPackages.html) that import files into a project. Check what the editor actually loaded, not just what someone downloaded.

## On a player device

A [game package](../game/packaging.md) assembles files for distribution. A studio can use an importer to convert sounds without distributing the importer itself. The package may also rely on content downloaded later.

Suppose a new importer fixes a click at the end of a sound. Installing it on a workstation won’t repair the audio already on a console. Check whether the build worker used the new tool, whether it regenerated the clip and whether the device loaded that output.

An [archive](archives.md) tells you how files were grouped. A [manifest](serialization.md) can tell you which ones to expect. Neither proves installation.
