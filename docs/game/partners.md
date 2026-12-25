---
tags: [Explainer, Collaboration, Workspaces]
---

# Partner workspaces and access

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/partners.md)</span>

Start with the work a partner needs to finish and verify. An art partner might need editable assets and a matching editor. A test partner might need a packaged game and diagnostics. A porting team might need source and an independently licensed SDK. These are examples, not permission templates.

Three questions often get bundled together:

1. **What can someone read?** [P4 protections](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_protect.html) can grant access by depot path. Native Git doesn’t provide equivalent general per-path read authorization within a shared repository. [Git’s documentation](https://git-scm.com/docs/git-config) recommends separate repositories for private data.
2. **What should a workspace contain?** [Git sparse checkout](https://git-scm.com/docs/git-sparse-checkout) selects a working set. It isn’t a confidentiality boundary.
3. **What changes can someone submit?** [GitHub push rules](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets) can restrict changes by path.

Include generated packages and reports in the access review. At handoff, can the partner complete an authorized task without waiting for an unrelated team to copy files each time? At project end, who closes out access?

[Planning translation, recording and review](../working/planning.md)

[Delayed builds and QA schedules](../qa-shift.md) · [Studio roles](../terms/studio.md) · [Distributed work](distributed.md) · [Content selection](selection.md)

<!-- AUTHOR NOTES: Distinguish authorized access from selection and performance. No real project topology or private policy details. -->
