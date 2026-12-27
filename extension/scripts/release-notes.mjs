// Prints the notes for a GitHub release: this version's part of CHANGELOG.md, then how to install it.
// Pass the tag to check that it matches the version.
import { readFileSync } from 'node:fs';

const read = name => readFileSync(new URL(`../${name}`, import.meta.url), 'utf8');
const { version } = JSON.parse(read('package.json'));
const tag = process.argv[2];
if (tag && tag !== `extension-v${version}`) throw new Error(`The tag is ${tag}, but extension/package.json has version ${version}.`);

const part = read('CHANGELOG.md').split(/^## /m).find(p => p.split('\n', 1)[0].trim() === version);
if (!part) throw new Error(`Add a section for ${version} to extension/CHANGELOG.md.`);
console.log(`## What's new\n${part.slice(part.indexOf('\n')).trimEnd()}\n\n${read('INSTALL.md').trim()}`);
