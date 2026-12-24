# Game Production Engineering

Local working draft. Start with the [question index](docs/index.md) or [a playtest deadline](docs/workers.md).
The titles, diagrams and links are a proposed structure, not finished articles.

## Write a page

Open the `.md` file in a text editor. Write below the title, above the `<!-- AUTHOR NOTES` block.
Use or discard the prompts. Remove the block when done. Keep relevant citations in the visible text.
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
rumdl check docs README.md CONTRIBUTING.md AGENTS.md
typos docs README.md CONTRIBUTING.md AGENTS.md
zensical build --clean --strict
```

[CI](.github/workflows/checks.yml) also checks the built pages and search for the note marker.
It does not deploy. Before any public release, review source, history, remaining drafts, citations and rights separately.
