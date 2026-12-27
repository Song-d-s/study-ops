import assert from 'node:assert/strict';
import { beforeEach, test } from 'node:test';
import { checkForUpdate, newer, newest, pendingUpdate } from '../src/update.ts';
import { useFakeStorage } from './helpers.ts';

const release = (tag_name: string, over = {}) => ({ tag_name, draft: false, prerelease: false, ...over });
let data: Record<string, any>;
let asked: RequestInit[];
let releases: unknown;
let onDisk: string;
let installType: string;

beforeEach(() => {
  data = useFakeStorage();
  asked = [];
  releases = [release('extension-v0.1.5')];
  onDisk = '0.1.4';
  installType = 'development';
  Object.assign((globalThis as any).chrome, {
    management: { getSelf: async () => ({ installType }) },
    runtime: { getManifest: () => ({ version: '0.1.4' }), getURL: (path: string) => `chrome-extension://id/${path}` },
  });
  globalThis.fetch = (async (input: string, init: RequestInit = {}) => {
    if (input.startsWith('chrome-extension:')) return Response.json({ version: onDisk });
    asked.push(init);
    if (releases === null) throw new TypeError('offline');
    return Response.json(releases);
  }) as typeof fetch;
});

test('versions are compared by number, not as text', () => {
  assert.ok(newer('0.1.10', '0.1.9'));
  assert.ok(newer('1.0', '0.9.9'));
  assert.ok(newer('0.1.4.1', '0.1.4'));
  assert.ok(!newer('0.1.4', '0.1.4'));
  assert.ok(!newer('0.1.4', '0.1.4.1'));
  assert.ok(!newer('0.1.4', '0.2'));
});

test('only finished releases of the extension count', () => {
  assert.equal(newest([
    release('desktop-v9.0.0'), release('extension-v0.1.9'), release('extension-v0.1.10'),
    release('extension-v0.3.0', { draft: true }), release('extension-v0.2.0', { prerelease: true }), release('extension-vnext'),
  ]), '0.1.10');
  assert.equal(newest([release('desktop-v1.0.0')]), null);
});

test('asks once a day, without a sign-in, and finds the newer version', async () => {
  assert.equal(await checkForUpdate(), true);
  await checkForUpdate();
  assert.equal(asked.length, 1);
  assert.equal(asked[0]!.credentials, 'omit');
  assert.equal(new Headers(asked[0]!.headers).get('authorization'), null);
  assert.deepEqual(await pendingUpdate(), { version: '0.1.5', ready: false });
  await checkForUpdate(true);
  assert.equal(asked.length, 2, 'the button always asks');
});

test('a failed check keeps what was known and tries again in an hour', async () => {
  await checkForUpdate();
  releases = null;
  assert.equal(await checkForUpdate(true), false);
  assert.equal(data.update.version, '0.1.5');
  await checkForUpdate();
  assert.equal(asked.length, 2);
  data.update.checked -= 3_600_000;
  releases = [release('extension-v0.1.6')];
  await checkForUpdate();
  assert.deepEqual(await pendingUpdate(), { version: '0.1.6', ready: false });
});

test('files that are already in the folder only need a reload', async () => {
  onDisk = '0.1.5';
  assert.deepEqual(await pendingUpdate(), { version: '0.1.5', ready: true });
});

test('nothing to say when this is the newest version', async () => {
  releases = [release('extension-v0.1.4')];
  await checkForUpdate();
  assert.equal(await pendingUpdate(), null);
});

test('a copy from a store never asks', async () => {
  installType = 'normal';
  await checkForUpdate(true);
  assert.equal(asked.length, 0);
  assert.equal(await pendingUpdate(), null);
});
