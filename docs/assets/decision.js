// SPDX-License-Identifier: MIT
// Enhance the existing Markdown. No form submission, storage or remote calls.
'use strict';

function estimate(hours, minutes, cases) {
  // Compare tenths of a minute, including the cost of upkeep.
  const cost = Math.round(hours * 10) * 60;
  const saving = Math.round(minutes * 10);
  const net = saving * cases - cost;
  const threshold = !cost ? 0 : saving ? Math.ceil(cost / saving) : null;
  const count = threshold === null ? 'No break-even at zero saving' :
    `Break-even: ${threshold} useful ${threshold === 1 ? 'case' : 'cases'}`;
  const magnitude = Math.abs(net) < 600 ? `${Math.abs(net) / 10} min` :
    `${Number((Math.abs(net) / 600).toFixed(2))} h`;
  return `${count}. ${net === 0 ? 'Exactly even' : magnitude + (net > 0 ? ' ahead' : ' behind')} vs. doing nothing.`;
}

function record(fields, estimates) {
  const lines = ['# Engineering decision', '',
    'Prompts adapted from [Game Production Engineering](https://guykisel.github.io/game-production-engineering/decision/) © 2026 Guy Kisel and contributors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).'];
  for (const [prompt, answer] of fields) {
    lines.push('', `## ${prompt}`, '');
    // Keep arbitrary pasted notes literal in the exported Markdown.
    for (const line of (answer.trim() || 'Not recorded').split(/\r?\n/)) lines.push('    ' + line);
  }
  if (estimates.length) lines.push('', '## Estimates (equal value per hour, same period)', '', ...estimates);
  return lines.join('\n') + '\n';
}

function element(tag, text = '') {
  const node = document.createElement(tag);
  node.textContent = text;
  return node;
}

function addMatrixLinks() {
  const worksheet = document.querySelector('article a[href$="/decision/"]');
  if (!worksheet || !document.querySelector('#how-to-use-the-matrix')) return;
  for (const cell of document.querySelectorAll('article tbody td:first-child')) {
    const name = cell.querySelector('a')?.textContent.trim();
    if (!name) continue;
    const link = element('a', 'Start review →');
    link.href = worksheet.href + '#assess=' + encodeURIComponent(name);
    link.setAttribute('aria-label', `Start review: ${name}`);
    cell.append(element('br'), link);
  }
}

function addCalculator(anchor) {
  const panel = element('details');
  panel.className = 'decision-calc';
  panel.append(element('summary', 'Compare two options with doing nothing'),
    element('p', 'Use the same period for both options. These are illustrative inputs, not measurements.'));
  const options = [];
  for (const [name, defaults] of [['A', [12, 15, 72]], ['B', [4, 5, 72]]]) {
    const group = element('fieldset');
    group.append(element('legend', `Option ${name}`));
    const inputs = ['Build + upkeep (hours)', 'Minutes saved per case', 'Useful cases'].map((title, i) => {
      const label = element('label', title);
      const input = element('input');
      Object.assign(input, {type: 'number', required: true, min: 0, max: 1000000,
        step: i === 2 ? 1 : 0.1, value: defaults[i]});
      label.append(input);
      group.append(label);
      return input;
    });
    const result = element('output');
    const update = () => {
      const values = inputs.map(input => input.valueAsNumber);
      const valid = inputs.every(input => input.validity.valid);
      result.textContent = valid ? estimate(...values) :
        'Enter 0 to 1,000,000. Use whole cases and at most one decimal for time.';
      if (!valid) return `- ${name}: incomplete inputs, no estimate.`;
      return `- ${name}: ${values[0]} h cost, ${values[1]} min saved × ${values[2]} cases. ${result.textContent}`;
    };
    group.append(result);
    group.addEventListener('input', update);
    update();
    options.push(update);
    panel.append(group);
  }
  const include = element('input');
  include.type = 'checkbox';
  const label = element('label');
  label.append(include, ' Include both estimates in my Markdown file');
  panel.append(label);
  anchor.after(panel);
  if (location.hash === '#try-the-numbers') panel.open = true;
  return () => include.checked ? options.map(read => read()) : [];
}

