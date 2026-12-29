// One format for every release's notes: what's new in this version, then how to install, open and update the app.
// Each app has a CHANGELOG.md with a "## 1.2.3" section per version, and an INSTALL.md with the headings below.
//   node scripts/release-notes.mjs extension extension-v0.1.4 > NOTES.md     (the tag is optional, and is checked)
// The website shows the same changes: see website/scripts/build-data.mjs.
import { existsSync, readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

export const HEADINGS = ['Install it', 'The first time you open it', 'Update it'];
const read = (app, name) => readFileSync(new URL(`../${app}/${name}`, import.meta.url), 'utf8');

/** One version's part of a changelog: an opening sentence, then a list. */
export function changes(changelog, version) {
  const part = changelog.split(/^## /m).slice(1).find(p => p.split('\n', 1)[0].trim() === version);
  return part?.slice(part.indexOf('\n')).trim();
}

/** The same for the website, as { version, intro, items }. Bold text keeps its asterisks. */
export function forWebsite(app, tag) {
  if (!tag) return null;
  const version = tag.split('-v')[1];
  const text = existsSync(new URL(`../${app}/CHANGELOG.md`, import.meta.url)) && changes(read(app, 'CHANGELOG.md'), version);
  if (!text) return null;
  const lines = text.split('\n').filter(Boolean);
  return { version, intro: lines.filter(l => !l.startsWith('- ')).join(' '), items: lines.filter(l => l.startsWith('- ')).map(l => l.slice(2)) };
}

export function notes(app, tag) {
  const { version } = JSON.parse(read(app, 'package.json'));
  if (tag && tag !== `${app}-v${version}`) throw new Error(`The tag is ${tag}, but ${app}/package.json has version ${version}.`);
  const text = changes(read(app, 'CHANGELOG.md'), version);
  if (!text) throw new Error(`Add a section for ${version} to ${app}/CHANGELOG.md.`);
  const install = read(app, 'INSTALL.md').trim();
  const found = [...install.matchAll(/^## (.+)$/gm)].map(m => m[1]);
  if (found.join() !== HEADINGS.join()) throw new Error(`${app}/INSTALL.md needs these headings, in this order: ${HEADINGS.join(', ')}.`);
  return `## What's new\n\n${text}\n\n${install}\n`;
}

if (process.argv[1] === fileURLToPath(import.meta.url)) process.stdout.write(notes(process.argv[2], process.argv[3]));
