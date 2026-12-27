// Runs after the build, only for GitHub Pages: the site moved to the address in src/data/live.json, so every page in
// dist/ becomes a small one that sends visitors and search engines to the same page there. GitHub Pages can't send a
// real 301, and search engines treat an instant refresh as a permanent move. api/ and library/ stay as they are,
// because programs and installed desktop apps read them from the old address.
import { readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const SITE = join(dirname(fileURLToPath(import.meta.url)), '..'), DIST = join(SITE, 'dist');
const OLD = '/study-ops/', LIVE = JSON.parse(readFileSync(join(SITE, 'src/data/live.json'), 'utf8')).url;
if (new URL(LIVE).hostname.endsWith('.github.io')) throw new Error('live.json has the old address, so pages would forward to themselves');

const page = (head, url) => `<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>study-ops has moved</title>
    ${head}
  </head>
  <body><p>study-ops has moved to <a href="${url}">${url}</a>.</p></body>
</html>
`;
// The later of two instant refreshes wins, so the script's one, which keeps ?query and #hash, comes after the plain one.
const script = to => `<script>
      var m = document.createElement('meta'); m.httpEquiv = 'refresh';
      m.content = '0; url=' + ${to} + location.search + location.hash; document.head.appendChild(m);
    </script>`;

let count = 0;
for (const file of readdirSync(DIST, { recursive: true }).filter(f => f.endsWith('index.html'))) {
  const url = LIVE + file.split(sep).join('/').slice(0, -'index.html'.length);
  writeFileSync(join(DIST, file), page(`<link rel="canonical" href="${url}" />
    <meta http-equiv="refresh" content="0; url=${url}" />
    ${script(`'${url}'`)}`, url));
  count++;
}
// Any other address: the new site shows its own "not found" page.
writeFileSync(join(DIST, '404.html'), page(script(`'${LIVE}' + location.pathname.replace('${OLD}', '')`), LIVE));
for (const f of ['assets', 'code', 'sitemap.xml']) rmSync(join(DIST, f), { recursive: true, force: true });
if (!count) throw new Error('dist/ has no pages, so run the build first');
console.log(`${count} pages forward to ${LIVE}`);
