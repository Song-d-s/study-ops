import { load, save } from './storage.ts';

const RELEASES = 'https://api.github.com/repos/ops-universe-hq/study-ops/releases?per_page=30';
/** Has the ZIP files, the steps to update and what's new. */
export const DOWNLOADS = 'https://study-ops.ankit-parekh.dev/downloads/';

const HOUR = 3_600_000;
const DAY = 24 * HOUR;

const parts = (version: string) => version.split('.').map(Number);

/** True if version `a` came after version `b`. */
export function newer(a: string, b: string): boolean {
  const [x, y] = [parts(a), parts(b)];
  const i = x.findIndex((n, at) => n !== (y[at] ?? 0));
  return i >= 0 && x[i]! > (y[i] ?? 0);
}

export interface Release { tag_name: string; draft: boolean; prerelease: boolean }

/** The newest finished release of the extension. The desktop app's releases are in the same list. */
export function newest(releases: Release[]): string | null {
  const versions = releases.flatMap(r => (r.draft || r.prerelease ? [] : /^extension-v(\d+(?:\.\d+)*)$/.exec(r.tag_name)?.[1] ?? []));
  return versions.reduce<string | null>((best, v) => (!best || newer(v, best) ? v : best), null);
}

/** Browsers update a copy from their store by themselves. Only one loaded from a ZIP file needs this. */
export const updatesByHand = async () => (await chrome.management.getSelf()).installType === 'development';

/** Asks GitHub for the newest version, at most once a day unless `now` is set. Nothing about the user is sent. False if there was no answer. */
export async function checkForUpdate(now = false): Promise<boolean> {
  if (!(await updatesByHand())) return true;
  const { checked, version } = await load('update');
  if (!now && Date.now() - checked < DAY) return true;
  try {
    const response = await fetch(RELEASES, { cache: 'no-store', credentials: 'omit', headers: { accept: 'application/vnd.github+json' } });
    if (!response.ok) throw new Error(response.statusText);
    await save('update', { checked: Date.now(), version: newest(await response.json() as Release[]) });
    return true;
  } catch {
    await save('update', { checked: Date.now() - DAY + HOUR, version }); // Offline, perhaps. Try again in an hour.
    return false;
  }
}

/** The newer version, and whether its files are already in the folder, waiting for a reload. */
export async function pendingUpdate(): Promise<{ version: string; ready: boolean } | null> {
  if (!(await updatesByHand())) return null;
  const current = chrome.runtime.getManifest().version;
  // The browser keeps the manifest it loaded, while files come straight from the folder.
  const onDisk = await fetch(chrome.runtime.getURL('manifest.json'), { cache: 'no-store' }).then(r => r.json()).then(m => String(m.version), () => current);
  if (newer(onDisk, current)) return { version: onDisk, ready: true };
  const { version } = await load('update');
  return version && newer(version, current) ? { version, ready: false } : null;
}
