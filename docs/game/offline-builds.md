---
tags: [Explainer, Supply chain, Delivery, Operations]
---

# We vendored everything. Can we ship without internet access?

> [!WARNING]
> **Generated draft · needs rewrite**

What happens on the first request for a package the mirror doesn’t have? And if every dependency is available, can the studio still sign the result?

A clean worker syncs the game, compiler, SDK and plugins from internal storage. It builds a package without contacting the public internet. The next step is signing.

What does the signing service need? If the answer is “another team runs it,” you’ve found the next person to ask, not the end of the dependency list.

## Follow the request past the worker

Imagine a reporting service that creates a fresh Python environment for each job. Unless configured otherwise, [pip uses PyPI](https://pip.pypa.io/en/stable/cli/pip_install/) as its package index. The game repository might contain every dependency the compiler needs and none of the packages that service installs.

An internal repository can help. But an [Artifactory remote repository](https://docs.jfrog.com/artifactory/docs/remote-repositories) is a caching proxy. It fetches artifacts on demand. Yesterday’s successful run might tell you nothing about the first request for a new platform’s package.

A public example from another ecosystem: [npm’s account of the 2016 left-pad incident](https://blog.npmjs.org/post/141577284765/kik-left-pad-and-npm) describes installation failures several dependencies away from the unpublished package. Projects didn’t have to name it directly to need it.

Some dependencies aren’t downloads. A host might synchronize its clock with an external [time source](https://www.rfc-editor.org/rfc/rfc5905.html). Losing contact doesn’t instantly make the clock wrong. Ask how long the service can meet its time requirements and what happens on a fresh start.

## Two questions worth asking separately

- **Availability:** Can a replacement instance obtain every required input while the upstream service is unavailable? Check a cold start as well as a warm retry in an isolated test environment.
- **Trust:** Who approved the inputs? [Pinned versions and locally recorded hashes](https://pip.pypa.io/en/stable/topics/secure-installs/) can help verify that the expected files arrived. They don’t tell you whether those files were safe when selected.

A reporting outage might delay a dashboard. A required signing service can stop a release. Mark which steps can wait, which must succeed and who can verify the difference. If an external approval is mandatory, state that limit rather than promising offline delivery.

[The game runs offline. Does the studio?](distributed-dependencies.md) · [Managing vendored packages](package-management.md) · [Vendoring](../terms/toolchains.md) · [Hermetic builds](../concepts/reproducibility.md) · [Third-party dependencies](supply-chain.md) · [Worker images](worker-images.md)

**Source trail:** [What does a lock file leave out?](../sources/dependencies.md)

<!-- AUTHOR NOTES: Independent examples of service dependencies. No universal claim about signing, time synchronization or package management. A local proxy does not imply all required packages are already stored or reviewed. -->
