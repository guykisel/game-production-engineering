// SPDX-License-Identifier: MIT
const test = require('node:test');
const assert = require('node:assert/strict');
const { estimate, record } = require('../docs/assets/decision.js');

test('compares the worked options with doing nothing', () => {
  assert.match(estimate(12, 15, 72), /48 useful cases. 6 h ahead/);
  assert.match(estimate(4, 5, 72), /48 useful cases. 2 h ahead/);
  assert.match(estimate(12, 15, 48), /Exactly even/);
  assert.match(estimate(12, 15, 24), /6 h behind/);
});

test('rounds up to a whole case and handles zero and decimal savings', () => {
  assert.match(estimate(1, 7, 8), /9 useful cases. 4 min behind/);
  assert.match(estimate(0.1, 0.1, 60), /60 useful cases. Exactly even/);
  assert.match(estimate(1, 0, 100), /No break-even/);
  assert.match(estimate(0, 0, 0), /Exactly even/);
});

test('exports partial notes as literal Markdown and estimates only on request', () => {
  const note = record([['Evidence', 'One\n# Two'], ['Next', '']], []);
  assert.match(note, /    One\n    # Two/);
  assert.match(note, /Not recorded/);
  assert.doesNotMatch(note, /## Estimates/);
  assert.match(record([], ['- A: 6 h ahead']), /## Estimates[^]*6 h ahead/);
});

const {pipeline} = require('../docs/assets/decision.js');
test('faster builds bring the first result forward but tests can still set the pace', () => {
  const finishes = stages => pipeline(stages).map(row => row.finish);
  assert.deepEqual(finishes([2, 2, 2]), [6, 8, 10]);
  assert.deepEqual(finishes([1, 2, 2]), [5, 7, 9]);
  assert.deepEqual(finishes([1, 1, 1]), [3, 4, 5]);
});

test('all stage settings respect station capacity and allow independent work to overlap', () => {
  const times = [1, 2, 3];
  for (const build of times) for (const check of times) for (const install of times) {
    const stages = [build, check, install];
    const rows = pipeline(stages);
    rows.forEach(({steps, finish}, i) => {
      assert.equal(finish, build + check + install + i * Math.max(...stages));
      steps.forEach(({start, end}, j) => {
        assert.equal(end - start, stages[j]);
        if (i) assert.ok(start >= rows[i - 1].steps[j].end);
        if (j) assert.ok(start >= steps[j - 1].end);
      });
    });
  }
});
