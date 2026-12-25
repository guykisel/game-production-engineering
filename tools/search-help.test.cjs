// SPDX-License-Identifier: MIT
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const {suggestedPages, searchHints} = require('../docs/assets/search-help.js');

test('suggestions require a subject and symptom, not a specific sentence', () => {
  for (const [query, path] of [
    ['Console showing outdated art', 'game/stale-content/'],
    ['why does Unity compile everything', 'game/incremental/#incremental-compilation-by-engine'],
    ['BUILD stuck in queue', 'game/build-farms/'],
    ['tests pass on second try', 'flaky/'],
    ['game won’t launch', 'role/#example-successful-package-launch-failure'],
    ['why do jobs wait overnight', 'game/build-farms/'],
    ['idle CI runners', 'game/build-farms/'],
    ['intermittent suite failures', 'flaky/']
  ]) assert.deepEqual(suggestedPages(query).map(([url]) => url), [path], query);
});

test('unrelated searches and partial words do not get article suggestions', () => {
  for (const query of ['queue', 'scripting', 'restart old server', 'new player art',
    'build time', 'artillery wrong', 'idempotent', 'quantum zucchini', '']) {
    assert.deepEqual(suggestedPages(query), [], query);
  }
});

test('links stay under the project path and point to real guide articles', () => {
  for (const path of [...searchHints.map(row => row[2]), 'start/', 'glossary/']) {
    const url = new URL(path, 'https://example.org/guide/');
    assert.ok(url.href.startsWith('https://example.org/guide/'));
    const article = 'docs/' + url.pathname.slice('/guide/'.length, -1);
    assert.ok(fs.existsSync(article + '.md') || fs.existsSync(article + '/index.md'), path);
  }
});
