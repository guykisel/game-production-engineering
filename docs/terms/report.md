---
tags: [Reference, Verification, Operations]
defines: [report]
---

# Report

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/report.md)</span>

A tester reports a missing item, an automated test writes a report and a dashboard reports zero failures. Find out which record each person saw before deciding they disagree.

## From a game session to a dashboard

| Record | What to look for |
| --- | --- |
| Player or tester report | What the person did, what they expected, what appeared and which version ran. |
| Machine-readable result file | The case, attempt, outcome and any checks that were skipped. [NUnit XML](https://docs.nunit.org/articles/nunit/technical-notes/usage/Test-Result-XML-Format.html) distinguishes a test run from the individual cases. |
| Imported summary | Whether the viewer retained the platform and attempt. [GitLab’s JUnit reports](https://docs.gitlab.com/ci/testing/unit_test_reports/) can ignore duplicate test names. Uploading a report doesn’t determine job status. |

If desktop and handheld both submit a case named `LoadOldSave`, compare the two original files before scheduling another run. A viewer might show one passing row while the handheld file contains a failure.

[Follow a missing result](../game/test-reports.md) · [Compare report delivery orders](../sources/test-reports.md)
