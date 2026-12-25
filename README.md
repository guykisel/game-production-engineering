# Game Production Engineering

[Game Production Engineering](https://guykisel.github.io/game-production-engineering/) · [Research library](docs/sources/index.md) · [Browse Markdown](docs/index.md) · [Terminology](docs/terms/index.md)

Public work in progress. Generated drafts still need human review. This independent guide does not represent an employer.

[Give feedback or suggest a topic](https://github.com/guykisel/game-production-engineering/issues/new) · [Editorial workflow](EDITING.md) · [Style guide](EDITING.md#style-guide) · [Rights and credits](RIGHTS.md)

Original guide and illustrations: [CC BY 4.0](LICENSE.md#guide-and-illustrations-cc-by-40). Tooling: [MIT](LICENSES/MIT.txt). [How to credit the guide and what’s excluded](LICENSE.md).

## What belongs here

This is a reference on **game DevOps and game production engineering** for practitioners and people in adjacent disciplines. Connect knowledge scattered across manuals, articles, talks and individual experience. Explain conflicting terms and practices without inventing a consensus. See [purpose and scope](docs/scope.md).

Game engineering builds the game. Game production engineering builds, operates and improves the systems people use to make it. That includes artists, designers, QA, production, release teams and anyone else who depends on those systems.

**Link to existing knowledge. Write the part a game team would still have to figure out.** A good reference on queueing already exists. What happens when only two workers can cook for the target needed at today’s playtest? That belongs here. So does explaining why a [build](docs/terms/build.md) means different things to the person compiling it and the person distributing it.

Start with concrete facts. Explain how they combine in game production, then show how the answer changes with circumstances. Leave room for arguments about what’s worth investing in and why. Readers should be able to disagree with a recommendation and still use the rest of the guide.

## Ways in

- [A–Z glossary](docs/glossary.md) · [Concepts and when to use them](docs/concepts/index.md)
- [Assess AI investments](docs/agent-impact.md) · [Plan room for discovery](docs/role/mandate.md) · [Find hidden work](docs/role/friction.md)
- [The discipline and the job](docs/role/index.md) · [Hiring a build engineer](docs/role/hiring.md)
- [Start with your situation](docs/start.md): find an entry point even if you don’t know what to call the problem.
- [Decision worksheet](docs/decision.md): compare alternatives, try a change and check the result.
- [Maturity matrix](docs/maturity.md): assess a particular workflow using evidence, not a studio-wide score.
- [Research library](docs/sources/index.md): follow a claim to papers, slides, code and disagreements.
- [Reference catalog](docs/concepts/index.md): short definitions, assumptions and external sources.
- [Game production systems](docs/index.md#game-production-systems): start with [code builds](docs/game/code-builds.md), [content cooks](docs/game/content-builds.md) or [version control](docs/game/version-control.md).
- [Worked examples](docs/cases.md): decisions illustrated with hypothetical cases.
- [Browse by topic](docs/topics.md): follow a subject across layers without a required reading order.

For a worked reading path, start with [Goodhart’s law](docs/concepts/goodharts-law.md), [measure a build farm](docs/game/indicators.md) and then [turn it off on paper](docs/shutdown.md).

See the [knowledge map and editorial guide](GRAPH.md) for page types, examples and evidence standards. [Small corrections](CONTRIBUTING.md) don’t require a new article.

## Write a page

[Find drafts on GitHub](https://github.com/guykisel/game-production-engineering/search?q=%22AI-generated%22+path%3Adocs&type=code) or search `docs/` locally for `**AI-generated** · Edits welcome.`.
For a generated draft, put this notice immediately below the title. Replace `docs/index.md` with the actual file path:

```markdown
> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/index.md)</span>
```

The span keeps repeated edit invitations out of the local search index without hiding them on the page. The notice covers the page and its figures until a human accepts responsibility for them. Check claims, citations and examples. Keep accurate wording or revise it as needed. Small fixes don’t change review status. Only a human may approve removing the notice.
Use or discard the `<!-- AUTHOR NOTES` block at the end. Keep citations in the visible text.
Comments are readable in source and history. Never put anything confidential there.

For small fixes, see [Contributing](CONTRIBUTING.md). No installation is needed to edit Markdown.

## Optional live preview

With Python 3.12 or 3.13, create an environment once. On Windows with PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: --require-hashes -r requirements.txt
.\.venv\Scripts\zensical.exe serve -a 127.0.0.1:8000
```

On macOS or Linux:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: --require-hashes -r requirements.txt
.venv/bin/zensical serve -a 127.0.0.1:8000
```

Open <http://127.0.0.1:8000/>. Save to refresh. Stop with Ctrl+C. To restart, repeat just the serve command.
The published site also includes unfinished pages. Comments are public in the repository.

## Checks

For the same full check as CI, activate the preview environment, run `npm ci --ignore-scripts` once and then `npm run check` from the repository root. Stop the preview first so both builds don’t write the same files. To run just the Python-side checks:

```sh
rumdl check docs README.md CONTRIBUTING.md AGENTS.md GRAPH.md EDITING.md RIGHTS.md LICENSE.md
typos docs README.md CONTRIBUTING.md AGENTS.md GRAPH.md EDITING.md RIGHTS.md LICENSE.md
rumdl check-assets docs --exclude assets/decision.js --exclude assets/decision.css --exclude assets/search-help.js
python -m unittest discover -s tools
zensical build --clean --strict
python tools/check_site.py
```

The full check also runs `node --test tools/decision.test.cjs tools/search-help.test.cjs` for the calculator, Markdown export and search suggestions. The worksheet and search assets are referenced by Zensical configuration rather than Markdown, so `check_site.py` checks the rendered asset links instead.

For Mermaid diagrams, use Node.js 22.12+ and run `npm ci --ignore-scripts` once, then `npm run lint:mermaid`.
This checks tracked Markdown and diagram files with [mermaid-lint](https://github.com/jasonworden/mermaid-lint) and renders diagrams locally. Add new files to Git first. GitHub may use a different Mermaid version.

[CI](.github/workflows/checks.yml) runs the same checks, including search coverage and the absence of drafting notes from rendered pages.
Successful pushes to `main` deploy `site/` to GitHub Pages. Pull requests run checks without deploying. Never include private information, even in comments or commit history.
