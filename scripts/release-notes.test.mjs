import assert from 'node:assert/strict';
import { existsSync } from 'node:fs';
import { test } from 'node:test';
import { HEADINGS, changes, notes } from './release-notes.mjs';

test('takes one version, and nothing from the others', () => {
  const log = '# Changelog\n\nIntro.\n\n## 0.1.10\n\nTen.\n\n- a\n\n## 0.1.1\n\nOne.\n';
  assert.equal(changes(log, '0.1.10'), 'Ten.\n\n- a');
  assert.equal(changes(log, '0.1.1'), 'One.');
  assert.equal(changes(log, '0.1'), undefined);
});

for (const app of ['desktop', 'extension']) {
  test(`${app}: the next release has notes in the shared format`, { skip: !existsSync(new URL(`../${app}/CHANGELOG.md`, import.meta.url)) }, () => {
    const headings = [...notes(app).matchAll(/^## (.+)$/gm)].map(m => m[1]);
    assert.deepEqual(headings, ["What's new", ...HEADINGS]);
    assert.throws(() => notes(app, `${app}-v999.0.0`), /The tag is/);
  });
}
