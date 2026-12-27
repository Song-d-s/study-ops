import { PLATFORMS } from '../platforms/index.ts';
import { load, save, type Import } from '../storage.ts';
import { addPast, retry } from '../sync.ts';
import type { PlatformId } from '../types.ts';
import { IMPORTERS, type Found, type Past } from './sites.ts';
import { Halt, withSite } from './tab.ts';

declare const IMPORT_PAUSE: number;

const BATCH = 10;
const running = new Set<PlatformId>();
let stopping = false;

// One copy in memory, because the sites run side by side.
let imports: Partial<Record<PlatformId, Import>> = {};
async function update(id: PlatformId, change: Partial<Import>) {
  imports = { ...imports, [id]: { state: 'running', have: 0, ...imports[id], ...change } };
  await save('imports', imports);
}

/** Brings in every site's past solutions that aren't saved yet. Safe to repeat: what is already here is not read again. */
export async function importPast(only?: PlatformId[]) {
  if (!running.size) imports = await load('imports');
  stopping = false;
  await Promise.all(PLATFORMS.filter(p => IMPORTERS[p.id] && !running.has(p.id) && (!only || only.includes(p.id))).map(p => run(p.id, p.origin)));
}

export async function stopImport() {
  stopping = true;
}

/** Carries on after the browser closed or stopped the background partway. */
export async function resumeImport() {
  const left = Object.entries(await load('imports')).filter(([, i]) => i.state === 'running').map(([id]) => id as PlatformId);
  if (left.length) await importPast(left);
}

async function run(id: PlatformId, origin: string) {
  running.add(id);
  try {
    await update(id, { state: 'running', total: undefined, have: 0, from: undefined, note: undefined });
    if (!(await chrome.permissions.contains({ origins: [origin] }))) throw new Halt('The browser is blocking this site. Allow access in Settings.');
    await withSite(id, IMPORT_PAUSE, () => stopping, async site => {
      const { list, read, problem } = IMPORTERS[id]!;
      const all = await list(site);
      const mine = (await load('solved')).filter(s => s.submission.platform === id).map(s => s.submission);
      const problems = new Set(mine.map(problem));
      const ids = new Set(mine.map(s => s.id));
      const left = all.filter((p: Past) => !problems.has(p.problem) || (p.id !== undefined && !ids.has(p.id)));
      let have = all.length - left.length;
      await update(id, { total: all.length, have, from: { at: Date.now(), have } });

      let skipped = 0;
      let reason = '';
      let batch: Found[] = [];
      const flush = async () => {
        const done = batch;
        batch = [];
        await addPast(done);
        if (done.length) void retry();
      };
      try {
        for (const past of left) {
          try {
            const found = await read(site, past);
            if (found) {
              batch.push(found);
              await update(id, { have: ++have });
            } else {
              skipped++;
              reason ||= 'It may be from a contest that is still running. Refresh later to add it.';
            }
          } catch (error) {
            if (error instanceof Halt) throw error;
            skipped++;
            reason = `${past.problem}: ${error instanceof Error ? error.message : String(error)}`;
          }
          if (batch.length >= BATCH) await flush();
        }
      } finally {
        await flush();
      }
      await update(id, { state: 'done', note: skipped ? `${skipped} left out. ${reason}` : undefined });
    });
  } catch (error) {
    await update(id, stopping ? { state: 'stopped', note: undefined } : { state: 'failed', note: error instanceof Error ? error.message : String(error) });
  } finally {
    running.delete(id);
  }
}
