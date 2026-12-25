---
tags: [Explainer, Builds, Capacity, Operations]
defines: [worker image, worker images]
---

# What does it take to update a build worker?

> [!WARNING]
> **Generated draft · needs rewrite**

Is the goal to have a new compiler installed, or to get a working game build out of the new image? Check the host OS requirement and try compiling a shader. A version check can pass even when a required component is missing.

“Install the new compiler” sounds like a change to one program. What if the new compiler won’t run on the operating system in your worker image?

Take a historical example from [Apple’s Xcode requirements](https://developer.apple.com/xcode/system-requirements). Xcode 16.3 supported macOS Sequoia 15.2. Xcode 16.4 required at least 15.3. Even that small change in the tool version could put a working machine outside the supported range.

Checking the Xcode version alone can miss another dependency. In [a public runner-image report](https://github.com/actions/runner-images/issues/13014), a build on image `20250912.392` found Xcode 26 but couldn’t run the Metal compiler. That’s a reason to compile a representative shader when qualifying an image, not a claim about today’s runners.

## Can we still make the machine?

A **worker image** is a starting point for new machines. There’s a build process for that image, too. For example, [Packer’s Amazon EBS builder](https://developer.hashicorp.com/packer/integrations/hashicorp/amazon/latest/components/builder/ebs) can produce an Amazon Machine Image (AMI). [Validating a Packer template](https://developer.hashicorp.com/packer/docs/commands/validate) doesn’t establish that the resulting worker can run a job.

Suppose a base image drops a scripting runtime. The setup script that installs the build agent needs that runtime. The script fails before it can install anything. Trying the new compiler on a developer’s already configured machine won’t reveal this problem.

Follow one replacement all the way through:

1. Can the image build unattended from the intended base?
2. Can a **new instance** start from it, register and receive the right jobs?
3. Does a representative job select the expected tools, reach its caches and produce a usable package?
4. Can the previous release branch still build on an eligible worker?

## How much capacity can we take offline?

If two workers handle twelve jobs an hour, replacing one at a time sounds conservative. With ten arrivals an hour and six remaining slots, that rollout adds four jobs to the queue every hour. Can you bring up a replacement before retiring the old one?

Keep the previous image identifiable and check that it can still launch. An old image ID and a working recovery path are different things.

[The build system’s own lifecycle](build-system-sdlc.md) · [The queue after lunch](../capacity-ceiling.md) · [Rollback](../rollback.md) · [Cache coverage](../cache-coverage.md)

**Source trail:** [How do you test the machines that run the tests?](../sources/workers.md)

<!-- AUTHOR NOTES: Historical compatibility example, not current release guidance. The missing runtime and capacity calculation are separate synthetic scenarios. No claim about any particular image vendor or OS removing a dependency. -->
