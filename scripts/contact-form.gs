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
    const name = line(m.name, 100), email = line(m.email, 200), message = String(m.message || '').trim();
    if (!name || !/^[^\s@,;<>]+@[^\s@,;<>]+\.[^\s@,;<>]+$/.test(email) || message.length < 10 || message.length > 5000) return reply(false);
    const details = Object.entries(m.details || {}).slice(0, 10).map(([k, v]) => `${line(k, 40)}: ${line(v, 500)}`);
    MailApp.sendEmail({
      to: Session.getEffectiveUser().getEmail(),
      replyTo: email,
      subject: `[study-ops] ${line(m.subject, 150)}`,
      body: [`From: ${name} <${email}>`, `Reason: ${line(m.reason, 40)}`, ...details, '', message].join('\n'),
    });
    return reply(true);
  } catch (err) {
    console.error(err);
    return reply(false);
  }
}

function reply(ok) {
  return ContentService.createTextOutput(JSON.stringify({ ok })).setMimeType(ContentService.MimeType.JSON);
}
