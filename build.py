#!/usr/bin/env python3
"""Generates the static HTML pages into ./public. Edit copy here, run `python3 build.py`.
Not needed for deployment: the generated files in ./public are what Cloudflare serves."""
import html, pathlib

OUT = pathlib.Path(__file__).parent / "public"
SITE = {
    "name": "International State Corp",
    "address": "8 Ubi Road 2 #08-28 Zervex, Singapore 408538",
    "phones": ["(65) 9859 5689", "(65) 8767 0350"],
    "email": "admin@istatecorp.com.sg",
    "registration_note": "",  # fill in only once exact wording is confirmed
}
EBOOK_PRICE = 49  # SGD. Must match EBOOK_PRICE_CENTS (default 4900) in the Cloudflare settings.
EBOOK_TITLE = "The Singapore Business Blueprint"
EBOOK_SUB = "A plain-English guide to starting, running and growing a company in Singapore"

NAV = [("/", "Home"), ("/services", "Services"), ("/ebook", "Ebook"), ("/about", "About"), ("/faqs", "FAQs"), ("/contact", "Contact")]

ICONS = {
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M8 15l2.5 2.5L16 13"/>',
    "receipt": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
    "folder": '<path d="M3 6h6l2 2h10v11H3z"/><path d="M7 14l2.5 2.5L15 12"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5L16 9.5"/>',
}
def icon(name):
    return f'<div class="icon"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg></div>'

def esc(s): return html.escape(s, quote=True)

def reveal(inner, delay=0, frm=""):
    cls = "reveal" + (f" from-{frm}" if frm else "") + (f" d{delay}" if delay else "")
    return f'<div class="{cls}">{inner}</div>'

def page(path, title, desc, body, active):
    nav = "".join(f'<a href="{h}"{" class=active" if h == active else ""}>{l}</a>' for h, l in NAV[1:5])
    drawer = "".join(f'<a href="{h}">{l}</a>' for h, l in NAV)
    foot_nav = "".join(f'<a href="{h}">{l}</a>' for h, l in NAV)
    reg = f"<p>{esc(SITE['registration_note'])}</p>" if SITE["registration_note"] else ""
    doc = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website">
