import { importPast, resumeImport, stopImport } from './import/index.ts';
import { inject } from './import/tab.ts';
import { PLATFORMS } from './platforms/index.ts';
import { load, save } from './storage.ts';
import { migrate, retry, sync } from './sync.ts';
import type { Message } from './types.ts';

void migrate();

chrome.runtime.onMessage.addListener((message: Message, sender, reply) => {
  if (sender.id !== chrome.runtime.id) return;
  // These take a while, and the pages follow along in storage.
  if (message.type === 'import') return void importPast(message.platform && [message.platform]);
  if (message.type === 'noticed') return void save('noticed', { platform: message.platform, note: message.note, at: Date.now() });
  if (message.type === 'stop') return void stopImport(message.platform && [message.platform]);
  const work = message.type === 'sync' ? sync(message.submission) : retry();
  work.then(reply, error => reply({ status: 'failed', message: `Not saved: ${error instanceof Error ? error.message : String(error)}` }));
  return true; // Keeps the channel open for the reply.
});

// Chrome lets content scripts read local storage unless told otherwise. Firefox has no such setting.
void chrome.storage.local.setAccessLevel?.({ accessLevel: 'TRUSTED_CONTEXTS' });

chrome.runtime.onInstalled.addListener(({ reason }) => {
  if (reason === 'install') void chrome.runtime.openOptionsPage();
  // Browsers only add the content script to pages opened from now on. Without this, a problem that was already open is never saved.
  void chrome.tabs.query({ url: PLATFORMS.flatMap(p => p.pages), discarded: false })
    .then(tabs => Promise.all(tabs.map(tab => inject(tab.id!))));
});

// Settings reloads the extension when Chrome is still using an older version's permissions, which closes the page.
void load('reopen').then(async reopen => {
  if (!reopen) return;
  await save('reopen', false);
  await chrome.runtime.openOptionsPage();
});

void resumeImport();

chrome.runtime.onStartup.addListener(() => { void retry(); });
