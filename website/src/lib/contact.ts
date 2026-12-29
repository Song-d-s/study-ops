import contact from '../data/contact.json';

/** The Apps Script checks these limits too: scripts/contact-form.gs. */
export const MIN_MESSAGE = 10, MAX_MESSAGE = 5000, MIN_SECONDS = 3;

export interface ContactMessage {
  reason: string;
  subject: string;
  name: string;
  email: string;
  message: string;
  details: Record<string, string>;
  /** The address of the page it was sent from. */
  page: string;
  /** A field people can't see, so only a bot fills it in. */
  trap: string;
  /** How long the form was open. */
  seconds: number;
}

/**
 * Sends the message to the Google Apps Script web app in src/data/contact.json. With no address there, nothing is
 * sent and the page says so. Throws if sending fails.
 */
export async function sendContact(m: ContactMessage): Promise<{ sent: boolean }> {
  if (!contact.url) return { sent: false };
  // As plain text, because Apps Script can't answer the check a browser makes before posting JSON to another site.
  const r = await fetch(contact.url, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(m), signal: AbortSignal.timeout(30_000) });
  if (!r.ok || (await r.json()).ok !== true) throw new Error('The message was not accepted');
  return { sent: true };
}
