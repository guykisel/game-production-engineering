---
tags: [Explainer, Builds, Verification, Collaboration]
defines: [pipeline usability, build pipeline usability]
---

# Build pipeline usability

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/pipeline-usability.md)</span>

If you’re trying to act on an error message, [check what the result means and who to ask](../working/blocked.md). The examples below are for improving the message itself.

A [build](../terms/rendering.md#which-pipeline "Here the delivery pipeline checks a change. A correct rejection can still leave its author guessing.") can correctly reject a change and still waste half an hour of the author’s time. To check usability, give the result to someone who would normally receive it. Can they tell what happened, what to do next and how to check that it worked?

## What a build error message needs to explain

A level designer changes the harbor scene. Four minutes later a chat notification links to a failed job:

> Content validation failed. Exit code 1.

The job log names a generated file. The designer can’t open the worker’s temporary directory. A build engineer recognizes the filename and looks up the original scene in the conversion report. The designer learns which object to inspect 30 minutes after the notification.

The validator already had the relationship between the source and the output. It could have shown this in the job summary:

> **Handheld · Harbor scene · East pier sign**
>
> The sign requests `HarborBlue`. The handheld profile excludes that texture folder. Check the sign’s material and the profile’s inclusion rule. Run the handheld content check again after the change.

Link to the object and rule at the [revision that failed](../practice/build-failure.md#check-version-control-contents-and-history). Keep the detailed log available. The validator can establish that the reference and rule disagree. It may not know whether the designer intended to use a different material or the profile should include the texture.

In the Unity Editor, [Debug.LogError](https://docs.unity3d.com/en/6000.0/ScriptReference/Debug.LogError.html) can take a context object that the console highlights in the Hierarchy. A notification outside the editor needs another way to find the object. A scene path and object name can still help someone who can’t open an editor link.

## Test the result where people encounter it

Start from the actual notification with the recipient’s normal permissions. Don’t start from the maintainer’s view of an expanded log. Try failures with different remedies:

| Situation | Useful first action | Cost of a misleading message |
| --- | --- | --- |
| A scene references an excluded texture | Inspect the source object and target rule | Repeatedly editing a generated file that the next cook replaces |
| A shared worker can’t read the package | Route the attempt and storage response to the service owner | Changing a valid scene or asking every contributor to rebuild |
| The check stopped before examining the scene | Preserve the failed attempt and obtain a verdict | Treating an untested change as defective or safe |

Record time to a **correct next action**, who had to help and whether the next attempt checked the intended fix. Include unresolved cases. A shorter time to click Retry could mean the message made guessing easier.

For a frequently changed validator, keep sample inputs with expected diagnostic fields. Test that a rename updates the location, that the source link still opens and that a worker outage doesn’t produce an asset error. [Rust’s compiler UI tests](https://rustc-dev-guide.rust-lang.org/tests/ui.html) illustrate checking diagnostic output against expected files. A passing output comparison can’t establish that someone understands the message.

## Check successful runs too

Ask a tester to find the requested build, install the right variant and confirm the revision on the device. Count handoffs and manual steps. A successful job named `Package_2` can leave the tester opening several archives to identify the right one.

[Comparing tool telemetry with user feedback](../practice/tool-fit.md) · [Test self-service](../principles/defaults.md#test-self-service) · [Time to diagnose](../diagnosis.md) · [Hidden work](../hidden-work.md) · [Research on diagnostic usability](../sources/tools.md#diagnostic-usability)
