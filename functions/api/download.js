import { json, stripe } from "../_lib.js";

// GET /api/download?session_id=cs_...            -> streams the PDF if the payment is real
// GET /api/download?session_id=cs_...&check=1    -> { paid: true } without sending the file
// Payment is verified with Stripe on every request. Refunded orders are refused.
const MAX_AGE_DAYS = 30;

export async function onRequestGet({ request, env }) {
  const url = new URL(request.url);
  const sid = url.searchParams.get("session_id") || "";
  if (!/^cs_(test|live)_[A-Za-z0-9]+$/.test(sid)) return json({ error: "Order not found" }, 404);

  try {
    const session = await stripe(env, "GET", `/v1/checkout/sessions/${sid}`, { "expand[]": "payment_intent.latest_charge" });
    const charge = session.payment_intent && session.payment_intent.latest_charge;
    const ageDays = (Date.now() / 1000 - session.created) / 86400;

    if (session.metadata?.product !== "ebook") return json({ error: "Order not found" }, 404);
    if (session.payment_status !== "paid") return json({ error: "Payment not completed yet" }, 402);
    if (charge && (charge.refunded || charge.amount_refunded > 0)) return json({ error: "This order was refunded" }, 403);
    if (ageDays > MAX_AGE_DAYS) return json({ error: "This download link has expired. Email admin@istatecorp.com.sg and we will resend it." }, 410);

    if (url.searchParams.get("check")) return json({ paid: true });

    const obj = await env.EBOOKS.get(env.EBOOK_OBJECT || "ebook.pdf");
    if (!obj) return json({ error: "The file is not available yet. Please email admin@istatecorp.com.sg." }, 500);
    return new Response(obj.body, {
      headers: {
        "Content-Type": "application/pdf",
        "Content-Disposition": 'attachment; filename="The-Singapore-Business-Blueprint.pdf"',
        "Cache-Control": "private, no-store",
      },
    });
  } catch (err) {
    return json({ error: "Could not verify your order. Please try again or email admin@istatecorp.com.sg." }, 400);
  }
}
