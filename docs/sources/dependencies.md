---
tags: [Reference, Supply chain, Builds]
---

# Lock files and reproducible builds

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/dependencies.md)</span>

A locked dependency list does not by itself fix the tools, environment or steps needed to reproduce a build.

## Separate the host from the target

[vcpkg’s host dependencies](https://learn.microsoft.com/en-us/vcpkg/users/host-dependencies) include tools that must run on the build machine. Its [binary cache](https://learn.microsoft.com/en-us/vcpkg/users/binarycaching) can reuse built packages. Its separate [asset cache](https://learn.microsoft.com/en-us/vcpkg/concepts/asset-caching) concerns downloads such as source archives and tools. The asset caching documentation marks that feature experimental. Here “asset” doesn’t mean a texture.

## Where might another download come from?

- [PEP 517](https://peps.python.org/pep-0517/) defines `get_requires_for_build_wheel`. [pip’s build interface](https://pip.pypa.io/en/stable/reference/build-system/) explains how a backend can request additional build dependencies. Try tracing a source distribution rather than a prebuilt wheel.
- Compare [rejected PEP 665](https://peps.python.org/pep-0665/) with [PEP 751](https://peps.python.org/pep-0751/), especially “Locking build requirements for sdists.” A format for recording installation choices needn’t solve how to recreate every build environment.
- [NuGet package source mapping](https://learn.microsoft.com/en-us/nuget/consume-packages/package-source-mapping) covers transitive packages, but an existing global package can skip the source lookup. A warm restore alone is weak evidence that a fresh worker will use the intended source.

## What did we record?

[SLSA v1.2 provenance](https://slsa.dev/spec/v1.2/build-provenance) describes `resolvedDependencies` as useful for following the supply chain recursively. It also describes completeness as best effort at Build L3. Don’t infer that a dependency didn’t exist because it isn’t listed.

**Counterexample:** [Cargo source replacement](https://doc.rust-lang.org/cargo/reference/source-replacement.html) assumes identical source. If the game team changes the vendored library, track the patch separately instead of describing it as merely a different download location.

## In the guide

- [Package management for vendored dependencies](../game/package-management.md)
- [Network requirements for offline builds and releases](../game/offline-builds.md)
- [Provenance](../concepts/provenance.md)
- [Vendoring, pinning and provisioning](../terms/toolchains.md)
- [All source trails](index.md)

<!-- AUTHOR NOTES: Keep observations separate from the questions they suggest. Update source locators when changing editions. -->
