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

/** Shows how each site is doing, with the button that starts or stops it. Returns the function that redraws it. */
export function pastSolutions(list: HTMLElement, button: HTMLButtonElement) {
  let busy = false;
  button.addEventListener('click', () => void (busy ? send({ type: 'stop' }) : startImport()));
  return async () => {
    const imports = await load('imports');
    busy = Object.values(imports).some(i => i.state === 'running');
    button.textContent = busy ? 'Stop' : 'Refresh';
    list.replaceChildren(...PLATFORMS.filter(p => imports[p.id]).map(p => {
      const item = document.createElement('li');
      const text = document.createElement('small');
      text.className = 'mute';
      text.textContent = describe(imports[p.id]!);
      item.append(p.name, text);
      return item;
    }));
  };
}
