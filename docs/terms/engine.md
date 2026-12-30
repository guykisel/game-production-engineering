---
tags: [Reference, Builds, Content]
defines: [game engine, game editor, editor, runtime, game project, scene, script]
---

# Game engine, editor and runtime

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/engine.md)</span>

A **game engine** provides systems that a game uses to do things like draw a scene, play sounds and respond to input. A **game project** supplies the particular game’s code, content and settings.

An **editor** is a tool for working on the project. A **[scene](node.md#part-of-the-game "In Godot a scene is a tree of nodes. Other editors organize objects differently.")** describes a set of objects and how they fit together. A scene might represent a whole level, a menu or a single reusable door with a handle, a sound and a script. A script is code that tells the engine what to do, such as when to open the door.

**Runtime** can mean the time when the game is running or the software it needs to run. Editor and runtime code can overlap. Godot’s editor itself runs on the Godot engine.

## Playing in the editor

A designer opens the door in the editor, clicks Play and hears a creak. The editor already knows where the project files are. A player normally gets a [package](../game/packaging.md) containing a program and selected game data, not the designer’s working copy.

If the door opens silently on the device, ask whether the sound was [included](../game/selection.md), whether the door still [refers to it](assets.md) and whether it played through the intended audio output. A successful preview answered a different question.

In Godot, exporting a project as a playable build includes the engine [executable](compilation.md) and project data. Exporting only a pack gives you the data. You need a compatible executable to run it.

## References

- [Godot: The Godot editor is a Godot game](https://docs.godotengine.org/en/stable/getting_started/introduction/godot_design_philosophy.html)
- [Godot: Nodes and scenes](https://docs.godotengine.org/en/stable/getting_started/step_by_step/nodes_and_scenes.html)
- [Godot: Exporting projects](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html)