<link rel="icon" href="/assets/logo.png">
<link rel="stylesheet" href="/assets/site.css">
</head><body>
<header class="header"><div class="inner">
<a class="brand" href="/" aria-label="International State Corp home"><img src="/assets/logo.png" alt="International State Corp" width="171" height="46"></a>
<nav class="nav" aria-label="Main">{nav}</nav>
<a class="btn sm cta" href="/contact">Talk to us</a>
<button class="burger" type="button" aria-label="Menu" aria-expanded="false"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
</div><div class="drawer">{drawer}</div></header>
<main>{body}</main>
<footer class="footer"><div class="foot-inner"><div>
<img class="foot-logo" src="/assets/logo.png" alt="International State Corp">
<p>{esc(SITE['address'])}</p><p>{' / '.join(SITE['phones'])}<br><a href="mailto:{SITE['email']}">{SITE['email']}</a></p>{reg}
</div><div><strong>Explore</strong>{foot_nav}</div></div>
<p class="legal">© 2026 {SITE['name']} Pte Ltd. General information only; it is not legal, tax or financial advice.</p></footer>
<script src="/assets/site.js" defer></script>
</body></html>"""
    p = OUT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(doc, encoding="utf-8")

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def band(h, text, label="Talk to us", href="/contact", arrow=False, anim=True):
    inner = f'<div class="band"><div><h2>{h}</h2><p>{text}</p></div><a class="btn lg bandcta" href="{href}">{label}{" " + ARROW if arrow else ""}</a></div>'
    return reveal(inner, frm="scale") if anim else inner

def hero(eyebrow, h1, lead, extra=""):
    return f'<section class="hero"><div class="wrap"><p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p class="lead">{lead}</p>{extra}</div></section>'

# ---------------- Home ----------------
benefits = [
    ("user", "You always know who is handling it", "One named person looks after your books, filings and company records. You message them directly, not a ticket queue."),
    ("calendar", "Deadlines stop sneaking up on you", "We keep a calendar of every ACRA, IRAS and CPF date for your company and tell you what we need from you, well ahead of time."),
    ("receipt", "No surprises on the invoice", "A clear scope and a fixed monthly fee. If something falls outside it, we tell you and agree the price before we start."),
    ("clock", "More hours back for the business", "Bookkeeping, payroll filings and company secretarial work are handled, so you can spend your week on customers and growth."),
    ("chat", "Answers in plain English", "Ask a question and get a straight answer: what it means for your company, what to do and what it will cost."),
    ("folder", "Records you can show anyone", "Banks, investors, buyers and auditors ask for clean, up-to-date records. We keep yours ready before they ask."),
]
ribbon = ["Accounting", "Tax filings", "ACRA annual returns", "Company secretary", "GST", "Payroll and CPF", "PDPA and DPO", "Incorporation", "Business advisory"]
frustrations = [
    ("“Nobody told me it was due.”", "Late filings mean penalties and stress. Every date goes on a calendar with a named owner."),
    ("“Every time I call, I speak to someone new.”", "You get a named accountant who knows your company, so you never have to explain it twice."),
    ("“The bill was higher than I expected.”", "Fixed monthly fees and written scopes. Anything extra is quoted and agreed before work starts."),
    ("“I am not sure my records are in order.”", "We review your position, tell you what needs fixing and help you get back on track."),
]
rows = [
    ("Monthly books closed", "your accountant", "done", "✓ Done"), ("GST return (if registered)", "your accountant", "done", "✓ Filed"),
    ("Estimated Chargeable Income", "your accountant", "soon", "Due in 3 mths"), ("AGM and Annual Return", "your company secretary", "soon", "Scheduled"),
    ("Corporate tax (Form C-S)", "your accountant", "soon", "30 Nov"),
]
rows_html = "".join(f'<div class="row"><div>{a}<span class="who">Owner: <b>{b}</b></span></div><span class="chip {c}">{d}</span></div>' for a, b, c, d in rows)
cards = "".join(reveal(f'<div class="card">{icon(i)}<h3>{t}</h3><p>{d}</p></div>', idx % 3) for idx, (i, t, d) in enumerate(benefits))
quotes = "".join(reveal(f'<div class="quote"><h3>{t}</h3><p>{d}</p></div>', idx, "right") for idx, (t, d) in enumerate(frustrations))
marquee = "".join(f"<span>{r}</span>" for r in ribbon * 2)

home = f"""
<section class="hero"><div class="wrap hero-grid"><div>
<p class="eyebrow">For Singapore SME owners and directors</p>
<h1>Every deadline has <span class="accent">a name</span> on it.</h1>
<p class="lead">Run your company without wondering what is due, who is handling it or what it will cost. We take care of your books, tax and company filings, with one named person you can reach.</p>
<div class="actions"><a class="btn lg amber" href="/contact">Book a free 20-minute call</a><a class="btn lg ghost" href="/services">See how we help</a></div>
<p class="note">No obligation. We will tell you honestly if we are not the right fit.</p></div>
<aside class="visual" aria-label="Example compliance calendar"><div class="vhead"><h3>Example: your calendar</h3><span class="live">On track</span></div>{rows_html}</aside>
</div></section>
<div class="marquee" aria-hidden="true"><div class="track">{marquee}</div></div>
<section class="wrap"><div class="stats">
{reveal('<div class="stat"><b data-count="1">1</b><span>named person for your account</span></div>')}
{reveal('<div class="stat"><b data-count="1">1</b><span>working day reply target</span></div>', 1)}
{reveal('<div class="stat"><b data-count="12">12</b><span>months of deadlines mapped for you</span></div>', 2)}
{reveal('<div class="stat"><b>Fixed</b><span>monthly fee, agreed in writing</span></div>', 3)}
</div></section>
<section class="section wrap">{reveal('<p class="eyebrow">What changes for you</p><h2>Less worry. Fewer surprises. Clear ownership.</h2><p>Most owners do not want more accounting. They want to stop thinking about it. Here is what that looks like.</p>')}
<div class="cards">{cards}</div></section>
<section class="section wrap"><div class="split">
{reveal('<div class="sticky"><p class="eyebrow">Sound familiar?</p><h2>The problems we hear most from business owners</h2><p>If any of these ring true, you are not alone, and they are fixable.</p><a class="btn" href="/contact">Tell us your situation</a></div>', frm="left")}
<div class="quotes">{quotes}</div></div></section>
<section class="section wrap">{reveal('<div class="center"><p class="eyebrow">How it works</p><h2>Getting started takes three steps</h2></div>')}
<div class="steps">
{reveal('<div class="step"><div class="num">1</div><h3>A short call</h3><p>Tell us about your company. We ask the right questions and tell you what you actually need.</p></div>')}
{reveal('<div class="step"><div class="num">2</div><h3>A written proposal</h3><p>A clear scope, a fixed monthly fee and the name of the person looking after you.</p></div>', 2)}
{reveal('<div class="step"><div class="num">3</div><h3>We take over</h3><p>We handle the handover from your current provider, set up your calendar and keep you informed.</p></div>', 4)}
</div></section>
<section class="section wrap">{reveal(f'''<div class="ebook"><div class="cover"><div class="book"><small>International State Corp</small><i></i><strong>{EBOOK_TITLE}</strong></div></div>
<div><p class="eyebrow">Ebook</p><h2>Make better decisions before they get expensive.</h2><p>{EBOOK_SUB}. Written for founders who want confidence on structure, tax, hiring and compliance.</p>
<div class="actions"><a class="btn lg" href="/ebook">Get the ebook · S${EBOOK_PRICE}</a></div><p class="note">PDF, instant download after payment.</p></div></div>''', frm="scale")}</section>
<section class="wrap">{band("Know who owns your deadlines.", "Tell us what you need help with. We aim to reply within one working day.", arrow=True)}</section>
"""
page("index.html", f"{SITE['name']} | Singapore company compliance, with a name on every deadline",
     "Accounting, tax, ACRA filings and company secretarial support for Singapore SMEs. A named person, a fixed monthly fee and no missed deadlines to worry about.", home, "/")

# ---------------- Services ----------------
groups = [
    ("Start your company", "Set up", "Get set up properly the first time.", ["Company incorporation with ACRA", "Nominee director and registered address options", "Constitution, share structure and shareholder agreements", "Bank account and payment set-up guidance", "Work pass and foreign founder guidance"]),
    ("Accounting and bookkeeping", "Monthly", "Books that are up to date, not just at year-end.", ["Monthly bookkeeping on cloud accounting software", "Management accounts you can read", "Payables and receivables support", "Annual financial statements"]),
    ("Tax and filings", "Annual", "Filed correctly and on time.", ["Estimated Chargeable Income and Form C-S / C", "GST registration and returns", "Payroll, CPF and IR8A support", "Tax planning conversations"]),
    ("Company secretarial", "Annual", "Your statutory records, kept in order.", ["Named company secretary", "Annual Return and AGM documents", "Director and shareholder changes", "Board resolutions and registers", "Share allotments and transfers"]),
    ("PDPA and data protection", "Ongoing", "Practical help with data protection duties.", ["Outsourced Data Protection Officer (DPO)", "Policies, notices and consent wording", "Staff briefings", "Data breach response guidance"]),
    ("Business advisory", "As needed", "A second pair of eyes on important decisions.", ["Group and holding structures", "Fundraising and investor readiness records", "Restructuring and winding up", "Cleaning up records and getting back to compliance"]),
]
svc = "".join(reveal(f'<div class="svc"><div><span class="tag">{tag}</span><h3 style="margin-top:8px">{n}</h3><p>{intro}</p></div><ul>{"".join(f"<li>{i}</li>" for i in items)}</ul></div>') for n, tag, intro, items in groups)
body = hero("Services", "Everything your company needs, with one point of contact.", "Choose one service or a bundle. Either way you get a named person, a written scope and a fixed fee. Pricing is confirmed in your proposal after a short call.", '<div class="actions"><a class="btn lg amber" href="/contact">Get a proposal</a></div>') \
     + f'<section class="wrap">{svc}{band("Not sure what you need?", "Tell us where your company is today. We will point out what is required, what is optional and what can wait.", "Book a free call")}</section>'
page("services.html", f"Services | {SITE['name']}", "Incorporation, accounting, tax, company secretarial, PDPA/DPO and business advisory for Singapore SMEs.", body, "/services")

# ---------------- About ----------------
values = [("shield", "Integrity", "We tell you what you need to hear, including when the answer is that you do not need a service."),
          ("calendar", "Stability", "Reliable monthly rhythm, consistent people and records that stay in order year after year."),
          ("folder", "Capability", "Qualified people who understand Singapore rules and how real SMEs operate.")]
vals = "".join(reveal(f'<div class="card">{icon(i)}<h3>{t}</h3><p>{d}</p></div>', idx) for idx, (i, t, d) in enumerate(values))
body = hero("About us", "We exist so your compliance has an owner.", "Too many business owners find out about a missed deadline from a penalty notice. We built International State Corp to change that: a named person, clear scope and a promise to speak up early.") + f"""
<section class="section wrap">{reveal('<h2>Why we started</h2><p>Our founders work with Singapore companies every day on accounting, company secretarial, structuring and advisory. The same frustrations keep coming up: add-on fees nobody explained, a different contact every month and slow replies when something is urgent.</p><p>We wanted a firm where the person who knows your company is the person who answers, and where it is always clear who is responsible for what and by when.</p>')}</section>
<section class="section wrap">{reveal('<h2>What we stand for</h2>')}<div class="cards">{vals}</div></section>
<section class="section wrap">{reveal('<h2>Who we work with</h2><p>Owner-managed Singapore companies, start-ups, foreign founders setting up in Singapore and growing SMEs that have outgrown their current provider.</p><h2 style="margin-top:32px">Our commitments</h2><ul class="list"><li>A named person for your account</li><li>A written scope and fixed monthly fee</li><li>Deadlines tracked on a shared calendar</li><li>Plain-English answers and early warnings</li></ul>')}
{band("Let us look after your deadlines.", esc(SITE['address']))}</section>"""
page("about.html", f"About | {SITE['name']}", "Why International State Corp exists: accountable compliance support for Singapore SMEs.", body, "/about")

# ---------------- FAQs ----------------
faq = [
    ("Working with us", [
        ("Who will look after my company?", "A named accountant or company secretary is assigned to you and introduced at the start. You contact them directly."),
        ("How is pricing set?", "Fixed monthly fees based on your transaction volume and the services you choose, confirmed in a written proposal. Work outside the agreed scope is quoted before we start."),
        ("Can you take over from my current provider?", "Yes. We handle the handover: we request records, review the position and tell you about anything that needs fixing."),
        ("How quickly do you reply?", "We aim to reply within one working day. Urgent matters should be phoned through."),
        ("Do you work with foreign-owned companies?", "Yes. We help foreign founders with set-up, local director requirements and ongoing compliance."),
    ]),
    ("Deadlines and compliance", [
        ("What happens if a deadline is missed?", "We track deadlines on a shared calendar and chase what we need from you. Any deadline commitment is set out in your written proposal."),
        ("What filings does a Singapore company usually have?", "Most companies file an annual return with ACRA, Estimated Chargeable Income and the corporate tax return with IRAS, and GST returns if registered. Requirements vary by company."),
        ("Do I need an audit?", "Not every company does. Small companies may be exempt. We check your position against the current criteria."),
    ]),
    ("The ebook", [
        ("What format is the ebook?", "A PDF you can read on a computer, tablet or phone, and print."),
        ("How do I receive it?", "After payment you are taken to a download page where you can download the PDF straight away."),
        ("Is it legal or tax advice?", "No. It is general information. Rules change, so check the current position with a professional for your situation."),
        ("Can I get a refund?", "If the file does not open or you are unhappy, contact us within 7 days and we will refund you."),
    ]),
]
fh = "".join(reveal(f'<div style="margin-bottom:40px"><h2>{g}</h2>' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in qs) + "</div>") for g, qs in faq)
body = hero("FAQs", "Straight answers to common questions.", "Cannot find yours? Ask us and we will reply within one working day.") + f'<section class="section wrap">{fh}<a class="btn lg" href="/contact">Ask a question</a></section>'
page("faqs.html", f"FAQs | {SITE['name']}", "Answers to common questions about working with International State Corp, deadlines and our ebook.", body, "/faqs")

# ---------------- Ebook ----------------
inside = ["Choosing the right structure: sole proprietor, partnership or company", "Setting up, banking and the first 90 days", "Tax, GST and what to expect each year",
          "Hiring staff and foreign talent, CPF and payroll basics", "Company secretarial and ACRA obligations explained", "Data protection (PDPA) in practice",
          "Funding, shareholder agreements and exits", "Checklists you can use straight away"]
buy = f"""<div class="panel"><div class="price">S${EBOOK_PRICE}</div><p class="note" style="margin-top:0">One-time payment in SGD. Instant download after payment.</p>
<form id="buy-form" class="buy" novalidate>
<label class="field"><span>Your name</span><input name="name" required maxlength="120" autocomplete="name"></label>
<label class="field"><span>Email for your receipt</span><input name="email" type="email" required maxlength="200" autocomplete="email"></label>
<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<p class="msg-error" id="buy-error" role="alert"></p>
<button class="btn lg" type="submit">Buy for S${EBOOK_PRICE}</button>
<p class="terms"><strong>Refund:</strong> if the file does not open or the ebook is not what you expected, tell us within 7 days and we will refund you in full. Card payment is handled securely by Stripe; we never see your card details.</p>
</form></div>"""
body = f"""<section class="hero"><div class="wrap hero-grid"><div><p class="eyebrow">Ebook</p><h1>{EBOOK_TITLE}</h1>
<p class="lead">{EBOOK_SUB}. Make better decisions before you spend money on the wrong structure, the wrong hire or a missed filing.</p>
<p class="note">PDF, around 95 pages. General information, not legal or tax advice.</p></div>{buy}</div></section>
<section class="section wrap"><h2>What is inside</h2><ul class="list">{"".join(f"<li>{i}</li>" for i in inside)}</ul><p>Rules change. The ebook reflects the position when it was written, so check current requirements before acting on them.</p>
{band("Want help applying it?", "Book a free call and we will talk through your situation.", anim=False)}</section>"""
page("ebook.html", f"{EBOOK_TITLE} ebook | {SITE['name']}", "A plain-English guide to starting and running a company in Singapore. Instant download after payment.", body, "/ebook")

# ---------------- Thank you ----------------
body = hero("Thank you", "Your ebook", "") .replace('<p class="lead"></p>', "") + """
<section class="section wrap" id="thanks"><div class="success"><h2 style="font-size:1.4rem">Confirming your payment…</h2>
<p id="thanks-status">One moment while we check with Stripe.</p>
<a id="thanks-download" class="btn lg" href="#" hidden>Download the ebook (PDF)</a>
<p class="note">Keep this page open until the download starts. If you have any trouble, email <a href="mailto:admin@istatecorp.com.sg">admin@istatecorp.com.sg</a> with the email you used to pay.</p></div></section>"""
page("thank-you.html", f"Thank you | {SITE['name']}", "Download your ebook.", body, "/ebook")

# ---------------- Contact ----------------
topics = ["Accounting and tax", "Company secretarial", "Starting a company", "PDPA / DPO", "Business advisory", "Switching provider", "Something else"]
opts = "".join(f"<option>{t}</option>" for t in topics)
body = hero("Contact", "Tell us what you need. We will reply within one working day.", "") .replace('<p class="lead"></p>', "") + f"""
<section class="section wrap"><div class="grid2"><div>
<form id="contact-form" novalidate>
<label class="field"><span>Your name</span><input name="name" required maxlength="120"></label>
<label class="field"><span>Email</span><input name="email" type="email" required maxlength="200"></label>
<label class="field"><span>Company (optional)</span><input name="company" maxlength="200"></label>
<label class="field"><span>Phone (optional)</span><input name="phone" maxlength="40"></label>
<label class="field"><span>What do you need help with?</span><select name="topic">{opts}</select></label>
<label class="field"><span>Message</span><textarea name="message" rows="5" required maxlength="3000"></textarea></label>
<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<p class="msg-error" id="contact-error" role="alert"></p>
<button class="btn lg" type="submit">Send message</button></form>
<div class="success" id="contact-ok" hidden><h3>Thank you. We have your message.</h3><p>A member of our team will reply within one working day.</p></div>
</div><aside class="panel"><h3>Visit or call</h3><p>{esc(SITE['address'])}</p><p>{' / '.join(SITE['phones'])}</p><p><a href="mailto:{SITE['email']}">{SITE['email']}</a></p></aside></div></section>"""
page("contact.html", f"Contact | {SITE['name']}", "Book a free call with International State Corp. We reply within one working day.", body, "/contact")
print("built", sorted(p.name for p in OUT.glob("*.html")))
