---
tags: [Reference, Workspaces, Operations]
---

# Validation of build worker images

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/workers.md)</span>

A successful image build and a successful game build on that image are different checks.

## A public image build

Follow the GitHub runner-images [macOS Packer template](https://github.com/actions/runner-images/blob/f389ecfaff086fbae2f97064f17f97e90dc1b8e7/images/macos/templates/xcode-27.arm64.anka.pkr.hcl) to [Xcode installation](https://github.com/actions/runner-images/blob/f389ecfaff086fbae2f97064f17f97e90dc1b8e7/images/macos/scripts/build/Install-Xcode.ps1) and [Xcode tests](https://github.com/actions/runner-images/blob/f389ecfaff086fbae2f97064f17f97e90dc1b8e7/images/macos/scripts/tests/Xcode.Tests.ps1). Look for version selection, first-launch status and simulator checks. These are independently inspectable decisions about what “installed” means.

Now read [a report of a missing Metal toolchain](https://github.com/actions/runner-images/issues/13014). It concerns a different, earlier image. It’s a useful prompt for another acceptance test, not evidence that the linked template currently fails.

## A workspace is another part of the machine

Compare the [P4 server’s client types](https://help.perforce.com/helix-core/server-apps/p4sag/current/Content/P4SAG/performance.readonly.html) with the [Jenkins P4 plugin’s workspace type enum](https://github.com/jenkinsci/p4-plugin/blob/cbec732c1ee60559b5f5e6f5bef8e0435ce7d23c/src/main/java/org/jenkinsci/plugins/p4/workspace/WorkspaceSpecType.java). The server manual lists `partitioned-jnl`; that value isn’t in this enum. Verify the actual integration path before assuming either blanket support or impossibility.

[View mapping unit tests](https://github.com/jenkinsci/p4-plugin/blob/cbec732c1ee60559b5f5e6f5bef8e0435ce7d23c/src/test/java/org/jenkinsci/plugins/p4/unit/workspace/ManualWorkspaceImplTest.java) check string transformations. [Workspace spec tests](https://github.com/jenkinsci/p4-plugin/blob/cbec732c1ee60559b5f5e6f5bef8e0435ce7d23c/src/test/java/org/jenkinsci/plugins/p4/client/WorkspaceSpecTest.java) go further, checking behavior such as the change visible after a sync. Which check would catch a worker getting the wrong release branch?

**Recovery:** [Jenkins’ backup guidance](https://www.jenkins.io/doc/book/system-administration/backing-up/) includes starting a restored controller. Add a representative job: can the restored service still schedule the worker that just passed its own tests?

## In the guide

- [Updating a build worker image](../game/worker-images.md)
- [Choosing a P4 workspace type for CI](../game/p4-clients.md)
- [Development and testing of the build system](../game/build-system-sdlc.md)
- [The rollback job needs the build server that just broke](../rollback.md)
- [All source trails](index.md)

<!-- AUTHOR NOTES: Keep observations separate from the questions they suggest. Update source locators when changing editions. -->
