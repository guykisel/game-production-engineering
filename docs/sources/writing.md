---
tags: [Reference, AI, Verification]
---

# Can an agent draft a useful reference page?

> [!WARNING]
> **Generated draft · needs rewrite**

An agent can draft an explanation. **Check what each source actually establishes before you use it.** A citation can support half a sentence. A second citation may be another account of the same incident.

Suppose an agent writes, “Studios run multiplayer tests on real clients.” A talk shows a test checking the view from a second client. Did it use a separate device? Did the speaker say how common that practice is?

There’s a narrower sentence worth keeping: [Rare’s presentation](https://gdcvault.com/play/1026366/Automated-Testing-of-Gameplay-Features) (PDF pages 44–49) shows a test switching to the second client to check the angle of a ship’s wheel. That tells us [what was observed](multiplayer.md) without guessing how the lab was set up.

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

[Vale](https://vale.sh/docs) lets editors scope rules to parts of Markdown. [Slopless](https://github.com/berelevant-ai/slopless) documents local textlint rules for boilerplate and sweeping claims. Don’t treat a match as a verdict. “Count distinct changes, not just jobs” tells you what to measure. Removing the contrast loses the point.

[How this guide works](../scope.md) · [Source trails](index.md)

<!-- AUTHOR NOTES: Research techniques applied by analogy. No claim that an external AI service reviewed this project or that a particular model is necessary. -->
