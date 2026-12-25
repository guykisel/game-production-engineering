---
tags: [Reference, Builds]
defines: [source code, compiler, compilation, header, translation unit, object file, machine code, native code, executable]
---

# Source code, compilation and object files

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/compilation.md)</span>

**Source code** consists of instructions people write in a programming language. A **compiler** translates code into another form. **Machine code** encodes instructions a processor can execute. Code built for that processor to run directly is called **native code**. An **executable** is a program in a form the intended system can start.

## A C++ file in a game build

Suppose `Door.cpp` calls a function named `PlayCreak`. A **header** called `Audio.h` tells the compiler what arguments the function accepts. Another file, `Audio.cpp`, contains the instructions for playing the sound.

| Step | Result |
| --- | --- |
| Preprocess | Expand `#include` directives and select code according to conditions. The resulting source for this compilation is a **translation unit**. |
| Compile and assemble | Check the code and translate it into an **object file**, often named `Door.obj` or `Door.o`. It can still refer to a function defined elsewhere. |
| [Link the program](libraries.md) | Combine the required objects and libraries, resolving references according to the target’s rules. |

An object file isn’t the game. `Door.cpp` can compile successfully even if the build leaves out the file that provides `PlayCreak`. A single compiler command can also run several of these steps.

If 300 source files include `Audio.h`, changing the header can invalidate 300 compilation results. Changing only the function body in `Audio.cpp` might require just one new object file and another link. [Incremental builds](../game/incremental.md) depend on which inputs actually affect each result.

## Other compilation paths

A compiler can also produce intermediate instructions for another program to process. For example, a .NET runtime can translate intermediate language into native code as methods are needed. Unity’s IL2CPP path converts intermediate language to C++ and compiles it ahead of time. Calling a file a script doesn’t tell you whether or when it gets compiled.

[Game code builds](../game/code-builds.md) · [Measuring compilation time](../game/profiling-builds.md)

## References

- [Clang command guide: stages of compilation](https://clang.llvm.org/docs/CommandGuide/clang.html)
- [Microsoft: Managed execution process](https://learn.microsoft.com/en-us/dotnet/standard/managed-execution-process)
- [Unity 6: IL2CPP scripting back end](https://docs.unity3d.com/6000.0/Documentation/Manual/IL2CPP.html)
