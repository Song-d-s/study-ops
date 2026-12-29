import { isValidElement, useMemo, useState, type ReactNode } from 'react';
import { DOCS, GROUPS, docPath, type Doc } from '../data/docs';
import { REPO } from '../data/site';
import { slug, to } from '../lib/url';

const textOf = (node: ReactNode): string =>
  Array.isArray(node) ? node.map(textOf).join(' ') : isValidElement<{ children?: ReactNode }>(node) ? textOf(node.props.children) : typeof node === 'string' || typeof node === 'number' ? String(node) : '';

/** Sections that contain every word typed. A match in a title or heading comes first. */
function find(q: string) {
  const words = q.toLowerCase().split(/\s+/).filter(Boolean);
  return DOCS.flatMap(d => d.sections.map(([heading, body]) => {
    const top = `${d.title} ${heading}`.toLowerCase(), all = `${top} ${d.about} ${textOf(body)}`.toLowerCase();
    return { d, heading, score: words.every(w => all.includes(w)) ? 1 + words.filter(w => top.includes(w)).length : 0 };
  })).filter(r => r.score).sort((a, b) => b.score - a.score).slice(0, 8);
}

function Side({ doc }: { doc: Doc }) {
  const [q, setQ] = useState('');
  const results = useMemo(() => (q.trim() ? find(q) : null), [q]);
  return (
    <>
      <input type="search" className="doc-search" placeholder="Search the docs" aria-label="Search the documentation" value={q} onChange={e => setQ(e.target.value)} />
      <p className="sr" role="status">{results && `${results.length} ${results.length === 1 ? 'result' : 'results'}`}</p>
      {results
        ? <ul className="doc-results">
          {results.map(r => <li key={r.d.slug + r.heading}><a href={to(`${docPath(r.d.slug)}#${slug(r.heading)}`)} onClick={() => setQ('')}><b>{r.heading}</b><small>{r.d.title}</small></a></li>)}
          {!results.length && <li className="muted">Nothing found. Try another word, or <a href={to('contact/')}>ask us</a>.</li>}
        </ul>
        : <nav aria-label="Documentation">{GROUPS.map(g => (
          <div key={g}><h2>{g}</h2><ul>{DOCS.filter(d => d.group === g).map(d => (
            <li key={d.slug}><a href={to(docPath(d.slug))} aria-current={d === doc ? 'page' : undefined}>{d.title}</a></li>
          ))}</ul></div>
        ))}</nav>}
    </>
  );
}

export default function Docs({ doc }: { doc: Doc }) {
  const i = DOCS.indexOf(doc), prev = DOCS[i - 1], next = DOCS[i + 1];
  return (
    <main className="docs band"><div className="wrap doc-grid">
      <aside className="doc-side"><Side key={doc.slug} doc={doc} /></aside>
      {/* On a phone the menu folds away. The key closes it again on the next page. */}
      <details className="doc-menu" key={doc.slug}><summary>Documentation menu</summary><Side doc={doc} /></details>
      <article className="doc">
        <p className="doc-group">{doc.group}</p>
        <h1>{doc.title}</h1>
        <p className="lead">{doc.about}</p>
        {doc.sections.map(([heading, body]) => <section key={heading} id={slug(heading)}><h2><a href={`#${slug(heading)}`}>{heading}</a></h2>{body}</section>)}
        <p className="doc-foot">
          <a href={`${REPO}/edit/main/website/src/data/docs.tsx`}><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2.5 13.5 3.3 10l7.4-7.5 2.8 2.8-7.5 7.4-3.5.8ZM9.2 4l2.8 2.8" /></svg>Edit on GitHub</a>
          <span>Last updated <time dateTime={doc.updated}>{new Date(doc.updated).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' })}</time></span>
        </p>
        <nav className="doc-next" aria-label="More pages">
          {prev && <a href={to(docPath(prev.slug))}><small><i aria-hidden="true">← </i>Previous</small>{prev.title}</a>}
          {next && <a className="on" href={to(docPath(next.slug))}><small>Next<i aria-hidden="true"> →</i></small>{next.title}</a>}
        </nav>
      </article>
      <nav className="doc-toc" aria-label="On this page"><h2>On this page</h2><ul>{doc.sections.map(([h]) => <li key={h}><a href={`#${slug(h)}`}>{h}</a></li>)}</ul></nav>
    </div></main>
  );
}
