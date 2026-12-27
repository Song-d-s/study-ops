import { useState } from 'react';
import AppIcon from './AppIcon';
import { BROWSERS, extDownload } from '../data/site';
import { browserName, copyText, useInBrowser } from '../lib/hooks';

// Where each browser keeps its extensions, and the Developer mode switch on that page.
const GUIDES = [
  { id: 'chrome', name: 'Chrome', address: 'chrome://extensions', side: 'top right' },
  { id: 'edge', name: 'Edge', address: 'edge://extensions', side: 'left' },
] as const;

/** Adding the extension from its ZIP file, one small picture per step. Starts on the visitor's own browser. */
export default function InstallGuide() {
  const mine = useInBrowser() ? browserName() : null;
  const [picked, pick] = useState<'chrome' | 'edge' | null>(null);
  const [copied, setCopied] = useState(false);
  const g = GUIDES.find(x => x.id === (picked ?? mine)) ?? GUIDES[0];
  const zip = BROWSERS.find(b => b.id === g.id)!.zip!;
  const copy = () => copyText(g.address, () => {
    setCopied(true);
    setTimeout(() => setCopied(false), 1600);
  });
  return (
    <section className="ig" id="install" aria-labelledby="ig-title">
      <div className="ig-head">
        <div>
          <h3 id="ig-title">Add it to {g.name} in 4 steps</h3>
          <p>It isn't in the store yet, so you add it by hand. You only do this once.</p>
        </div>
        <div className="ig-pick" role="group" aria-label="Your browser">
          {GUIDES.map(x => (
            <button type="button" key={x.id} aria-pressed={x.id === g.id} onClick={() => { pick(x.id); setCopied(false); }}><AppIcon id={x.id} />{x.name}</button>
          ))}
        </div>
      </div>
      <ol>
        <li>
          <div className="ig-pic" aria-hidden="true"><span className="ig-file">.zip</span><i className="ig-arrow" /><span className="ig-folder" /></div>
          <h4>Download and unzip</h4>
          <p>Put the folder somewhere you will keep it. {g.name} runs the extension from there.</p>
          <a className="btn primary" href={extDownload(zip)}>Download .zip</a>
        </li>
        <li>
          <div className="ig-pic" aria-hidden="true"><span className="ig-bar">{g.address}</span></div>
          <h4>Open the extensions page</h4>
          <p>Copy this address, paste it into a new tab and press Enter.</p>
          <button type="button" className="btn ghost" onClick={copy} aria-label={`Copy ${g.address}`}><span aria-live="polite">{copied ? 'Copied' : 'Copy address'}</span></button>
        </li>
        <li>
          <div className="ig-pic" aria-hidden="true"><span className="ig-switch">Developer mode<i /></span></div>
          <h4>Turn on Developer mode</h4>
          <p>The switch is {g.side === 'left' ? 'on the left' : 'at the top right'} of that page.</p>
        </li>
        <li>
          <div className="ig-pic" aria-hidden="true"><span className="ig-load">Load unpacked</span><i className="ig-arrow" /><span className="ig-folder" /></div>
          <h4>Load the folder</h4>
          <p>Choose <b>Load unpacked</b> and pick the folder you unzipped. Setup then opens by itself.</p>
        </li>
      </ol>
      <div className="ig-update">
        <p><b>Already have it?</b> Unzip the new version over the same folder, then press the reload button on its card on the extensions page and refresh any open problem pages.</p>
        <p><b>Don't remove the old one first.</b> That deletes the solutions it saved.</p>
      </div>
    </section>
  );
}
