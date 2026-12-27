import { PLATFORMS } from '../platforms/index.ts';
import { load, type Import } from '../storage.ts';
import type { Message } from '../types.ts';

const count = (n: number) => n.toLocaleString('en');

export function describe({ state, total, have, note }: Import): string {
  const progress = total === undefined ? '' : have === total ? (total === 1 ? 'Your 1 solved problem is saved.' : `All ${count(total)} solved problems are saved.`) : `${count(have)} of ${count(total)} solved problems saved.`;
  if (state === 'running') return total === undefined ? 'Counting what you solved…' : `${count(have)} of ${count(total)} solved problems saved so far…`;
  if (state === 'stopped') return `${progress} Stopped. Refresh to carry on.`.trim();
  return [total === 0 ? 'No solved problems yet.' : progress, note].filter(Boolean).join(' ');
}

const send = (message: Message) => chrome.runtime.sendMessage(message);

/** Starts bringing in past solutions. The background carries on after this page closes. */
export const startImport = () => send({ type: 'import' });

/** Roughly how long is left, once there is enough to go by. */
export function timeLeft({ total, have, from }: Import, now = Date.now()): string {
  if (total === undefined || !from || have - from.have < 5) return '';
  const minutes = (now - from.at) / (have - from.have) * (total - have) / 60_000;
  if (minutes < 1) return 'Less than a minute left.';
  return minutes < 90 ? `About ${Math.round(minutes)} min left.` : `About ${Math.round(minutes / 60)} hours left.`;
}

/** Shows how each site is doing, with the button that starts or stops it. Returns the function that redraws it. */
export function pastSolutions(list: HTMLElement, button: HTMLButtonElement, summary: HTMLElement) {
  let busy = false;
  button.addEventListener('click', () => void (busy ? send({ type: 'stop' }) : startImport()));
  return async () => {
    const imports = await load('imports');
    busy = Object.values(imports).some(i => i.state === 'running');
    button.textContent = busy ? 'Stop' : 'Refresh';
    const known = Object.values(imports).filter(i => i.total);
    const [have, total] = [known.reduce((n, i) => n + i.have, 0), known.reduce((n, i) => n + i.total!, 0)];
    summary.hidden = !busy && !total;
    summary.textContent = `${busy ? 'Import running' : 'Import finished'}${total ? `: ${count(have)} of ${count(total)} (${Math.floor(have / total * 100)}%)` : '…'}`;
    if (!busy && Object.values(imports).some(i => i.state === 'stopped' || (i.state === 'failed' && i.total))) summary.textContent = summary.textContent.replace('finished', 'paused');
    list.replaceChildren(...PLATFORMS.filter(p => imports[p.id]).map(p => {
      const item = document.createElement('li');
      const text = document.createElement('small');
      text.className = 'mute';
      const one = imports[p.id]!;
      text.textContent = [describe(one), one.state === 'running' && timeLeft(one)].filter(Boolean).join(' ');
      item.append(p.name);
      if (one.state === 'running' || (one.total && one.have < one.total)) {
        const bar = document.createElement('progress');
        bar.setAttribute('aria-label', `${p.name} import`);
        // Without a value, the bar moves by itself, which fits while the problems are still being counted.
        if (one.total !== undefined) Object.assign(bar, { max: one.total || 1, value: one.have });
        item.append(bar);
      }
      item.append(text);
      return item;
    }));
  };
}
