---
tags: [Reference, Content, Delivery]
defines: [serialization, deserialization, file format, manifest]
---

# Serialization, file formats and manifests

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/serialization.md)</span>

**Serialization** turns data into a representation that can be stored or sent. **Deserialization** reads that representation back into data a program can use. A **file format** sets rules for how the information is represented. The game still has to agree on what it means.

## An old save that opens but behaves differently

Suppose a save contains this [JSON](https://www.rfc-editor.org/rfc/rfc8259.html) text:

```json
{"door": "north", "delay": 3}
```

The old game counted seconds. The new game counts milliseconds. Both can read the number `3`. Without a conversion, the same save now makes the door open almost immediately.

A format version can tell the reader which interpretation to use. Try a save produced by the older game and check the timing after loading. Saving and reloading only in the new game never exercises the old interpretation. [A passing test can also hide a fallback to a new profile.](../game/verification-maintenance.md)

## A reference or a copy?

A [scene](engine.md) can store the door’s sound settings directly or store a [reference](assets.md) to another file. In the second case the scene can be readable while the sound is missing. Godot supports both built-in and external resources.

A **manifest** lists what belongs to a particular output, often with identifiers, paths or versions. A package manifest might list the scene and sound. Check whether the list describes the intended inputs or the files actually packed. Neither proves what the device loaded.

[Following a missing file](../practice/build-failure.md) · [Version compatibility](../release.md)

## References

- [Unity 6: Script serialization](https://docs.unity3d.com/6000.0/Documentation/Manual/script-serialization.html)
- [Godot: Resources and serialization](https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html)
- [Khronos glTF 2.0: resource references and binary data](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)
