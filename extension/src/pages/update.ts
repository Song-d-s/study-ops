import { save } from '../storage.ts';
import { checkForUpdate, DOWNLOADS, pendingUpdate, updatesByHand } from '../update.ts';

const $ = (id: string) => document.getElementById(id)!;

async function render() {
  const update = await pendingUpdate();
  $('update').hidden = !update;
  if (!update) return;
  $('update-title').textContent = update.ready ? `Version ${update.version} is ready` : `Version ${update.version} is out`;
  $('update-text').textContent = update.ready ? 'Reload study-ops to start using it. Your solutions and settings stay.'
    : 'Download it and unzip it over the folder you loaded study-ops from. Then press Reload. Your solutions and settings stay.';
  $('update-get').hidden = update.ready;
  $('update-reload').className = update.ready ? '' : 'quiet';
}

/** Tells the user about a newer version, in the page's own notice and check button. */
export async function showUpdates() {
  $('update-get').setAttribute('href', DOWNLOADS);
  $('update-reload').addEventListener('click', async () => {
    await save('reopen', true); // Settings opens again after the reload and shows the version.
    chrome.runtime.reload();
  });
  const check = $('update-check') as HTMLButtonElement;
  check.hidden = !(await updatesByHand());
  check.addEventListener('click', async () => {
    check.disabled = true;
    const answered = await checkForUpdate(true);
    await render();
    const found = !$('update').hidden;
    check.textContent = found ? 'Update available' : answered ? 'You have the latest' : "Couldn't check. Try again";
    check.disabled = false;
    if (found) $('update').scrollIntoView({ block: 'center' }); // The button is at the other end of the popup.
  });
  chrome.storage.onChanged.addListener(changes => { if (changes.update) void render(); });
  await render();
  await checkForUpdate();
}
