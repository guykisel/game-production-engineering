---
tags: [Explainer, Supply chain, Builds]
---

# Package management for vendored dependencies

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/package-management.md)</span>

Keeping a copy of a [dependency](../concepts/build-graph.md#needed-when "The importer can need a library that never ships to players.") in the project leaves the team responsible for version selection, updates and verification.

A library used by an image importer gets a security update. You have a copy in Perforce. Which version? Did someone patch it locally? Which editors, build workers and supported game branches still use it?

Keeping a copy can save every developer a download from an external registry. It also means the copy you have today will still be there tomorrow, fix or no fix.

## Vendoring and package managers can work together

A package manager can help select compatible versions and record indirect dependencies. [Unity’s lock file](https://docs.unity3d.com/6000.0/Documentation/Manual/upm-conflicts-auto.html) records the result of resolving the project’s package graph. Some package managers even do the [vendoring](../terms/toolchains.md): [Cargo’s `vendor` command](https://doc.rust-lang.org/cargo/commands/cargo-vendor.html) gathers dependency sources into a local directory.

You can use a package manager when preparing an update without asking every workstation to resolve dependencies on every build.

## Follow the fix

1. **Identify the copy.** Record its source, version, approved file identity and local changes. A lock file alone won’t describe an unrecorded edit to a copied file.
2. **Find its consumers.** Include indirect dependencies and tools. An importer might never ship to players but still process every asset a partner sends.
3. **Review the update.** Check what else changed, including transitive packages. Verify the files against a trusted record and test the project’s local changes.
4. **Confirm adoption.** Check what each affected branch and worker actually ran. Updating a central copy doesn’t update a separately vendored one.

A useful test of the process: if a new advisory arrived today, would it reach someone who could find those copies? [Automated dependency alerts](https://docs.github.com/en/code-security/concepts/supply-chain-security/supply-chain-security) depend on what the tool can identify. Check whether it sees the bundled library before relying on silence.

[Vendoring and pinning](../terms/toolchains.md) · [Offline delivery](offline-builds.md) · [Project customizations](../tool-merge.md) · [Provenance](../concepts/provenance.md)

**Source trail:** [Lock files and reproducible builds](../sources/dependencies.md)

<!-- AUTHOR NOTES: Synthetic advisory. A package manager does not guarantee safe inputs, and manual management is possible. Separate artifact identity, review, inventory and rollout. -->
