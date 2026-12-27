import { codechef } from './platforms/codechef.ts';
import { gfg } from './platforms/gfg.ts';
import { hackerrank } from './platforms/hackerrank.ts';
import { leetcode } from './platforms/leetcode.ts';
import { toast } from './toast.ts';
import type { Detector, Message, PageReply, PageRequest, SyncResult } from './types.ts';

// The page's own requests show up here as they finish, so nothing on the page is changed or intercepted.
function watch(detector: Detector) {
  const seen = new Set<string>();
  new PerformanceObserver((list, observer) => {
    // The extension was updated or removed. After an update, a new copy of this script takes over.
    if (!chrome.runtime?.id) return observer.disconnect();
    for (const entry of list.getEntries()) {
      const request = new URL(entry.name, location.href);
      const id = detector.match(request, new URL(location.href));
      if (!id || seen.has(id)) continue;
      seen.add(id);
      void sync(detector, id, request);
    }
  }).observe({ type: 'resource', buffered: true });
}

async function sync(detector: Detector, id: string, request: URL) {
  const note = (text: string) => {
    const message: Message = { type: 'noticed', platform: detector.id, note: text };
    if (chrome.runtime?.id) void chrome.runtime.sendMessage(message).catch(() => {});
  };
  try {
    note('Waiting for the verdict.');
    const submission = await detector.resolve(id, request);
    if (!submission || typeof submission === 'string') return note(submission || 'Not accepted, so not saved.');
    // GitHub can take a few seconds, so say right away that it was noticed.
    toast('Accepted. Saving…', 'ok');
    const message: Message = { type: 'sync', submission };
    const result = (await chrome.runtime.sendMessage(message)) as SyncResult;
    note('message' in result ? result.message : `${result.status === 'synced' ? 'Synced to' : 'Already in'} ${result.repo}`);
    if (result.status === 'synced') toast(`Synced to ${result.repo}`, 'ok', result.url);
    else if (result.status === 'duplicate') toast(`Already in ${result.repo}`, 'ok', result.url);
    else toast(result.message, result.status === 'saved' ? 'ok' : 'warn');
  } catch (error) {
    note(`Not saved: ${error instanceof Error ? error.message : String(error)}`);
    // The extension was updated or reloaded while this tab stayed open.
    if (!chrome.runtime?.id) toast('study-ops was updated. Reload this page, then submit again to save it.', 'warn');
    else toast(`Not saved: ${error instanceof Error ? error.message : String(error)}`, 'warn');
  }
}

/** Makes requests to this site for the background, which has no sign-in here of its own. */
async function answer(request: PageRequest): Promise<PageReply> {
  if (request.type === 'ping') return { status: 200, text: '' };
  const { origin } = new URL(request.url);
  if (origin !== location.origin && origin !== 'https://practiceapi.geeksforgeeks.org') throw new Error(`Unexpected address: ${origin}`);
  const csrf = /(?:^|;\s*)csrftoken=([^;]+)/.exec(document.cookie)?.[1] ?? '';
  const response = await fetch(request.url, {
    credentials: 'include',
    cache: 'no-store',
    headers: { accept: 'application/json', ...(request.body && { 'content-type': 'application/json', 'x-csrftoken': csrf }) },
    ...(request.body && { method: 'POST', body: request.body }),
  });
  return { status: response.status, text: await response.text() };
}

function start() {
  chrome.runtime.onMessage.addListener((request: PageRequest, sender, reply) => {
    if (sender.id !== chrome.runtime.id) return;
    // Status 0 stands for a request that never got an answer.
    answer(request).then(reply, () => reply({ status: 0, text: '' }));
    return true;
  });
  switch (location.hostname) {
    case 'leetcode.com': watch(leetcode); break;
    case 'www.hackerrank.com': watch(hackerrank()); break;
    case 'www.codechef.com': watch(codechef()); break;
    case 'www.geeksforgeeks.org': watch(gfg()); break;
  }
}

// The background also puts this script into tabs that were already open. A copy left by an older version has no ID any more.
const page = globalThis as { studyOps?: { id?: string } };
if (!page.studyOps?.id) {
  page.studyOps = chrome.runtime;
  start();
}
