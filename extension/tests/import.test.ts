import assert from 'node:assert/strict';
import { test } from 'node:test';
import { commitMany } from '../src/github/api.ts';
import { chefRows, IMPORTERS } from '../src/import/sites.ts';
import type { Site } from '../src/import/tab.ts';
import { codechef } from '../src/platforms/codechef.ts';
import { timeLeft } from '../src/pages/past.ts';
import { waiting, type Solved } from '../src/storage.ts';
import { addPast, retry, sync } from '../src/sync.ts';
import { FakeGitHub } from './fake-github.ts';
import { submission, useFakeGitHub, useFakeStorage } from './helpers.ts';

(globalThis as any).GITHUB_CLIENT_ID = 'client';
(globalThis as any).CONSENT = [];
const DAY = 86_400_000;

/** A site that answers from a list of address endings, and with null for anything else. */
const site = (replies: Record<string, unknown>): Site => ({
  json: async (url: string) => (Object.entries(replies).find(([end]) => url.endsWith(end))?.[1] ?? null) as any,
});

test('LeetCode: lists every page of solved problems, and leaves out one from the last two hours', async () => {
  const slugs = Array.from({ length: 70 }, (_, i) => `p-${i}`);
  let timestamp = String((Date.now() - DAY) / 1000);
  const leetcode: Site = { json: async (_, body: any) => {
    const v = body.variables;
    if (v.filters) return { data: { userProgressQuestionList: { totalNum: 70, questions: slugs.slice(v.filters.skip, v.filters.skip + 50).map(titleSlug => ({ titleSlug })) } } } as any;
    if (v.slug) return { data: { questionSubmissionList: { submissions: [{ id: '9', timestamp }] } } };
    return { data: { submissionDetails: { code: 'x', statusCode: 10, lang: { name: 'python3' }, question: { questionFrontendId: '1', title: 'P', titleSlug: 'p-1', difficulty: 'Easy', topicTags: [] } } } };
  } };
  assert.equal((await IMPORTERS.leetcode!.list(leetcode)).length, 70);
  assert.equal((await IMPORTERS.leetcode!.read(leetcode, { problem: 'p-1' }))!.submission.id, '9');
  timestamp = String(Date.now() / 1000);
  assert.equal(await IMPORTERS.leetcode!.read(leetcode, { problem: 'p-1' }), null);
  await assert.rejects(IMPORTERS.leetcode!.list({ json: async () => ({ data: { userProgressQuestionList: null } }) as any }), /Sign in to LeetCode/);
});

test('HackerRank: keeps the newest accepted submission of each problem', async () => {
  const row = (id: number, slug: string, status: string) => ({ id, status, challenge: { slug } });
  const rank = site({
    'offset=0&limit=100': { total: 4, models: [row(4, 'a', 'Wrong Answer'), row(3, 'b', 'Accepted')] },
    'offset=2&limit=100': { total: 4, models: [row(2, 'a', 'Accepted'), row(1, 'a', 'Accepted')] },
    '/a/submissions/2': { model: { status: 'Accepted', testcase_status: [1], code: 'x', language: 'python3', created_at: 5 } },
    '/challenges/a': { model: { slug: 'a', name: 'A', track: { name: 'Warmup', track_name: 'Algorithms' } } },
  });
  assert.deepEqual(await IMPORTERS.hackerrank!.list(rank), [{ problem: 'b', id: '3' }, { problem: 'a', id: '2' }]);
  assert.equal((await IMPORTERS.hackerrank!.read(rank, { problem: 'a', id: '2' }))!.at, 5000);
  await assert.rejects(IMPORTERS.hackerrank!.list(site({ 'limit=100': { total: 0, models: [] } })), /sign in there/);
});

