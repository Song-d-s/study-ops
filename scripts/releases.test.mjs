import assert from 'node:assert/strict';
import { test } from 'node:test';
import { newest } from './releases.mjs';

test('takes the highest published version of each app', () => {
  const release = (tag_name, more) => ({ tag_name, draft: false, prerelease: false, ...more });
  assert.deepEqual(newest([]), { desktop: null, extension: null });
  assert.deepEqual(newest([
    release('extension-v0.1.9'), release('extension-v0.1.10'), release('extension-v0.2.0', { draft: true }),
    release('desktop-v0.1.0'), release('desktop-v1.0.0', { prerelease: true }), release('v9.0.0'), release('desktop-vnext'),
  ]), { desktop: 'desktop-v0.1.0', extension: 'extension-v0.1.10' });
});
