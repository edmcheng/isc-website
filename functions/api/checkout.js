import { json, stripe, EMAIL_RE, clean } from "../_lib.js";

// POST /api/checkout  { name, email, website(honeypot) } -> { url } (Stripe Checkout)
export async function onRequestPost({ request, env }) {
  try {
    const body = await request.json().catch(() => ({}));
    if (body.website) return json({ error: "Could not start checkout" }, 400); // honeypot
    const name = clean(body.name, 120);
    const email = clean(body.email, 200);
    if (name.length < 2) return json({ error: "Please enter your name" }, 400);
    if (!EMAIL_RE.test(email)) return json({ error: "Please enter a valid email" }, 400);

    const origin = new URL(request.url).origin;
    const amount = String(parseInt(env.EBOOK_PRICE_CENTS || "4900", 10));
    const session = await stripe(env, "POST", "/v1/checkout/sessions", {
      mode: "payment",
      customer_email: email,
      "line_items[0][quantity]": "1",
      "line_items[0][price_data][currency]": "sgd",
      "line_items[0][price_data][unit_amount]": amount,
      "line_items[0][price_data][product_data][name]": "The Singapore Business Blueprint (ebook, PDF)",
      "metadata[product]": "ebook",
      "metadata[buyer_name]": name,
      "payment_intent_data[description]": "The Singapore Business Blueprint ebook",
      "payment_intent_data[metadata][product]": "ebook",
      success_url: `${origin}/thank-you?session_id={CHECKOUT_SESSION_ID}`,
      cancel_url: `${origin}/ebook`,
    });
    return json({ url: session.url });
  } catch (err) {
    const msg = err instanceof Error ? err.message : "Could not start checkout";
    return json({ error: msg === "Payments are not set up yet" ? msg : "Could not start checkout. Please try again or email us." }, 400);
  }
}
