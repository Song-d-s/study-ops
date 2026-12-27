// Writes the newest published release of each app to website/src/data/releases.json, which the Downloads page links to.
// Reads GitHub's list of releases from standard input: gh api "repos/<repo>/releases?per_page=100" | node scripts/releases.mjs
import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const APPS = { desktop: 'desktop-v', extension: 'extension-v' };
const parts = tag => tag.split('-v')[1].split('.').map(Number);
const newer = (a, b) => parts(b).map((n, i) => n - parts(a)[i]).find(Boolean) ?? 0;

/** The highest version of each app, or null for one that has none. */
export function newest(releases) {
  const tags = releases.filter(r => !r.draft && !r.prerelease).map(r => r.tag_name);
  return Object.fromEntries(Object.entries(APPS).map(([app, prefix]) =>
    [app, tags.filter(t => t.startsWith(prefix) && /-v\d+\.\d+\.\d+$/.test(t)).sort(newer)[0] ?? null]));
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const file = new URL('../website/src/data/releases.json', import.meta.url);
  const text = JSON.stringify(newest(JSON.parse(readFileSync(0, 'utf8'))), null, 2) + '\n';
  writeFileSync(file, text);
  process.stdout.write(text);
}
