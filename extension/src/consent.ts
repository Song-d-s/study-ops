/** The kinds of data Firefox asks people about before they go to GitHub. Empty in other browsers, which have no such question. */
declare const CONSENT: string[];

// Chrome's types don't know data_collection, and Chrome refuses it, so it is only there for Firefox.
const withConsent = (origins: string[]) => ({ origins, ...(CONSENT.length && { data_collection: CONSENT }) }) as chrome.permissions.Permissions;

/** Asks for access to these addresses and for consent, if either is missing. Has to be the first thing a click does. */
export const askToShare = (origins: string[]) => chrome.permissions.request(withConsent(origins));

/** False once someone takes their consent back in Firefox's add-on settings. */
export const maySend = async () => !CONSENT.length || chrome.permissions.contains(withConsent([]));
