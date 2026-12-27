// The contact form's backend: a Google Apps Script web app that emails each message to the account that owns it.
// This is a copy for reference; the running one lives at script.google.com. To set it up:
//   1. script.google.com > New project, paste this file, save.
//   2. Deploy > New deployment > Web app. Execute as: Me. Who has access: Anyone. Approve the email permission.
//   3. Put the address it gives, ending in /exec, in website/src/data/contact.json.
// After editing, use Deploy > Manage deployments > Edit > New version, which keeps the same address.
function doPost(e) {
  try {
    const m = JSON.parse(e.postData.contents);
    const line = (x, max) => String(x || '').replace(/\s+/g, ' ').trim().slice(0, max);
    // Spam: people never see the trap field, and nobody fills the form in within 3 seconds.
    if (m.trap || !(m.seconds >= 3)) return reply(false);
    const name = line(m.name, 100), email = line(m.email, 200), message = String(m.message || '').trim();
    if (!name || !/^[^\s@,;<>]+@[^\s@,;<>]+\.[^\s@,;<>]+$/.test(email) || message.length < 10 || message.length > 5000) return reply(false);
    const subject = line(m.subject, 150);
    const rows = [
      ['Name', name],
      ['Email', email],
      ['Reason', line(m.reason, 60)],
      ['Subject', subject],
      ...Object.entries(m.details || {}).slice(0, 10).map(([k, v]) => [line(k, 40), line(v, 500)]),
      ['Received', Utilities.formatDate(new Date(), 'Asia/Kolkata', "EEE d MMM yyyy, h:mm a 'IST'")],
      ['Sent from', line(m.page, 300)],
    ].map(([k, v]) => [k, v || 'Not given']);
    MailApp.sendEmail({
      to: Session.getEffectiveUser().getEmail(),
      name: 'study-ops contact form',
      replyTo: email,
      subject: `[study-ops] ${subject}`,
      body: [...rows.map(([k, v]) => `${k}: ${v}`), '', message].join('\n'),
      htmlBody: html(name, email, subject, rows, message),
    });
    return reply(true);
  } catch (err) {
    console.error(err);
    return reply(false);
  }
}

// Everything a visitor typed goes through safe(), so it is shown as text and can't add links or code to the email.
function html(name, email, subject, rows, message) {
  const safe = x => String(x).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  const font = 'font-family:Arial,Helvetica,sans-serif;';
  const row = ([k, v]) => `<tr>
    <td valign="top" width="130" style="${font}padding:9px 12px 9px 0;border-bottom:1px solid #e6e8f2;font-size:13px;color:#5a6080">${safe(k)}</td>
    <td valign="top" style="${font}padding:9px 0;border-bottom:1px solid #e6e8f2;font-size:14px;color:#151833;word-break:break-word">${safe(v)}</td></tr>`;
  const mailto = `mailto:${encodeURIComponent(email)}?subject=${encodeURIComponent(`Re: ${subject}`)}`;
  return `<div style="background:#f3f4fa;padding:24px 12px">
  <table role="presentation" align="center" width="100%" cellspacing="0" cellpadding="0" style="max-width:600px;margin:0 auto;background:#ffffff;border:1px solid #e0e3f0;border-radius:12px">
    <tr><td style="${font}background:#5b4be0;border-radius:12px 12px 0 0;padding:20px 24px;color:#ffffff">
      <div style="font-size:13px;color:#e2deff">study-ops contact form</div>
      <div style="font-size:20px;font-weight:bold;padding-top:4px">New message from ${safe(name)}</div></td></tr>
    <tr><td style="${font}padding:22px 24px 6px">
      <div style="font-size:13px;color:#5a6080;padding-bottom:8px">Message</div>
      <div style="font-size:15px;line-height:1.55;color:#151833;word-break:break-word">${safe(message).replace(/\r?\n/g, '<br>')}</div></td></tr>
    <tr><td style="padding:16px 24px 4px"><table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="border-top:1px solid #e6e8f2">${rows.map(row).join('')}</table></td></tr>
    <tr><td style="${font}padding:18px 24px 24px"><a href="${safe(mailto)}" style="display:inline-block;background:#5b4be0;color:#ffffff;text-decoration:none;font-size:14px;font-weight:bold;padding:11px 20px;border-radius:8px">Reply to ${safe(name)}</a></td></tr>
  </table></div>`;
}

function reply(ok) {
  return ContentService.createTextOutput(JSON.stringify({ ok })).setMimeType(ContentService.MimeType.JSON);
}
