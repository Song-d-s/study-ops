import type { PlatformId, Submission } from './types.ts';

export type Auth =
  | { kind: 'token'; login: string; token: string }
  | { kind: 'app'; login: string; token: string; expiresAt?: number; refreshToken?: string };

/** One accepted solution. It is kept here whether or not GitHub is connected. */
export interface Solved {
  submission: Submission;
  /** When it was solved or saved, or 0 if the site doesn't say. */
  at: number;
  /** Brought in from the site's history. These go to GitHub many to a commit. */
  past?: boolean;
  /** Where the copy on GitHub is, once there is one. */
  url?: string;
  /** Why the last try at GitHub failed. */
  error?: string;
}

/** Bringing in past solutions from one site. */
export interface Import {
  state: 'running' | 'done' | 'stopped' | 'failed';
  /** Problems the site lists as solved, once that is known. */
  total?: number;
  /** How many of those are saved here. */
  have: number;
  /** What went wrong, or what was left out. */
  note?: string;
}

interface Schema {
  auth: Auth | null;
  /** "owner/name" for each platform. */
  repos: Partial<Record<PlatformId, string>>;
  /** Oldest first. */
  solved: Solved[];
  /** The last submission seen on a page and what came of it, so a missing one can be explained. */
  noticed: { platform: PlatformId; note: string; at: number } | null;
  imports: Partial<Record<PlatformId, Import>>;
  /** Where the user is in setup. Saving works from the start, whatever this says. */
  setup: 'where' | 'github' | 'done';
  /** Opens settings again after the extension reloads itself. */
  reopen: boolean;
}

const DEFAULTS: Schema = { auth: null, repos: {}, solved: [], imports: {}, noticed: null, setup: 'where', reopen: false };

export async function load<K extends keyof Schema>(key: K): Promise<Schema[K]> {
  return ((await chrome.storage.local.get(key)) as Partial<Schema>)[key] ?? DEFAULTS[key];
}

export async function save<K extends keyof Schema>(key: K, value: Schema[K]): Promise<void> {
  await chrome.storage.local.set({ [key]: value });
}

/** Solutions that should be on GitHub but aren't yet. Empty when GitHub isn't connected. */
export async function waiting(): Promise<Solved[]> {
  const [auth, repos, solved] = await Promise.all([load('auth'), load('repos'), load('solved')]);
  return auth ? solved.filter(s => !s.url && repos[s.submission.platform]) : [];
}
