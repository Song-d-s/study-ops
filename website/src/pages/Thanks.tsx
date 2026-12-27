import { useState } from 'react';
import { PORTAL, TEST_LINK, getReceipt } from '../lib/checkout';
import { copyText, useInBrowser } from '../lib/hooks';
import { to } from '../lib/url';

const TEXT = {
  paid: ['You’re all set', 'Thank you for supporting study-ops. Dodo Payments has emailed your receipt and licence key.'],
  pending: ['Your payment is being confirmed', 'Some payments, such as UPI, can take a little while. Dodo Payments will email you as soon as it’s done, so there’s no need to pay again.'],
  failed: ['The payment didn’t go through', 'Your plan hasn’t started. You can try again, or choose another way to pay.'],
  none: ['Looking for your order?', 'Dodo Payments sends your receipt and licence key by email. Check your spam folder if you can’t see it.'],
} as const;

// Where Dodo's checkout sends people back to.
export default function Thanks() {
  // The built page has no receipt in it, so show one only once React has taken the page over.
  const inBrowser = useInBrowser();
  const r = inBrowser ? getReceipt() : null;
  const portal = TEST_LINK && !inBrowser ? null : PORTAL; // the built page has no test portal link
  const [copied, setCopied] = useState(false);
  const [title, text] = TEXT[r?.result ?? 'none'];
  const keys = r?.result === 'paid' ? r.keys : [];
  return (
    <main>
      <section className="page-head band thanks"><div className="wrap">
        <h1>{title}</h1>
        <p className="lead">{text}</p>
        {keys.length > 0 && (
          <div className="panel licence">
            <h2>{keys.length > 1 ? 'Your licence keys' : 'Your licence key'}</h2>
            {keys.map(k => <code key={k}>{k}</code>)}
            <button type="button" className="btn ghost" onClick={() => copyText(keys.join('\n'), () => setCopied(true))}><span aria-live="polite">{copied ? 'Copied' : keys.length > 1 ? 'Copy all' : 'Copy'}</span></button>
            <p className="fine">Keep {keys.length > 1 ? 'these' : 'this'} safe. {keys.length > 1 ? 'They won’t' : 'It won’t'} show here again.</p>
          </div>
        )}
        <div className="cta-row">
          {r?.result === 'failed' ? <a className="btn primary" href={to('pricing/')}>Back to pricing</a> : <a className="btn primary" href={to('#solutions')}>Browse solutions</a>}
          {portal && <a className="btn ghost" href={portal}>Manage or cancel your plan</a>}
          <a className="btn ghost" href={to('contact/')}>Get help</a>
        </div>
      </div></section>
    </main>
  );
}
