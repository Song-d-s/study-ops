import type { Detector, Submission } from '../types.ts';

const API = 'https://practiceapi.geeksforgeeks.org';
// The page reads from the first address and submits to the second. Both have been used for submitting.
const PAGE_APIS = [API, 'https://practiceapiorigin.geeksforgeeks.org'];

const EXTENSIONS: Record<string, string> = {
  c: 'c', cpp: 'cpp', csharp: 'cs', go: 'go', java: 'java', javascript: 'js', kotlin: 'kt', php: 'php', python: 'py',
  python3: 'py', ruby: 'rb',
};

export interface Listed { submission_id: string; exec_status?: string | number; exec_status_text?: string; subtime?: string; lang?: string }
export interface Detail { user_code?: string; language?: string }
export interface Problem { slug: string; problem_name: string; difficulty?: string; tags?: { topic_tags?: string[] | null } | null }

const sleep = (ms: number) => new Promise(resolve => setTimeout(resolve, ms));

/** `pollMs` is only changed by tests. */
export function gfg(pollMs = 4000): Detector {
  // GeeksforGeeks never puts a submission's ID in an address. So note which submissions exist when a problem opens,
  // and after a submit look for one that is new.
  const known = new Map<string, Promise<Set<string> | null>>();
  let submits = 0;

  /** The new accepted submission, or its verdict in words. */
  async function newlyAccepted(slug: string): Promise<Listed | string> {
    const before = await known.get(slug);
    const from = Date.now() - 2 * 60_000;
    // Without an earlier list to compare with, go by the time.
    const isNew = (s: Listed) => before ? !before.has(s.submission_id) : submittedAt(s) > from;
    let judged = 0;
    let verdict = '';
    // A rejected submission may look the same as one still being judged, so give it a few more looks.
    for (let attempt = 0; attempt < 20 && judged < 6; attempt++) {
      await sleep(pollMs);
      const fresh = (await submissions(slug)).filter(isNew);
      const accepted = fresh.find(isAccepted);
      if (accepted) {
        before?.add(accepted.submission_id);
        return accepted;
      }
      if (fresh.length) judged++;
      if (fresh[0]) verdict = `GeeksforGeeks says "${fresh[0].exec_status_text || `status ${fresh[0].exec_status}`}", so it was not saved.`;
    }
    if (!verdict) throw new Error('GeeksforGeeks has not listed this submission. If it was accepted, open study-ops and choose Refresh.');
    return verdict;
  }

  return {
    id: 'gfg',

    match(request, page) {
      if (!PAGE_APIS.includes(request.origin)) return null;
      const [, slug, action] = /^\/api\/latest\/problems\/([^/]+)\/(metainfo|submit\/compile)\/$/.exec(request.pathname) ?? [];
      if (!slug) return null;
      if (action === 'metainfo') {
        if (!known.has(slug)) known.set(slug, submissions(slug).then(list => new Set(list.map(s => s.submission_id)), () => null));
        return null;
      }
      // Contest answers must not reach a public repository while the contest is running.
      return page.pathname.startsWith('/contest/') ? null : `${slug}#${++submits}`;
    },

    async resolve(_, request) {
      const slug = request.pathname.split('/')[4]!;
      const found = await newlyAccepted(slug);
      if (typeof found === 'string') return found;
      const [detail, problem] = await Promise.all([
        get<Detail & { results?: Detail }>(`problems/submissions/${encodeURIComponent(found.submission_id)}/`),
        get<{ results: Problem }>(`problems/${slug}/`),
      ]);
      return toSubmission(found, detail.results ?? detail, problem.results);
    },
  };
}

/** GeeksforGeeks gives times in India's time zone, without saying so. */
const submittedAt = ({ subtime }: Listed) => Date.parse(`${subtime?.replace(' ', 'T')}+05:30`) || 0;

export const isAccepted = ({ exec_status, exec_status_text }: Listed) =>
  String(exec_status) === '1' || /^(correct|accepted|problem solved)/i.test(exec_status_text ?? '');

const submissions = async (slug: string) =>
  (await get<{ results?: { submissions?: Listed[] } }>(`problems/${slug}/submissions/user/`)).results?.submissions ?? [];

async function get<T>(path: string): Promise<T> {
  for (let attempt = 0; attempt < 5; attempt++) {
    if (attempt) await sleep(2000);
    const response = await fetch(`${API}/api/latest/${path}`, { credentials: 'include', cache: 'no-store' });
    if (response.status === 429 || response.status >= 500) continue;
    if (!response.ok) throw new Error(`GeeksforGeeks returned ${response.status}`);
    return (await response.json()) as T;
  }
  throw new Error('GeeksforGeeks is not answering');
}

export function toSubmission({ submission_id, lang }: Listed, { user_code, language }: Detail, problem: Problem): Submission {
  // Either a code such as "python3" or a label such as "C++ (17)".
  const name = (language ?? lang ?? '').toLowerCase().replace(/\s*\(.*\)$/, '').replace('++', 'pp').replace('#', 'sharp');
  const extension = EXTENSIONS[name];
  if (!extension) throw new Error(`Unknown GeeksforGeeks language: ${language ?? lang}`);
  if (!user_code) throw new Error('GeeksforGeeks did not return the accepted code');
  return {
    platform: 'gfg',
    id: submission_id,
    number: null,
    slug: problem.slug,
    title: problem.problem_name,
    url: `https://www.geeksforgeeks.org/problems/${problem.slug}/1`,
    difficulty: problem.difficulty ?? '',
    topics: problem.tags?.topic_tags ?? [],
    extension,
    code: user_code,
  };
}
