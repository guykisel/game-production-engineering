---
tags: [Reference, AI, Verification]
---

# Checking AI-generated reference material

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/writing.md)</span>

An AI-generated article needs checks at the level of individual claims. A citation can support only part of a sentence. Two sources may describe the same incident.

For example, “Studios run multiplayer tests on real clients” makes a broad claim about practice. A talk about a specific client test at one studio provides narrower evidence.

[Rare’s presentation](https://gdcvault.com/play/1026366/Automated-Testing-of-Gameplay-Features) (PDF pages 44–49) shows a test switching to the second client to check the angle of a ship’s wheel. That tells us [what was observed](multiplayer.md) without guessing how the lab was set up.

## Before writing

[STORM](https://aclanthology.org/2024.naacl-long.347/) researches a topic from several perspectives before outlining an article. Its authors report benefits for organization and breadth, but also problems such as carrying source bias into the article. The [implementation](https://github.com/stanford-oval/storm) is available to inspect. For a guide entry, ask separately what the test author, the person operating the lab and the person interpreting a failure need to know.

[Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) found that the position of evidence affected retrieval in the models and tasks studied. Give the writer a few relevant passages with page numbers and qualifications, not an undifferentiated pile of documents.

## After writing

- [FActScore](https://aclanthology.org/2023.emnlp-main.741/) separates a passage into individual factual claims. A sentence can be partly correct.
- [ALCE](https://aclanthology.org/2023.emnlp-main.398/) evaluates citation quality separately from fluent writing. Does each source support the claim beside it? Which claims have no support?
- [Chain-of-Verification](https://aclanthology.org/2024.findings-acl.212/) separates drafting from answering verification questions. Check the original before consulting the draft’s answer.
- [DeepResearch Bench](https://arxiv.org/abs/2506.11763) separates report quality from retrieval and citation evaluation. A readable article might still have missed the strongest counterexample.

None of these studies establishes how much editing this guide needs. A practical question for a reviewer is whether checking the draft took less work than writing an accurate page from the same evidence.

## What can a prose check catch?

[Lead with what matters](https://www.nngroup.com/articles/inverted-pyramid/). A tool can flag “at the time of writing.” It can’t decide whether the date matters or whether the answer is buried halfway down the page.

[Wikipedia’s editing notes](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) describe vague attributions, inflated praise, repeated contrasts and chatbot residue. These are clues for an editor. [Kobak and colleagues](https://arxiv.org/abs/2406.07016) studied changes in word frequency across millions of biomedical abstracts. A trend across a collection doesn’t identify who wrote a sentence.

### Local prose checks

These examples come from reading the linked implementations. They don’t establish false alarm rates, package safety or editing time saved.

- [Vale metrics](https://vale.sh/docs/checks/metric) support [scoped formulas](https://github.com/vale-cli/vale/blob/e66eb3a1d8d2fe1fb5519d3fc1c380945f0f01a1/internal/check/metric.go). A paragraph of instructions and a table of technical names need different treatment. The [Automated Readability Index](https://en.wikipedia.org/wiki/Automated_readability_index) uses characters per word and words per sentence. Neither measures whether a procedure works.
- [Slopless](https://github.com/berelevant-ai/slopless/blob/abfe9b99021ccf6d4c1754dc7064364f730d6fb5/src/rules/syntactic-patterns/generalization/universalizing-claims.ts) looks for combinations such as a claim about what everyone knows. The subject and verb matter. “Every worker ran the test” can describe an exact count.
- [Sloptrim](https://github.com/seyedehsanhadi/sloptrim/blob/4ad3d386aa6129095dd61214c9ccaef8d21399d6/scripts/detect.py#L602-L605) includes patterns for unresolved citation markup. In isolation, the pattern also matches the identifier `contentReference`. Review the rendered text before changing it.
- [proselint](https://github.com/amperser/proselint/blob/dbed789caae662d06c7c8a5a13dd31f1acd36f5c/proselint/checks/weasel_words.py) flags “very” with an exception for “very well.” A mode named “Very High” may require the exact UI label.
- [write-good](https://github.com/btford/write-good/blob/6940b034c6f5a7e101c01a24d651a778fc3fe435/lib/lexical-illusions.js) compares adjacent tokens without regard to case. This can catch a repeated word across a line break. Punctuation attached to a word changes the token.
- [alex](https://github.com/get-alex/alex/blob/9a57595d1050d8fff99dc073670ee2bb41c925f6/index.js) passes extracted prose to language checks for exclusionary terms and profanity. A quotation, a diagnostic message and editorial guidance can require different responses to the same word.

For this guide, an editor can use scores to select paragraphs for inspection. Keep wording that conveys a necessary distinction, such as “Count distinct changes, not just jobs.” A style match does not establish authorship.

## Testing whether readers can use an answer

A reader can find the intended page and still choose the wrong action. In [Digital.gov’s paraphrase testing example](https://digital.gov/guides/plain-language/test/paraphrase-testing/), readers described a letter as clear, but several would have acted differently from what the writer intended.

- **Finding an answer.** [GOV.UK’s moderated testing guide](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) recommends tasks that do not give away the route. Let readers choose search or navigation. [Tree testing](https://www.nngroup.com/articles/tree-testing/) isolates category labels and hierarchy. It leaves out search, page layout and the article itself.
- **Interpreting an answer.** [Nielsen Norman Group’s content testing guidance](https://www.nngroup.com/articles/testing-content-websites/) recommends people familiar with the problem. Ask them to explain the result in their own words and identify the passage they would send to a colleague.
- **Using an answer.** Change one fact. For example, a previous build launches but lacks the level under test. A reader who recommends it for a launch check may correctly reject it for the playtest. [GOV.UK’s benchmarking guidance](https://www.gov.uk/service-manual/measuring-success/usability-benchmarking-a-website-or-whole-service) distinguishes completion, abandonment, mistaken success and confidence.

[W3C recommends involving people with disabilities](https://www.w3.org/WAI/test-evaluate/involving-users/) alongside standards checks. A successful session with one setup does not establish accessibility for other readers.

[How this guide works](../scope.md) · [Source trails](index.md)

<!-- AUTHOR NOTES: Research techniques applied by analogy. No claim that an external AI service reviewed this project or that a particular model is necessary. -->
