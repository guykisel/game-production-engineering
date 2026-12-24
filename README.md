# Game Production Engineering

Private working draft. [Open the field guide](docs/index.md). Nothing here is approved for publication.

- [Reference catalog](docs/concepts/index.md): short definitions, assumptions and external sources.
- [Game production systems](docs/index.md#game-production-systems): start with [code builds](docs/game/code-builds.md), [content cooks](docs/game/content-builds.md) or [version control](docs/game/version-control.md).
- [Worked examples](docs/cases.md): decisions illustrated with hypothetical cases.

See the [knowledge map](GRAPH.md) for how these fit together.

## Write a page

[Find drafts on GitHub](https://github.com/guykisel/game-production-engineering/search?q=%22Generated+draft%22+path%3Adocs&type=code) or search `docs/` locally for `Generated draft`.
The two-line warning below each title marks the whole page, including figures, as unreviewed. A typo fix does not change its status.
Rewrite the visible text in place. Check citations and examples, then remove the marker when you take responsibility for the page.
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
The preview includes unfinished pages. It is not a release candidate.

## Checks

With the environment active, run these commands from the repository root:

```sh
rumdl check docs README.md CONTRIBUTING.md AGENTS.md GRAPH.md
typos docs README.md CONTRIBUTING.md AGENTS.md GRAPH.md
zensical build --clean --strict
```

For Mermaid diagrams, use Node.js 22.12+ and run `npm ci --ignore-scripts` once, then `npm run lint:mermaid`.
This checks tracked Markdown and diagram files with [mermaid-lint](https://github.com/jasonworden/mermaid-lint) and renders diagrams locally. Add new files to Git first. GitHub may use a different Mermaid version.

[CI](.github/workflows/checks.yml) also checks the built pages and search for the note marker.
It does not deploy. Before any public release, review source, history, remaining drafts, citations and rights separately.
