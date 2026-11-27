import { json, EMAIL_RE, clean } from "../_lib.js";

// POST /api/contact -> emails the enquiry to the team via Resend (free tier is enough).
const esc = (s) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

export async function onRequestPost({ request, env }) {
  try {
    const b = await request.json().catch(() => ({}));
    if (b.website) return json({ ok: true }); // honeypot: pretend success
    const name = clean(b.name, 120), email = clean(b.email, 200), company = clean(b.company, 200);
    const phone = clean(b.phone, 40), topic = clean(b.topic, 80), message = clean(b.message, 3000);
    if (name.length < 2) return json({ error: "Please enter your name" }, 400);
    if (!EMAIL_RE.test(email)) return json({ error: "Please enter a valid email" }, 400);
    if (message.length < 5) return json({ error: "Please tell us a little more" }, 400);
    if (!env.RESEND_API_KEY) return json({ error: "Our form is not set up yet. Please email admin@istatecorp.com.sg." }, 503);

    const html = `<p><b>${esc(name)}</b> (${esc(email)}${phone ? ", " + esc(phone) : ""})</p>
<p>Company: ${esc(company || "-")}<br>Topic: ${esc(topic || "-")}</p><p>${esc(message).replace(/\n/g, "<br>")}</p>`;
    const res = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: { Authorization: `Bearer ${env.RESEND_API_KEY}`, "Content-Type": "application/json" },
      body: JSON.stringify({
        from: env.CONTACT_FROM || "ISC Website <onboarding@resend.dev>",
        to: [env.CONTACT_TO || "admin@istatecorp.com.sg"],
        reply_to: email,
        subject: `Website enquiry: ${topic || "General"} - ${name}`,
        html,
      }),
    });
    if (!res.ok) return json({ error: "Could not send your message. Please email admin@istatecorp.com.sg." }, 502);
    return json({ ok: true });
  } catch {
    return json({ error: "Could not send your message. Please email admin@istatecorp.com.sg." }, 400);
  }
}
