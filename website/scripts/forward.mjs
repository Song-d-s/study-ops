// Runs only in the GitHub Pages deploy, on a finished dist/: turns every page into one that forwards to the same path at
// the address in src/data/live.json. GitHub Pages can't send a 301 for single files, and search engines treat an instant
// refresh as one. The JSON in api/ and library/ stays, because the desktop app and API users read it from the old address.
import { readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const SITE = join(dirname(fileURLToPath(import.meta.url)), '..'), DIST = join(SITE, 'dist');
const { url: LIVE } = JSON.parse(readFileSync(join(SITE, 'src/data/live.json'), 'utf8'));
const OLD = '/study-ops/'; // where GitHub Pages serves this repository
if (new URL(LIVE).hostname.endsWith('.github.io')) throw new Error(`${LIVE} would forward to itself`);

// The script goes first, because only it can keep ?queries and #anchors. The refresh covers visitors without scripts.
const script = `<script>location.replace(${JSON.stringify(LIVE)} + location.pathname.replace(${JSON.stringify(OLD)}, '').replace(/^\\/+/, '') + location.search + location.hash)</script>`;
const forward = (url, head) => `<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>study-ops has moved</title>
    ${head}
    ${script}
  </head>
  <body><p>study-ops has moved to <a href="${url}">${url}</a>.</p></body>
</html>
`;

const files = readdirSync(DIST, { recursive: true }).filter(f => f.endsWith('.html'));
for (const f of files) {
  const url = LIVE + f.split(sep).join('/').replace(/index\.html$/, '');
  // GitHub Pages shows 404.html for any address without a file. The new site answers those itself.
  writeFileSync(join(DIST, f), f === '404.html'
    ? forward(LIVE, '<meta name="robots" content="noindex" />')
    : forward(url, `<link rel="canonical" href="${url}" />\n    <meta http-equiv="refresh" content="0; url=${url}" />`));
}
rmSync(join(DIST, 'sitemap.xml')); // the new site has its own
console.log(`${files.length} pages forward to ${LIVE}`);
