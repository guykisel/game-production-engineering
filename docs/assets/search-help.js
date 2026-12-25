// SPDX-License-Identifier: MIT
// Optional links for empty searches, not an alternative index or a query log.
'use strict';

// Require both a subject and a symptom. Keep unfamiliar queries unclassified.
const searchHints = [
  [/\b(art|assets?|textures?|console|content)\b/, /\b(old|outdated|stale|wrong|yesterday|unchanged|not updated)\b/,
    'game/stale-content/', 'Diagnosing stale content'],
  [/\b(unity|scripts?|assemblies)\b/, /\b((re)?compil(e[sd]?|ing|ation)|rebuild\w*)\b/,
    'game/incremental/#incremental-compilation-by-engine', 'Incremental compilation by engine'],
  [/\b(builds?|jobs?|workers?|runners?|ci)\b/, /\b(queue[ds]?|stuck|wait(s|ing)?|pending|idle)\b/,
    'game/build-farms/', 'Build queues and worker availability'],
  [/\b(tests?|suite|checks?)\b/, /\b(retr(y|ies|ied)|reruns?|second (try|attempt)|flaky|intermittent)\b/,
    'flaky/', 'Interpreting a passing retry'],
  [/\b(builds?|games?|installer|package)\b/, /\b(crash(es|ed|ing)?|won['’]t (launch|start))\b/,
    'role/#example-successful-package-launch-failure', 'Launch failure after a successful build']
];

function suggestedPages(query) {
  const text = query.toLowerCase().replace(/\s+/g, ' ');
  return searchHints.filter(([subject, symptom]) => subject.test(text) && symptom.test(text))
    .map(([, , path, label]) => [path, label]);
}

function installSearchHelp(base) {
  // Zensical 0.1.8 uses an open shadow root. If the dialog changes, leave
  // native search alone. Don't replace its input, results or keyboard behavior.
  const attached = new WeakSet();
  document.addEventListener('focusin', event => {
    const input = event.composedPath()[0];
    if (!input.matches?.('input[role="combobox"][name="search"]') || attached.has(input)) return;
    const dialog = input.closest('dialog[aria-label="Search"]');
    const status = dialog?.querySelector('[role="status"]');
    if (!status || !dialog.querySelector('[role="listbox"]')) return;
    attached.add(input);
    const help = document.createElement('nav');
    help.setAttribute('aria-label', 'Search suggestions');
    help.style.cssText = 'padding: 0 1rem 1rem; font-size: 0.94rem; line-height: 1.5';
    const addLink = ([path, label]) => {
      const a = document.createElement('a');
      a.href = new URL(path, base).href;
      a.textContent = label;
      a.style.cssText = 'display:block; color:inherit; text-decoration:underline; padding:.45rem 0';
      help.append(a);
    };
    function update() {
      help.remove();
      if (status.textContent.trim() !== 'No results' || !input.value.trim() ||
          dialog.querySelector('[aria-pressed="true"]')) return;
      const pages = suggestedPages(input.value);
      help.textContent = pages.length ? 'Related topics' : 'Try fewer words or browse the guide.';
      pages.forEach(addLink);
      addLink(['start/', 'FAQ by situation']);
      addLink(['glossary/', 'A–Z glossary']);
      status.after(help);
    }
    // A new query can arrive while the old empty state is still visible.
    // Don't flash guesses for each keystroke while the worker catches up.
    let timer;
    function schedule() {
      help.remove();
      clearTimeout(timer);
      timer = setTimeout(update, 150);
    }
    const observer = new MutationObserver(schedule);
    observer.observe(status, {childList: true, characterData: true, subtree: true});
    observer.observe(dialog, {attributes: true, attributeFilter: ['aria-pressed'], subtree: true});
    input.addEventListener('input', schedule);
    update();
  });
}

if (typeof document !== 'undefined' && document.currentScript?.src) {
  installSearchHelp(new URL('../', document.currentScript.src));
} else if (typeof module !== 'undefined') {
  module.exports = {suggestedPages, searchHints};
}
