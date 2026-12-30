---
tags: [Reference, Content, Builds]
defines: [rendering, frame, GPU, texture, material, shader, shader variant, mipmap, mip level]
---

# Textures, materials and shaders

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/rendering.md)</span>

**Rendering** produces an image from a [scene](engine.md). A **frame** is one image in the sequence the player sees. The graphics processing unit (**GPU**) runs programs called **shaders** that can calculate where to draw a surface and what it looks like.

## One painted sign

- A **texture** supplies data a shader can look up. A sign might use one texture for the painted letters and another for surface detail.
- A **material** describes how a surface should appear. It can select a shader, supply the textures and set values such as how shiny the paint is.
- A **mipmap** contains progressively smaller versions of a texture. Each is a **mip level**. When the sign covers only a few pixels, the GPU can sample a smaller version rather than the full image.

If the letters look blurry even up close, check the largest level included for the device, which levels are loaded and which the shader samples. A sharper source image won’t help if the [content build](../game/content-builds.md) still limits it to the same size.

## Which pipeline?

Follow the painted sign through three different uses of the word. Each has its own input, output and clock.

| Pipeline | Follow | If it takes too long |
| --- | --- | --- |
| [Asset pipeline](assets.md#which-copy-of-the-sign) | Painting → exported image → texture for the device | Time a single sign edit through import and conversion. |
| [Delivery pipeline](https://www.jenkins.io/doc/book/pipeline/) | Submitted edit → checked package → test device | Find out how long the package waited for a worker and for installation. |
| [Render pipeline](https://docs.unity3d.com/6000.0/Documentation/Manual/render-pipelines.html) | Scene and camera → image on screen | Measure [frame time](game-loop.md) while the sign is in view. |

These boundaries can overlap. The delivery job might run the texture conversion itself. Adding both recorded durations would count the conversion twice.

## Shader variants

A **shader variant** is a version of a shader program compiled for a particular combination of options. Suppose a shader has three independent on/off options. That gives up to **2 × 2 × 2 = 8** combinations for one program and graphics interface. A fourth independent switch doubles that to 16. Changing a color value needn’t create a new variant at all.

Some combinations can be excluded or never used. Conversely, a build may need more than one program or graphics interface. Count what was [compiled or reused](../game/cache-operations.md), not just the number of shader source files.

[Testing without rendering](../game/headless.md) · [Performance on player hardware](../game/client-performance.md)

## References

- [Unity 6: Materials](https://docs.unity3d.com/6000.0/Documentation/Manual/Materials.html)
- [Unity 6: Custom shaders](https://docs.unity3d.com/6000.0/Documentation/Manual/Shaders.html)
- [Unity 6: Textures](https://docs.unity3d.com/6000.0/Documentation/Manual/Textures.html)
- [Unity 6: Mipmaps](https://docs.unity3d.com/6000.0/Documentation/Manual/texture-mipmaps-introduction.html)
- [Unity 6: Shader variants](https://docs.unity3d.com/6000.0/Documentation/Manual/shader-variants.html)