test('GeeksforGeeks: only solved problems count, and ones missing from the list are looked up', async () => {
  const gfg = site({
    'status=solved&page=1': { is_logged_in: true, next: 2, results: [{ id: 1, slug: 'one', solved_status: 1 }, { id: 2, slug: 'two', solved_status: 0 }] },
    'status=solved&page=2': { is_logged_in: true, next: null, results: [{ id: 3, slug: 'three', solved_status: 1 }] },
    'user/solved/?pageMode=explore': { solved_problem_ids: [1, 3, '4'] },
    '/problems/4/': { results: { slug: 'four' } },
    'one/submissions/user/': { results: { submissions: [{ submission_id: 'w', exec_status: 0 }, { submission_id: 'ok', exec_status: 1, lang: 'cpp' }] } },
    'submissions/ok/': { user_code: 'x', language: 'cpp' },
    '/problems/one/': { results: { slug: 'one', problem_name: 'One' } },
  });
  assert.deepEqual((await IMPORTERS.gfg!.list(gfg)).map(p => p.problem), ['one', 'three', 'four']);
  assert.equal((await IMPORTERS.gfg!.read(gfg, { problem: 'one' }))!.submission.id, 'ok');
  await assert.rejects(IMPORTERS.gfg!.list(site({ 'page=1': { is_logged_in: false, next: 2, results: [] } })), /Sign in/);
});

const chefRow = (code: string, title: string, id?: string) => `<tr ><td  title='${code}'><a href='/problems/${code}' title=''>${code}</a></td><td  title='(100)'><span title='${title}'style='x'></span></td><td>${id ? `<a href='/viewsolution/${id}'>View</a>` : "<a class='disabled'>View</a>"}</td></tr>`;

test('CodeChef: reads the activity table, and leaves out answers to recent contests', async () => {
  assert.deepEqual(chefRows(`<table><tr><th>Time</th></tr>${chefRow('A1', 'accepted', '7')}${chefRow('B', 'accepted')}`), [
    { problem: 'A1', id: '7', accepted: true }, { problem: 'B', id: undefined, accepted: true }]);
  const details = (id: string, practice: number, age: number) => ({ [`submission-details/${id}`]: { data: {
    submitResult: { result_code: 'accepted' }, other_details: { problemCode: 'A1', contestCode: 'START1', isPracticeContest: practice, submissionDate: Date.now() - age } } } });
  const chef = site({
    'contests/PRACTICE/problems/TEST': { user: { username: 'octo' } },
    'page=0&user_handle=octo': { max_page: 2, content: chefRow('A1', 'accepted', '7') + chefRow('C', 'wrong', '6') },
    'page=1&user_handle=octo': { max_page: 2, content: chefRow('A1', 'accepted', '5') + chefRow('D', 'accepted', '4') },
    ...details('7', 1, 0), ...details('8', 0, DAY), ...details('9', 0, 30 * DAY),
    'submission-code/7': { data: { code: 'x', language: { id: 1 } } }, 'submission-code/9': { data: { code: 'x', language: { id: 1 } } },
    'contests/START1/problems/A1': { problem_code: 'A1', problem_name: 'A One' }, // Only listed under its contest.
    'languages/A1': { languages: [{ id: '1', extension: 'py' }] },
  });
  assert.deepEqual(await IMPORTERS.codechef!.list(chef), [{ problem: 'A1', id: '7' }, { problem: 'D', id: '4' }]);
  const { submission: found } = (await IMPORTERS.codechef!.read(chef, { problem: 'A1', id: '7' }))!;
  assert.equal(IMPORTERS.codechef!.problem(found), 'A1');
  assert.equal(await IMPORTERS.codechef!.read(chef, { problem: 'A1', id: '8' }), null);
  assert.ok(await IMPORTERS.codechef!.read(chef, { problem: 'A1', id: '9' }));
});

