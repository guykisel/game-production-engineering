---
tags: [Explainer, Builds, Verification]
---

# Tool interfaces for people and automation

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/principles/interfaces.md)</span>

An editor button and a build job can call the same asset check. The editor can select the offending object. The build job needs the object’s identifier, the rule and a result it can act on without interpreting the wording of a message.

[Commands, working directories and exit codes](../terms/execution.md)

[Interfaces, state and concurrent changes](../terms/interfaces.md) · [APIs and triggers](../terms/automation.md)

## One operation, two callers

Suppose an artist selects **Check handheld assets**. The editor supplies the current scene and target. A command-line caller needs a way to supply both explicitly. Include unsaved edits in the editor result only if the tool can identify them as such. A build worker reading the saved scene may get a different answer.

An illustrative result for a run interrupted after one confirmed error:

```json
{
  "target": "handheld",
  "revision": "r42",
  "complete": false,
  "checked": 18,
  "expected": 200,
  "findings": [{"rule": "missing_texture", "object": "pier/sign"}],
  "stopped_because": "storage_unavailable"
}
```

The artist can fix the sign. The build job still needs a complete check. Keep **findings** separate from **completion**: an empty list after an interruption can’t establish a pass. A missing report or an unrecognized status also needs an explicit response.

## Contract for unattended use

- Accept inputs without requiring a dialog. If a required choice is missing, return an error that names it. Don’t silently accept a destructive default.
- Document how the caller can tell whether the operation completed, how to retrieve partial results and what the exit status means.
- Keep rule identifiers stable when the wording changes. Let readers ignore additional optional fields. Test an old reader against the next version of the report.
- Separate inspection from modification. A program that can explain a proposed fix needn’t be able to submit it.

Try the same saved input and configuration through both interfaces. Compare the findings, then interrupt the check and confirm neither caller reports success. Include a case where the tool never starts: only the caller can report that failure.

## Implementation references

- [Unity 6.0 Editor command-line arguments](https://docs.unity3d.com/6000.0/Documentation/Manual/EditorCommandLineArguments.html): `-batchmode` supports unattended execution and `-executeMethod` invokes a static method. The project still needs to define what the method checks and how it reports failures.
- [Rust compiler JSON output](https://doc.rust-lang.org/rustc/json.html): one message per line on standard error, with guidance on new fields and values. The example above is a separate illustrative format.
- [Command Line Interface Guidelines](https://clig.dev/): practical conventions for prompts and structured output, not a standard that all tools follow.

[Sources on supported workflows](../sources/tools.md#supported-workflows-and-automation) · [General principles](index.md) · [Build failure events](../game/failure-events.md) · [Agent-assisted diagnosis](../agent-triage.md)