function addWorksheet() {
  const list = document.querySelector('#decision-record ~ ol');
  const sample = document.querySelector('#a-completed-round ~ ol');
  const numbers = document.querySelector('#try-the-numbers');
  if (!list || !sample || !numbers || list === sample || list.children.length !== sample.children.length) return;
  const readEstimates = addCalculator(numbers);
  const sheet = element('div');
  sheet.className = 'decision-sheet';
  const fields = [];
  function field(prompt, rows) {
    const label = element('label', prompt);
    const input = element('textarea');
    input.rows = rows;
    input.autocomplete = 'off';
    input.spellcheck = false;
    label.append(input);
    sheet.append(label);
    fields.push([prompt, input]);
    return input;
  }
  const topic = field('Capability or decision', 2);
  const capability = new URLSearchParams(location.hash.slice(1)).get('assess');
  if (capability) topic.value = capability.replace(/\s+/g, ' ').trim();
  for (const [i, item] of Array.from(list.children).entries()) {
    field(`${i + 1}. ${item.textContent}`, 3);
    const hint = element('details');
    hint.append(element('summary', 'Example: late alerts'), element('p', sample.children[i].textContent));
    sheet.append(hint);
    if (i === 3) {
      const compare = element('a', 'Compare the cost of two options ↓');
      compare.href = '#try-the-numbers';
      compare.addEventListener('click', () => { document.querySelector('.decision-calc').open = true; });
      sheet.append(compare);
    }
  }
  field('Follow-up date and reviewer', 1);
  const download = element('button', 'Download Markdown');
  download.type = 'button';
  download.className = 'md-button md-button--primary';
  download.addEventListener('click', () => {
    const notes = fields.map(([prompt, input]) => [prompt, input.value]);
    const file = new Blob([record(notes, readEstimates())], {type: 'text/markdown;charset=utf-8'});
    const link = element('a');
    link.href = URL.createObjectURL(file);
    link.download = 'engineering-decision.md';
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 30000);
  });
  sheet.append(download);
  const back = element('a', 'Back to the decision record ↑');
  back.href = '#decision-record';
  document.querySelector('.decision-calc').append(back);
  list.replaceWith(sheet);
  if (topic.value) document.querySelector('#decision-record').scrollIntoView();
}

// Each station takes the next change only when both are available.
function pipeline(stages) {
  const free = stages.map(() => 0);
  return ['A', 'B', 'C'].map(change => {
    let ready = 0;
    const steps = stages.map((minutes, i) => {
      const start = Math.max(ready, free[i]);
      ready = start + minutes;
      free[i] = ready;
      return {start, end: ready};
    });
    return {change, steps, finish: ready};
  });
}

function addPipeline() {
  const example = document.querySelector('article #try-different-stage-times + p + .highlight');
  if (!example) return;
  const panel = element('fieldset');
  panel.className = 'pipeline';
  panel.append(element('legend', 'Minutes per change'));
  const controls = element('div');
  controls.className = 'pipeline-controls';
  const names = ['Build', 'Test', 'Install'];
  const inputs = names.map(name => {
    const label = element('label', name);
    const select = element('select');
    for (const minutes of [1, 2, 3]) select.append(new Option(minutes, minutes));
    select.value = '2';
    select.addEventListener('change', draw);
    label.append(select);
    controls.append(label);
    return select;
  });
  const reset = element('button', 'Reset');
  reset.type = 'button';
  reset.addEventListener('click', () => {
    for (const select of inputs) select.value = '2';
    draw();
  });
  controls.append(reset);
  const chart = element('div');
  chart.className = 'pipeline-chart';
  const result = element('output');
  function draw() {
    const stages = inputs.map(input => Number(input.value));
    const rows = pipeline(stages);
    const length = rows[2].finish;
    chart.style.gridTemplateColumns = `auto repeat(${length}, minmax(0, 1fr))`;
    chart.replaceChildren(element('small', 'Min'));
    for (let i = 1; i <= length; i++) chart.append(element('small', i));
    for (const row of rows) {
      chart.append(element('strong', row.change));
      for (let minute = 0; minute < length; minute++) {
        const stage = row.steps.findIndex(step => minute >= step.start && minute < step.end);
        const idle = minute < row.steps[0].start || minute >= row.finish;
        const cell = element('span', idle ? '' : stage < 0 ? '·' : names[stage][0]);
        if (!idle) cell.className = stage < 0 ? 'wait' : names[stage].toLowerCase();
        chart.append(cell);
      }
    }
    const spacing = Math.max(...stages);
    const ends = rows.map(row => row.finish).join(', ');
    const waits = rows.map(row => row.finish - row.steps[0].start - rows[0].finish);
    result.textContent = `Finish at minutes ${ends}. Waiting between steps: ${waits.join(', ')} min for A, B, C. ` +
      `At this pace: ${60 / spacing} installs per hour with continuous work.`;
  }
  draw();
  chart.setAttribute('aria-hidden', 'true'); // The output gives the times in reading order.
  panel.append(controls, chart, element('small', 'B = Build · T = Test · I = Install. Dots in a row mean waiting between steps.'), result);
  example.replaceWith(panel);
}

if (typeof document !== 'undefined') {
  addMatrixLinks();
  addWorksheet();
  addPipeline();
} else if (typeof module !== 'undefined') {
  module.exports = {estimate, record, pipeline};
}
