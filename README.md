# International State Corp website (Cloudflare Pages)

Static site in `public/` + three small server functions in `functions/api/`:
- `checkout.js` creates a Stripe Checkout payment (S$29 default)
- `download.js` checks with Stripe that the order is paid and not refunded, then serves the PDF from private R2 storage
- `contact.js` emails the contact form to admin@istatecorp.com.sg (via Resend)

Cost: Cloudflare Pages, Functions (free plan: 100k requests/day) and R2 (free up to 10 GB) are $0 at your volume. Stripe charges per sale only. Domain renewal is separate.

## Deploy (no Stripe needed to go live with everything but payment)
1. Put this folder in a GitHub repo (or use Pages "Direct Upload" for `public/` only, but Functions need the Git route or `wrangler pages deploy`).
2. Cloudflare dashboard > Workers & Pages > Create > Pages > connect the repo. Build command: none. Output directory: `public`.
3. R2 > Create bucket `isc-ebooks`. Upload the PDF with the object name `ebook.pdf`.
4. Pages project > Settings > Functions > R2 bucket bindings: variable `EBOOKS` = bucket `isc-ebooks` (Production and Preview).
5. Settings > Environment variables (mark as Secret):
   - `RESEND_API_KEY` (free account at resend.com; verify istatecorp.com.sg to send from your own address, then set `CONTACT_FROM`, e.g. `ISC Website <website@istatecorp.com.sg>`)
   - `STRIPE_SECRET_KEY` (later, see below)
   - optional: `EBOOK_PRICE_CENTS` (default 2900; keep the S$ price in `build.py` in step)
6. Custom domain: Pages > Custom domains > add your .sg domain. If the domain is registered through the old builder, transfer it or change its nameservers to Cloudflare BEFORE the builder closes at end December. Do this early; transfers can take days.

## Stripe (when you are ready)
1. Apply for a Stripe Singapore account (needs company and director details; approval can take days).
2. Test first: use the `sk_test_...` key, pay with card 4242 4242 4242 4242, confirm you reach the thank-you page and the PDF downloads.
3. Swap in the `sk_live_...` key, redeploy, do one real S$29 purchase and refund it from the Stripe dashboard. After the refund, the download link should stop working.
Until the key is added, the Buy button shows "Payments are not set up yet".

## Behaviour to know
- The thank-you link (contains the Stripe session id) works for 30 days and can be shared by the buyer. For a S$29 ebook this is usually acceptable; tighten in `download.js` if needed.
- Each download re-checks Stripe, so refunded orders are blocked.
- Edit copy in `build.py`, run `python3 build.py`, commit. Pages are regenerated into `public/`.

## Still to confirm before launch
Ebook price, refund wording (currently 7 days), "reply within one working day" and "12 months of deadlines mapped" commitments, registration wording for the footer, real testimonials.
