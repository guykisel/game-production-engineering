# Rights and credits

> [!WARNING]
> **Generated draft · needs rewrite**

This is an editorial checklist, not legal advice or a license grant. The guide has **no general reuse license yet**. [Public on GitHub](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) doesn’t mean public domain. A future license can cover only rights the contributors can grant. A cited work keeps its own terms.

## Do we need the original material?

- **Link or summarize:** normally link to the lawful original, describe the fact in your own words and cite it. A callout can explain a finding without quoting the speaker. Don’t paste an abstract or paraphrase a passage sentence by sentence.
- **Quote:** when the precise wording matters, verify it against the original, preserve its meaning, mark omissions and give a page or timestamp. State why the words matter. Credit is not permission. Check the basis below before publication.
- **Illustrate:** prefer an original diagram based on facts or a clearly labeled synthetic example. Cite the data and check any database terms. A screenshot of a slide, a crop, a translation or a close redraw can still require permission. A speaker may not own the game art on their slide.
- **Code and other assets:** check the particular file and revision, not just the repository badge. Software licenses can require notices, source or other conditions. A code license might not cover documentation, logos, fonts or artwork. Link to code by revision when a copy isn’t needed.

## Before copying or adapting

Check the exact item, rights holder, license version and exclusions. Consider both the website and the downloadable repository, including forks and downstream reuse. Check privacy, publicity and trademarks separately. When uncertain, link instead.

| Basis | Editorial action |
| --- | --- |
| Verified public domain or [CC0](https://creativecommons.org/publicdomain/zero/1.0/) | Record how you established that status for this item and jurisdiction. Give provenance anyway. |
| [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en) | Credit the requested parties, link to the original and license, retain supplied notices and identify changes, including prior modifications. Don’t imply endorsement. |
| [CC BY-SA](https://creativecommons.org/licenses/by-sa/4.0/) | For a shared adaptation, use the required or [compatible license](https://creativecommons.org/compatible-licenses/). An unchanged work in a collection is different. Identify its scope explicitly. |
| [NonCommercial](https://creativecommons.org/licenses/by-nc/4.0/) | Don’t infer noncommercial use from free access. Prefer a link unless the use and downstream restrictions are understood and accepted, or separate permission covers them. |
| [NoDerivatives](https://creativecommons.org/licenses/by-nd/4.0/) | Don’t distribute an adaptation on that basis. Check before annotating, cropping or translating. For unchanged copies, meet the other conditions too. |
| Unknown, all rights reserved or custom terms | Link, or obtain specific permission covering media, edits and redistribution. Don’t present permission for this site as a license for everyone else. |
| Statutory exception | Document the specific purpose, jurisdiction, amount needed and effect on the original’s market. Escalate uncertain cases for qualified review or omit the copy. |

Conditions combine. Read the actual license, not just its icon. [Creative Commons FAQ](https://creativecommons.org/faq/) covers adaptations, collections and attribution. [US fair use](https://www.copyright.gov/fair-use/) has no automatic safe word count or image percentage. [UK fair dealing](https://www.gov.uk/guidance/exceptions-to-copyright) has different conditions. Never assume that education, attribution or a short excerpt settles the question.

## Source inventory and reuse register

`python -X utf8 tools/guide.py sources` lists guide citations and where they occur. **Default for every unrecorded source: license not assessed; link only.** This is a workflow status, not a finding about the source’s license. Don’t spend time classifying a whole domain or assign permissions from a URL. Record verified rights below when investigating reuse, even if the decision is not to copy.

For each reused item, put a visible credit beside it, not just in this file. For example: *Title* by Creator (link to original), copyright notice, license with link, changes made. Retain any required disclaimers. See [attribution examples](https://wiki.creativecommons.org/wiki/Recommended_practices_for_attribution).

Add one entry per item here with:

- Guide page and asset path or quoted passage location.
- Work, creator, rights holder, exact URL, revision or timestamp and date checked.
- License name, version, link and scope, or the exact permission or exception relied on. Keep confidential correspondence out of Git.
- Changes, credit location, downstream restrictions, decision and any expiry or recheck condition.

**Current register:** no third-party reproductions recorded. The original SVGs in `docs/figures/` are guide illustrations. The blockquoted diagnostics in [the failure example](docs/diagnosis.md) and [the lint example](docs/build-will-catch-it.md) are synthetic messages, not published logs. This inventory isn’t a legal clearance of every sentence.

## Choosing a license for this guide

For reusable prose and original figures, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) would allow adaptation, translation and commercial use with attribution. BY-SA would require compatible terms on shared adaptations. Neither option should silently cover third-party material. For original tooling, consider a [software license such as MIT](https://choosealicense.com/licenses/mit/) separately.

Before adopting terms, confirm contributor rights, exclusions and the intended terms for [future contributions](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service#6-contributions-under-repository-license). A CC grant cannot simply be revoked for compliant recipients. Don’t assume every generated passage carries copyright: the [US Copyright Office report on AI and copyrightability](https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-2-Copyrightability-Report.pdf) distinguishes human expression and creative selection or arrangement from purely generated output.
