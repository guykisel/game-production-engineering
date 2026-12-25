# Contributing

[Open an issue](https://github.com/guykisel/game-production-engineering/issues/new) for feedback, missing topics or public references. A page link and a sentence are enough. Issues and attachments are public. Don’t include anything confidential.

Feedback is welcome now. The editing notes below are for maintainers and future contributors. By submitting a contribution for inclusion, you agree to license your original guide text and illustrations under CC BY 4.0 and your original tooling under MIT. Only submit material you have the right to contribute under the [applicable license](LICENSE.md). See [rights and credits](RIGHTS.md) before supplying anyone else’s material.

## Fix a word

On GitHub, open the Markdown file in `docs/`, use the pencil, change the word and preview the diff.
Propose the change on a branch or fork and open a pull request. The title can be the whole explanation.
No issue, local setup, or template needed for a typo.

## Challenge a claim

A counterexample is useful even without replacement prose. Point to the sentence, say when it fails,
and include a public reference or a made-up example if possible. For instance, a spare build worker
cannot help a job still waiting for its inputs. Which kind of wait did the page mean?

Use only material you can share. No studio incidents, internal numbers, private links, screenshots or logs,
even in comments or review discussions. Label invented examples. Credit sources and distinguish assumptions from results.

## Plain English is fine

Write the point in your own words. If you use an assistant, ask for [format and link only](EDITING.md#format-and-link-only). You can also leave [a request or review note](EDITING.md#requests-and-review-comments) beside a paragraph. You don’t need an assistant to contribute. See the [prose and visual style guide](EDITING.md#style-guide) for examples.

## Add a page

Choose a [layer](GRAPH.md): external reference, game system or worked case. Link to the next layer using ordinary relative Markdown links.
Lead with what the reader needs to know or do. Explain technical terms in plain language and keep the important caveat with the answer.

Add the page to its layer’s index and `zensical.toml`. Label generated prose with the [AI-generated notice and page-specific edit link](README.md#write-a-page) below the title.
Keep that marker on existing drafts when making small fixes. Choose one page type and the most useful topic tags from the [topic guide](docs/topics.md). No generated HTML belongs in a pull request.

See the [preview instructions](README.md#optional-live-preview) if you want to try it locally.
If a check misreads a term, flag it for review rather than changing a correct spelling.
