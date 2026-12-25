"""Check the clean Zensical output against the Markdown tree, without a server."""

import json
from pathlib import Path


def route(path):
    path = path.parent if path.name == 'index.md' else path.with_suffix('')
    return '' if not path.parts else path.as_posix() + '/'


def check(root):
    docs = root / 'docs'
    site = root / 'site'
    expected = {route(p.relative_to(docs)) for p in docs.rglob('*.md')}
    index = json.loads((site / 'search.json').read_text(encoding='utf-8'))
    actual = {item['location'].split('#')[0] for item in index['items']}
    if '' not in expected or expected != actual:
        raise ValueError(f'Search coverage: missing {sorted(expected - actual)}, '
                         f'unexpected {sorted(actual - expected)}')
    for slug in sorted(expected):
        page = site / slug / 'index.html'
        if not page.is_file() or not page.stat().st_size:
            raise ValueError(f'Missing or empty: {page}')
    for path in site.rglob('*'):
        if path.suffix in {'.html', '.json'} and b'AUTHOR NOTES' in path.read_bytes():
            raise ValueError(f'Editorial notes exposed in {path}')
    print(f'{len(expected)} pages built and indexed; no editorial note markers found.')


if __name__ == '__main__':
    check(Path(__file__).resolve().parents[1])
