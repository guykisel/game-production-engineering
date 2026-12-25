---
tags: [Reference, Builds, Workspaces]
defines: [process, thread, command, command line, argument, working directory, environment variable, exit code, standard output, standard error]
---

# Commands, processes and exit codes

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/execution.md)</span>

A **command** asks a tool to do something. The **command line** names the program and can supply **arguments**, the values passed to it. A **process** is a running instance of a program. Starting the same [executable](compilation.md) twice can give you two processes. A **thread** is one sequence of execution within a process. Several threads can work with the same memory.

## One export, two different results

Suppose an audio tool accepts this command. The program and options are fictional.

```text
export-audio --input dialogue.csv --language fr
```

The same line exports the new recording on an artist’s machine and yesterday’s recording on a [build worker](worker.md). Compare the context as well as the words:

| Input | What could differ? |
| --- | --- |
| Program | The name may resolve to a different installed version. Record the executable path and version. |
| Working directory | The starting folder for [relative paths](files.md). The tool might find a different `dialogue.csv` in each folder. |
| Environment variable | A named value available to the process. A setting such as `AUDIO_ROOT` might select a different collection of recordings. |
| Access | The account running the tool might read one recording library but not the other. |

A script can start a new process, choose its working directory and pass it a different environment. Capture the relevant nonsecret settings, not an entire environment that might contain credentials.

## What the caller gets back

**Standard output** and **standard error** are separate streams often used for results and diagnostics. Text on the error stream needn’t mean the command failed. An **exit code** is a status returned when a program exits. Zero conventionally means success, but check the tool’s contract. A successful export can still use the wrong recording.

A single [job](build.md) can start several processes, each with its own threads. Counting jobs isn’t enough to estimate [how much work a machine is running](../game/parallel-builds.md).

[Designing an unattended interface](../principles/interfaces.md) · [Investigating a failed command](../practice/build-failure.md)

## References

- [Microsoft: Processes and threads](https://learn.microsoft.com/en-us/windows/win32/procthread/about-processes-and-threads)
- [Python: Starting subprocesses, streams and return codes](https://docs.python.org/3/library/subprocess.html)