test('CodeChef: a verdict code it does not know means keep waiting, as on its own page', async () => {
  const codes = ['wait', 'running', 'accepted'];
  globalThis.fetch = (async (url: string) => Response.json(
    url.includes('submission-details') ? { data: { submitResult: { result_code: codes.shift() }, other_details: { problemCode: 'A1' } } }
      : url.includes('submission-code') ? { data: { code: 'x', language: { id: 1 } } }
        : url.includes('languages') ? { languages: [{ id: 1, extension: 'py' }] } : { problem_code: 'A1', problem_name: 'A One' })) as typeof fetch;
  const found = await codechef(1).resolve('7', new URL('https://www.codechef.com/api/ide/submit?solution_id=7'));
  assert.ok(found && typeof found === 'object');
  assert.equal(found.slug, 'A1-a-one');
});

const many = [1, 2, 3].map(n => submission({ id: String(n), number: n, slug: `p-${n}`, title: `P ${n}`, code: `code ${n}` }));

test('many past solutions become one commit, and a bad one does not stop the rest', async () => {
  const hub = new FakeGitHub({ 'README.md': 'mine', 'Solutions/0002-p-2/0002-p-2_1.py': 'code 2', 'Solutions/0002-p-2/README.md': 'notes' });
  useFakeGitHub(hub);
  hub.beforeUpdate = () => hub.push({ 'theirs.md': 'x' }, 'Their commit');
  const results = await commitMany(hub.token, hub.repo, [...many, submission({ number: null }), submission({ id: '5', number: 1, slug: 'p-1', code: 'other' })]);
  assert.deepEqual(results.map(r => r instanceof Error ? 'error' : r.status), ['synced', 'duplicate', 'synced', 'error', 'synced']);
  assert.deepEqual(hub.log.map(c => c.message), ['Add 3 past solutions', 'Their commit', 'Initial commit']);
  assert.equal(hub.files['Solutions/0001-p-1/0001-p-1_2.py'], 'other');
  assert.equal(hub.files['Solutions/0002-p-2/README.md'], 'notes');
  assert.equal(hub.files['theirs.md'], 'x');
});

test('GeeksforGeeks problems that share a name stay apart inside one commit', async () => {
  const hub = new FakeGitHub({ 'README.md': 'mine' });
  useFakeGitHub(hub);
  const gfg = (slug: string) => submission({ platform: 'gfg', id: slug, number: null, slug, topics: ['Arrays'], url: `https://www.geeksforgeeks.org/problems/${slug}/1` });
  const results = await commitMany(hub.token, hub.repo, [gfg('pair-sum1111'), gfg('pair-sum2222')]);
  assert.deepEqual(results.map(r => 'path' in r && r.path), ['GeeksforGeeks/Arrays/pair-sum/pair-sum_1.py', 'GeeksforGeeks/Arrays/pair-sum2222/pair-sum2222_1.py']);
});

test('a new solution goes to GitHub first, ahead of past ones that are waiting', async () => {
  const hub = new FakeGitHub({ 'README.md': 'mine' });
  useFakeGitHub(hub);
  const data = useFakeStorage({ auth: { kind: 'token', login: 'octo', token: hub.token }, repos: { leetcode: hub.repo } }) as { solved?: Solved[] };
  await addPast(many.map(submission => ({ submission, at: 1 })));
  await addPast([{ submission: { ...many[0]!, id: '99' }, at: 1 }]);
  assert.equal(data.solved!.length, 3);
  assert.equal((await sync(submission({ title: 'New' }))).status, 'synced');
  await retry();
  assert.equal((await waiting()).length, 0);
  assert.deepEqual(hub.log.map(c => c.message), ['Add 3 past solutions', 'Add accepted solution for New', 'Initial commit']);
});

test('the time left follows the pace so far', () => {
  const at = (have: number, minutes: number) => timeLeft({ state: 'running', total: 1026, have, from: { at: 0, have: 26 } }, minutes * 60_000);
  assert.equal(at(28, 1), ''); // Too early to say.
  assert.equal(at(526, 20), 'About 20 min left.');
  assert.equal(at(126, 20), 'About 3 hours left.');
  assert.equal(at(1020, 30), 'Less than a minute left.');
});
