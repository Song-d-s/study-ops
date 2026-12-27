// Writes src/data/generated/notes.json: what's new in the releases the Downloads page links to,
// from the same CHANGELOG.md files as the release notes on GitHub.
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { forWebsite } from '../../scripts/release-notes.mjs';

const data = new URL('../src/data/', import.meta.url);
const releases = JSON.parse(readFileSync(new URL('releases.json', data), 'utf8'));
mkdirSync(new URL('generated/', data), { recursive: true });
writeFileSync(new URL('generated/notes.json', data), JSON.stringify({ desktop: forWebsite('desktop', releases.desktop), extension: forWebsite('extension', releases.extension) }));
