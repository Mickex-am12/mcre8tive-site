"""Generates the inner pages of mcre8tive.com from shared templates.
Run:  python3 _build/build.py   (from the site folder)
Edit content in _build/content.py, then re-run and redeploy."""
import json, os, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from posts import POSTS
import og
POSTS = sorted(POSTS, key=lambda p: p["date"], reverse=True)
from content import SPRINT, SERVICES, PRICING_PAGE, OVERVIEW, WORK, PRIVACY, TERMS, LEGAL_UPDATED, ABOUT, HOME_FAQS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://mcre8tive.com"
ICONS = {
  "web": "M3 4h18v12H3zM8 20h8M12 16v4",
  "seo": "M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM21 21l-5-5",
  "ads": "M3 17l6-6 4 4 8-8M15 7h6v6",
  "auto": "M4 6h16v12H4zM4 7l8 6 8-6",
  "social": "M18 8a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM18 22a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM8.6 13.5l6.8 4M15.4 6.5l-6.8 4",
}
e = html.escape

ORG = {"@type": "ProfessionalService", "@id": SITE + "/#org", "name": "M_Cre8tive", "alternateName": ["mcre8tive", "M Cre8tive", "Mcre8tive"],
  "url": SITE + "/", "logo": SITE + "/assets/img/icon-512.png", "image": SITE + "/assets/img/og-image.jpg",
  "email": "michael@mcre8tive.com", "telephone": "+2348133344414", "priceRange": "$$", "areaServed": "Worldwide",
  "knowsLanguage": ["en", "es", "fr", "de", "yo"], "address": {"@type": "PostalAddress", "streetAddress": "FUTA South Gate, beside Deeper Life Campus Fellowship", "addressLocality": "Akure", "addressRegion": "Ondo", "addressCountry": "NG"}, "founder": {"@id": SITE + "/about/#michael"}, "sameAs": ["https://www.upwork.com/freelancers/~01d6bae614075f5ee3", "https://www.linkedin.com/company/mcre8tive/", "https://www.linkedin.com/in/michael-adeyemi-5896423b3/", "https://www.instagram.com/mcre8tive_/", "https://web.facebook.com/adeyemi.michealoluwaseun.3"]}
PERSON = {"@type": "Person", "@id": SITE + "/about/#michael", "name": "Michael Adeyemi", "jobTitle": "Web Designer & Digital Marketer",
  "worksFor": {"@id": SITE + "/#org"}, "url": SITE + "/about/", "image": SITE + "/assets/img/michael-portrait.webp",
  "knowsLanguage": ["English", "Spanish", "French", "German", "Yoruba"], "alumniOf": {"@type": "CollegeOrUniversity", "name": "Federal University of Technology Akure"}, "sameAs": ["https://www.upwork.com/freelancers/~01d6bae614075f5ee3", "https://www.linkedin.com/in/michael-adeyemi-5896423b3/", "https://www.instagram.com/mcre8tive_/", "https://web.facebook.com/adeyemi.michealoluwaseun.3"],
  "knowsAbout": ["Web design", "Squarespace", "WordPress", "Shopify", "Search engine optimization", "Google Ads", "Meta Ads", "Email marketing", "Marketing automation", "Social media marketing"],
  "award": "Squarespace Gold Partner", "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": n} for n in ABOUT["certs"]]}

def graph(*nodes):
    return {"@context": "https://schema.org", "@graph": [ORG, PERSON] + list(nodes)}

def head(title, desc, path, schema=None, image="/assets/img/og-image.jpg"):
    s = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in (schema or []))
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/img/icon-32.png">
<link rel="apple-touch-icon" href="/assets/img/icon-180.png">
<meta name="theme-color" content="#071123">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
{s}<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-WQS5JGGK"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());</script>
</head>
<body>
'''

HEADER = '''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="/" aria-label="M_Cre8tive home"><img src="/assets/img/logo-white.png" alt="M_Cre8tive" width="814" height="101"></a>
    <nav class="nav" id="nav" aria-label="Main">
      <a href="/services/">Services</a>
      <a href="/work/">Work</a>
      <a href="/pricing/">Pricing</a>
      <a href="/about/">About</a>
      <a href="/blog/">Blog</a>
    </nav>
    <div class="header-actions">
      <a class="btn" href="#audit">Book a Free Call</a>
      <button class="menu-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="nav">
        <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
      </button>
    </div>
  </div>
</header>
'''

CTA = '''<section class="cta" id="audit">
  <div class="wrap">
    <div>
      <h2>{title}</h2>
      <p>{text}</p>
    </div>
    <form class="form" name="free-audit" method="POST" action="/thank-you/" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="free-audit">
      <input type="hidden" name="page" value="{page}">
      <p class="hidden"><label>Don't fill this out: <input name="bot-field"></label></p>
      <label>Your name<input type="text" name="name" autocomplete="name" required></label>
      <label>Email<input type="email" name="email" autocomplete="email" required></label>
      <label>Website URL<input type="url" name="website" placeholder="https://" required></label>
      <label>Main goal
        <select name="goal">
          <option>More leads</option>
          <option>New website</option>
          <option>Better Google rankings</option>
          <option>Ads that convert</option>
          <option>Automation</option>
        </select>
      </label>
      <button class="btn btn-dark" type="submit">{button}</button>
      <p class="form-note">I reply within one business day. Your details are never shared.</p>
    </form>
  </div>
</section>
'''

FOOTER = '''<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="footer-brand">
      <img src="/assets/img/logo-white.png" alt="M_Cre8tive" width="814" height="101" loading="lazy">
      <p>Websites, SEO and ads that grow small businesses. Hablamos español.</p>
      <div class="footer-social"><a href="https://web.facebook.com/adeyemi.michealoluwaseun.3" target="_blank" rel="noopener me" aria-label="M_Cre8tive on Facebook"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8h3V4h-3c-2.8 0-4.5 1.8-4.5 4.6V11H7v4h2.5v9h4v-9h3l.5-4h-3.5V8.8c0-.5.3-.8.5-.8z"/></svg></a><a href="https://www.instagram.com/mcre8tive_/" target="_blank" rel="noopener me" aria-label="M_Cre8tive on Instagram"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 7.3A4.7 4.7 0 1 0 12 16.7 4.7 4.7 0 0 0 12 7.3zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6zm6-7.9a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0zM12 3.6c2.7 0 3 0 4.1.1 2.7.1 4 1.4 4.1 4.1.1 1.1.1 1.4.1 4.1s0 3-.1 4.1c-.1 2.7-1.4 4-4.1 4.1-1.1.1-1.4.1-4.1.1s-3 0-4.1-.1c-2.7-.1-4-1.4-4.1-4.1C3.7 15 3.6 14.7 3.6 12s0-3 .1-4.1C3.8 5.2 5.1 3.9 7.8 3.8 8.9 3.7 9.3 3.6 12 3.6zM12 2c-2.7 0-3.1 0-4.1.1C4.2 2.2 2.2 4.2 2.1 7.9 2 8.9 2 9.3 2 12s0 3.1.1 4.1c.1 3.7 2.1 5.7 5.8 5.8 1 .1 1.4.1 4.1.1s3.1 0 4.1-.1c3.7-.1 5.7-2.1 5.8-5.8.1-1 .1-1.4.1-4.1s0-3.1-.1-4.1c-.1-3.7-2.1-5.7-5.8-5.8C15.1 2 14.7 2 12 2z"/></svg></a><a href="https://www.linkedin.com/in/michael-adeyemi-5896423b3/" target="_blank" rel="noopener me" aria-label="M_Cre8tive on LinkedIn"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.3c0-1.3 0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4z"/></svg></a></div>
    </div>
    <div class="footer-col">
      <div class="footer-title">Services</div>
      <a href="/services/web-design/">Web Design</a>
      <a href="/services/seo/">SEO</a>
      <a href="/services/paid-ads/">Paid Ads</a>
      <a href="/services/automation/">Automation</a>
      <a href="/services/social-media/">Social Media</a>
    </div>
    <div class="footer-col">
      <div class="footer-title">Company</div>
      <a href="/work/">Work</a>
      <a href="/pricing/">Pricing</a>
      <a href="/about/">About</a>
      <a href="/blog/">Blog</a>
    </div>
    <div class="footer-col">
      <div class="footer-title">Contact</div>
      <a href="mailto:michael@mcre8tive.com">michael@mcre8tive.com</a>
      <a href="https://wa.me/2348133344414">WhatsApp: +234 813 334 4414</a>
      <a href="#audit">Book a free call</a>
    </div>
  </div>
  <div class="wrap footer-bottom">
    <span>© <span id="year">2026</span> M_Cre8tive. All rights reserved.</span>
    <span><a href="/privacy/">Privacy</a> · <a href="/terms/">Terms</a></span>
  </div>
</footer>
<a class="wa-float" href="https://wa.me/2348133344414?text=Hi%20Michael%2C%20I%27m%20interested%20in%20your%20services" target="_blank" rel="noopener" aria-label="Chat on WhatsApp"><svg width="28" height="28" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4 5.2 5.2 0 0 0 3.2.7 2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg></a>
<script src="/assets/js/motion.js" defer></script>
<script>
  var t=document.querySelector('.menu-toggle'),n=document.getElementById('nav');
  t.addEventListener('click',function(){var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o);t.setAttribute('aria-label',o?'Close menu':'Open menu');});
  n.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){n.classList.remove('open');t.setAttribute('aria-expanded','false');});});
  document.getElementById('year').textContent=new Date().getFullYear();
</script>
</body>
</html>
'''

def crumbs(items):
    parts = ['<a href="/">Home</a>'] + [f'<a href="{u}">{e(n)}</a>' if u else e(n) for n, u in items]
    return '<nav class="crumbs" aria-label="Breadcrumb">' + " / ".join(parts) + "</nav>"

def crumb_schema(items):
    lst = [("Home", "/")] + items
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + (u or "")} for i, (n, u) in enumerate(lst)]}

def faq_html(faqs):
    return '<div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs) + "</div>"

def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def packages_html(pkgs, cta_href="#audit"):
    out = []
    for p in pkgs:
        feat = " featured" if p.get("featured") else ""
        badge = '<span class="badge">Most popular</span>' if p.get("featured") else ""
        unit = f' <small>{e(p["unit"])}</small>' if p.get("unit") else ""
        lis = "".join(f"<li>{e(x)}</li>" for x in p["items"])
        btn = "btn" if p.get("featured") else "btn btn-outline"
        out.append(f'''<div class="card pkg{feat}">{badge}
<div class="pkg-name">{e(p["name"])}</div>
<p class="pkg-desc">{e(p["desc"])}</p>
<div><div class="price-from">{e(p.get("from","Starting from"))}</div><div class="price">{e(p["price"])}{unit}</div></div>
<ul>{lis}</ul>
<a class="{btn}" href="{cta_href}">{e(p.get("cta","Get started"))}</a>
</div>''')
    n = len(pkgs)
    return f'<div class="grid g{n if n in (3,4) else 3} packages">' + "".join(out) + "</div>"

def write(path, content):
    full = os.path.join(ROOT, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(content)
    print("wrote", path)

def service_page(s):
    path = f"/services/{s['slug']}/"
    items = [("Services", "/services/"), (s["name"], path)]
    service_schema = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "description": s["meta"],
        "provider": {"@id": SITE + "/#org"}, "areaServed": "Worldwide",
        "offers": [{"@type": "Offer", "name": p["name"], "description": p["desc"]} for p in s["packages"]]}
    pains = "".join(f'<div class="pain"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in s["pains"])
    inc = "".join(f"<li>{e(x)}</li>" for x in s["included"])
    steps = "".join(f'<div class="card step"><div class="step-num">{i+1}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(s["process"]))
    related = "".join(f'<a class="chip" href="/services/{r["slug"]}/">{e(r["name"])}</a>' for r in SERVICES if r["slug"] != s["slug"])
    body = f'''<main id="main">
<section class="page-hero"><div class="wrap">
{crumbs(items)}
<div class="pill">{e(s["eyebrow"])}</div>
<h1>{s["h1"]}</h1>
<p class="hero-sub">{e(s["sub"])}</p>
<div class="hero-ctas"><a class="btn btn-lg" href="#audit">{e(s["cta"])}</a><a class="ghost" href="#packages">See packages →</a></div>
</div></section>

<section class="glance-wrap"><div class="wrap"><div class="glance"><h2>{e(s["glance_q"])}</h2><p>{e(s["glance_a"])}</p><a class="link-arrow" href="#packages">Compare packages →</a></div></div></section>

{SPRINT_BANNER if s["slug"] == "web-design" else ""}
<section class="section"><div class="wrap">
<h2 class="h2 center" style="margin-bottom:40px">{e(s["pains_title"])}</h2>
<div class="grid g3">{pains}</div>
</div></section>

<section class="section section-soft"><div class="wrap split">
<div><div class="eyebrow">What's included</div><h2 class="h2">{e(s["included_title"])}</h2><p class="lead">{e(s["included_lead"])}</p></div>
<ul class="checklist">{inc}</ul>
</div></section>

<section class="section"><div class="wrap">
<h2 class="h2 center" style="margin-bottom:48px">How it works</h2>
<div class="grid g{min(len(s["process"]),4)}">{steps}</div>
</div></section>

<section class="section section-soft" id="packages"><div class="wrap">
<div class="center" style="margin-bottom:48px"><div class="eyebrow">Packages</div><h2 class="h2">{e(s["packages_title"])}</h2></div>
{packages_html(s["packages"])}
<p class="price-note">{e(s.get("price_note","Prices in USD. Every project starts with a free call so you only pay for what you need."))}</p>
</div></section>

<section class="section"><div class="wrap">
<h2 class="h2 center" style="margin-bottom:40px">Frequently asked questions</h2>
{faq_html(s["faqs"])}
<p class="center" style="margin-top:48px;font-weight:600">Explore other services</p>
<div class="related">{related}</div>
</div></section>
{CTA.format(title=e(s["cta_title"]), text=e(s["cta_text"]), button="Send me my free audit", page=e(s["name"]))}
</main>
'''
    write(path, head(s["title"], s["meta"], path, [graph(service_schema), faq_schema(s["faqs"]), crumb_schema(items)]) + HEADER + body + FOOTER)

def overview_page():
    o = OVERVIEW; path = "/services/"; items = [("Services", path)]
    cards = "".join(f'''<a class="card" href="/services/{s["slug"]}/">
<div class="icon-box"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#0050D1" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{ICONS[s["icon"]]}"/></svg></div>
<h3>{e(s["name"])}</h3><p>{e(s["card"])}</p><div class="price-from">From <strong style="color:var(--ink)">{e(s["from_price"])}</strong></div><span class="more">Learn more →</span></a>''' for s in SERVICES)
    body = f'''<main id="main">
<section class="page-hero"><div class="wrap">
{crumbs(items)}
<h1>{o["h1"]}</h1>
<p class="hero-sub">{e(o["sub"])}</p>
<div class="hero-ctas"><a class="btn btn-lg" href="#audit">Get a Free Website Audit</a><a class="ghost" href="/pricing/">See pricing →</a></div>
</div></section>
<section class="section"><div class="wrap">
<div class="grid g3">{cards}
<div class="card card-dark"><h3>Want it all handled?</h3><p>Combine a new website with SEO or ads and save 10% on the monthly service for the first 3 months.</p><a class="btn" href="#audit">Talk to me</a></div>
</div></div></section>
<section class="section section-soft"><div class="wrap split">
<div><div class="eyebrow">How it fits together</div><h2 class="h2">Your website, traffic and follow-up, working as one system</h2></div>
<div><p class="lead">A website only pays off when the right people find it and act. That's why the services connect: the website is built to convert, SEO and ads bring in visitors who are ready to buy, and email and AI automation follow up with every lead so none go cold.</p>
<p class="lead">Most clients start with one service, usually a new website or SEO, then add ads or automation once the foundation is working. Every service is tracked with Google Analytics 4 and conversion tracking, so you can see which channel brings in enquiries and sales.</p>
<p class="lead">You work with one person, Michael Adeyemi, from the first call to the monthly report, and you keep ownership of every account we set up.</p></div>
</div></section>
<section class="section "><div class="wrap">
<h2 class="h2 center" style="margin-bottom:40px">Common questions</h2>
{faq_html(o["faqs"])}
</div></section>
{CTA.format(title="Not sure which service you need?", text="Get a free audit and I'll tell you exactly where the biggest wins are for your business.", button="Send me my free audit", page="Services")}
</main>
'''
    write(path, head(o["title"], o["meta"], path, [faq_schema(o["faqs"]), crumb_schema(items)]) + HEADER + body + FOOTER)

SPRINT_BANNER = '''<section class="glance-wrap"><div class="wrap"><div class="glance"><h2>December offer: the Client-Ready Website Sprint</h2><p>A done-for-you 5-page Squarespace website with email sign-up and a free welcome sequence, built in 7 days for $997 (normally $1,800). First draft by Day 4 or your email setup is free. 3 slots, until 31 December.</p><a class="link-arrow" href="/sprint/">See the Sprint →</a></div></div></section>
'''

def sprint_page():
    s = SPRINT; path = "/sprint/"; items = [("Client-Ready Website Sprint", path)]
    inc = "".join(f"<li>{e(x)}</li>" for x in s["included"])
    steps = "".join(f'<div class="card step"><div class="step-num">{i+1}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(s["steps"]))
    offer_schema = {"@context": "https://schema.org", "@type": "Service", "name": "Client-Ready Website Sprint", "description": s["meta"],
        "provider": {"@id": SITE + "/#org"}, "areaServed": "Worldwide",
        "offers": {"@type": "Offer", "price": "997", "priceCurrency": "USD", "priceValidUntil": "2026-12-31", "availability": "https://schema.org/LimitedAvailability", "url": SITE + path}}
    body = f'''<main id="main">
<section class="page-hero"><div class="wrap">
{crumbs(items)}
<div class="pill">{e(s["eyebrow"])}</div>
<h1>{s["h1"]}</h1>
<p class="hero-sub">{e(s["sub"])}</p>
<div class="hero-ctas"><a class="btn btn-lg" href="#audit">Book a Sprint slot</a><a class="ghost" href="#how">See how it works →</a></div>
</div></section>

<section class="glance-wrap"><div class="wrap"><div class="glance"><h2>{e(s["glance_q"])}</h2><p>{e(s["glance_a"])}</p></div></div></section>

<section class="section section-soft"><div class="wrap split">
<div><div class="eyebrow">What you get</div><h2 class="h2">$997 instead of $1,800</h2><p class="lead">Normal price $1,800. December price $997, or 2 instalments of $498.50. The price ends on 31 December and I only take 3 projects.</p></div>
<ul class="checklist">{inc}</ul>
</div></section>

<section class="section" id="how"><div class="wrap">
<h2 class="h2 center" style="margin-bottom:48px">How the 7 days work</h2>
<div class="grid g4">{steps}</div>
</div></section>

<section class="section section-soft"><div class="wrap">
<div class="glance"><h2>My promise</h2><p>Your first design draft arrives by Day 4, or your email setup is free. Design revisions are unlimited until you approve. <a href="/terms/">Full Sprint terms</a>.</p></div>
</div></section>

<section class="section"><div class="wrap">
<h2 class="h2 center" style="margin-bottom:40px">Sprint questions</h2>
{faq_html(s["faqs"])}
</div></section>
{CTA.format(title="Want one of the 3 slots?", text="Send your details and I'll confirm whether a slot is free, then send a written quote. The December price ends on 31 December.", button="Book my Sprint slot", page="Sprint")}
</main>
'''
    write(path, head(s["title"], s["meta"], path, [graph(offer_schema), faq_schema(s["faqs"]), crumb_schema(items)]) + HEADER + body + FOOTER)

def pricing_page():
    p = PRICING_PAGE; path = "/pricing/"; items = [("Pricing", path)]
    nav = "".join(f'<a class="chip" href="#{s["slug"]}">{e(s["name"])}</a>' for s in SERVICES)
    groups = "".join(f'''<div class="price-group" id="{s["slug"]}">
<div class="price-group-head"><h2>{e(s["name"])}</h2><a class="link-arrow" href="/services/{s["slug"]}/">Full details →</a></div>
{packages_html(s["packages"])}</div>''' for s in SERVICES)
    body = f'''<main id="main">
<section class="page-hero"><div class="wrap">
{crumbs(items)}
<h1>{p["h1"]}</h1>
<p class="hero-sub">{e(p["sub"])}</p>
<div class="related" style="justify-content:flex-start;margin-top:28px">{nav}</div>
</div></section>
{SPRINT_BANNER}
<section class="section section-soft"><div class="wrap">
{groups}
<p class="price-note">{e(p["note"])}</p>
</div></section>
<section class="section"><div class="wrap">
<h2 class="h2 center" style="margin-bottom:40px">Pricing questions</h2>
{faq_html(p["faqs"])}
</div></section>
{CTA.format(title="Not sure which package fits?", text="Book a free audit and I'll recommend the right package for your goals and budget. No pressure.", button="Get my free audit", page="Pricing")}
</main>
'''
    write(path, head(p["title"], p["meta"], path, [faq_schema(p["faqs"]), crumb_schema(items)]) + HEADER + body + FOOTER)

def work_page():
    path = "/work/"; items = [("Work", path)]
    rows = []
    for w in WORK:
        main = w["images"][0]
        thumbs = ""
        if len(w["images"]) > 1:
            thumbs = '<div class="thumbs">' + "".join(
                f'<a href="/assets/img/work/{i}.webp" target="_blank" rel="noopener"><img src="/assets/img/work/{i}-card.webp" alt="{e(w["name"])} website, view {n+2}" width="960" height="720" loading="lazy"></a>'
                for n, i in enumerate(w["images"][1:])) + "</div>"
        tags = f'<span class="tag">{e(w["industry"])}</span>' + (f'<span class="tag">{e(w["platform"])}</span>' if w["platform"] else "") + '<span class="tag">Web design</span>'
        feats = "".join(f"<li>{e(f)}</li>" for f in w["features"])
        rows.append(f'''<article class="project" id="{w["slug"]}">
<div class="project-media"><a href="/assets/img/work/{main}.webp" target="_blank" rel="noopener"><img src="/assets/img/work/{main}.webp" alt="{e(w["name"])} website design" loading="lazy"></a>{thumbs}</div>
<div><div class="tags">{tags}</div><h2>{e(w["name"])}</h2><p class="lead">{e(w["summary"])}</p><ul class="checklist">{feats}</ul></div>
</article>''')
    body = f'''<main id="main">
<section class="page-hero"><div class="wrap">
{crumbs(items)}
<h1>Websites designed to <span class="hl">win customers</span></h1>
<p class="hero-sub">A selection of recent website designs for real estate, healthcare and service businesses. Click any image to see it full size.</p>
<div class="hero-ctas"><a class="btn btn-lg" href="#audit">Start your project</a><a class="ghost" href="/pricing/">See pricing →</a></div>
</div></section>
<section><div class="wrap">{"".join(rows)}</div></section>
{CTA.format(title="Want a website like these?", text="Tell me about your business and get a free audit of your current site. You'll hear back within one business day.", button="Send me my free audit", page="Work")}
</main>
'''
    write(path, head("Portfolio | Website Design Work | M_Cre8tive", "Recent website designs by M_Cre8tive for real estate, healthcare and service businesses, including Squarespace builds.", path, [crumb_schema(items)]) + HEADER + body + FOOTER)

def legal_page(path, title, h1, sections, desc):
    items = [(h1, path)]
    secs = "".join(f"<h2>{e(t)}</h2>" + "".join(f"<p>{e(x)}</p>" for x in ps) for t, ps in sections)
    body = f'''<main id="main">
<section class="page-hero"><div class="wrap">{crumbs(items)}<h1>{e(h1)}</h1><p class="hero-sub">Last updated: {e(LEGAL_UPDATED)}</p></div></section>
<section class="section"><div class="wrap legal">{secs}</div></section>
</main>
'''
    write(path, head(title, desc, path, [crumb_schema(items)]) + HEADER + body + FOOTER)

def about_page():
    a = ABOUT; path = "/about/"; items = [("About", path)]
    story = "".join(f'<p class="lead">{e(x)}</p>' for x in a["story"])
    certs = "".join(f"<li>{e(c)}</li>" for c in a["certs"])
    profile = {"@type": "ProfilePage", "url": SITE + path, "mainEntity": {"@id": SITE + "/about/#michael"}}
    body = f'''<main id="main">
<section class="page-hero"><div class="wrap">{crumbs(items)}<div class="pill">About M_Cre8tive</div>
<h1>Hi, I'm <span class="hl">Michael Adeyemi</span></h1><p class="hero-sub">{e(a["intro"])}</p>
<div class="hero-ctas"><a class="btn btn-lg" href="#audit">Get a Free Website Audit</a><a class="ghost" href="https://wa.me/2348133344414" target="_blank" rel="noopener">Chat on WhatsApp →</a></div></div></section>
<section class="section"><div class="wrap split">
<div><img class="about-hero-img" src="/assets/img/michael-standing.webp" alt="Michael Adeyemi, founder of M_Cre8tive" width="1100" height="1375" loading="lazy"></div>
<div><div class="eyebrow">My story</div><h2 class="h2">One partner for your website and marketing</h2>{story}
<div class="gold-badge"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="9" r="6"/><path d="M8.5 13.5 7 22l5-3 5 3-1.5-8.5"/></svg> Squarespace Gold Partner</div>
<div class="facts"><div class="fact"><b>100+</b><span>websites built</span></div><div class="fact"><b>Top Rated Plus</b><span>on Upwork</span></div><div class="fact"><b>51 jobs</b><span>completed on Upwork</span></div><div class="fact"><b>93%</b><span>Job Success Score</span></div></div>
<p style="margin-top:20px"><a class="link-arrow" href="https://www.upwork.com/freelancers/~01d6bae614075f5ee3" target="_blank" rel="noopener">View my Upwork profile and reviews →</a></p></div>
</div></section>
<section class="section section-soft"><div class="wrap split">
<div><div class="eyebrow">Credentials</div><h2 class="h2">Squarespace Gold Partner, five certifications</h2><p class="lead">Michael is a Squarespace Gold Partner. These are the certifications listed on his Upwork profile.</p></div>
<ul class="cert-list">{certs}</ul>
</div></section>
<section class="section"><div class="wrap">
<h2 class="h2 center" style="margin-bottom:40px">Questions about working with me</h2>
{faq_html(a["faqs"])}
</div></section>
{CTA.format(title="Let's grow your business online", text="Get a free audit of your website, delivered as a personal video within 48 hours.", button="Send me my free audit", page="About")}
</main>
'''
    write(path, head(a["title"], a["meta"], path, [graph(profile), faq_schema(a["faqs"]), crumb_schema(items)]) + HEADER + body + FOOTER)

def post_card(p):
    return f'''<a class="post-card" href="/blog/{p["slug"]}/"><div class="post-cat">{e(p["category"])}</div><h3>{e(p["title"])}</h3><p>{e(p["summary"][:150].rsplit(" ",1)[0])}…</p><div class="meta">{e(p["read"])}</div></a>'''

def nice_date(d):
    import datetime
    return datetime.date.fromisoformat(d).strftime("%-d %B %Y")

def blog_pages():
    path = "/blog/"; items = [("Blog", path)]
    cards = "".join(post_card(p) for p in POSTS)
    blog_schema = {"@type": "Blog", "@id": SITE + "/blog/#blog", "url": SITE + path, "name": "M_Cre8tive Blog", "publisher": {"@id": SITE + "/#org"},
                   "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": SITE + f"/blog/{p['slug']}/", "datePublished": p["date"]} for p in POSTS]}
    body = f'''<main id="main">
<section class="page-hero"><div class="wrap">{crumbs(items)}<h1>Insights to <span class="hl">grow your business</span></h1>
<p class="hero-sub">Straight answers on website costs, platforms, SEO, ads and automation for small business owners.</p></div></section>
<section class="section"><div class="wrap"><div class="grid g3">{cards}</div></div></section>
{CTA.format(title="Want a second opinion on your website?", text="Get a free audit of your website, delivered as a personal video within 48 hours.", button="Send me my free audit", page="Blog")}
</main>
'''
    write(path, head("Blog | Web Design, SEO & Marketing Tips | M_Cre8tive", "Practical guides on website costs, Squarespace vs WordPress, local SEO, ads and automation for small business owners.", path, [graph(blog_schema), crumb_schema(items)]) + HEADER + body + FOOTER)
    for p in POSTS:
        url = f"/blog/{p['slug']}/"; items = [("Blog", "/blog/"), (p["title"], url)]
        img = og.make(p)
        art = {"@type": "BlogPosting", "@id": SITE + url + "#article", "headline": p["title"], "description": p["meta"], "url": SITE + url,
               "mainEntityOfPage": SITE + url, "datePublished": p["date"], "dateModified": p["date"], "image": SITE + img,
               "author": {"@id": SITE + "/about/#michael"}, "publisher": {"@id": SITE + "/#org"}, "articleSection": p["category"], "inLanguage": "en"}
        srcs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{e(n)}</a></li>' for n, u in p["sources"])
        rest = [o for o in POSTS if o["slug"] != p["slug"]]
        others = "".join(post_card(o) for o in ([o for o in rest if o["category"] == p["category"]] + [o for o in rest if o["category"] != p["category"]])[:3])
        body = f'''<main id="main">
<section class="page-hero"><div class="wrap">{crumbs(items)}<div class="pill">{e(p["category"])}</div><h1>{e(p["title"])}</h1>
<div class="post-meta"><span>By <a href="/about/">Michael Adeyemi</a></span><span>Updated {nice_date(p["date"])}</span><span>{e(p["read"])}</span></div></div></section>
<section class="section"><div class="wrap"><article class="article">
<div class="tldr"><strong>Quick answer</strong><p>{e(p["summary"])}</p></div>
{p["body"]}
<h2>Frequently asked questions</h2>
{faq_html(p["faqs"])}
<div class="author-box"><img src="/assets/img/michael-portrait.webp" alt="Michael Adeyemi" width="72" height="72" loading="lazy"><div><b>Michael Adeyemi</b><p>Web designer and digital marketer, Top Rated Plus on Upwork with 51 completed jobs and five Squarespace certifications. <a href="/about/">More about Michael</a></p></div></div>
<div class="sources"><h2>Sources</h2><ul>{srcs}</ul></div>
</article></div></section>
<section class="section section-soft"><div class="wrap"><h2 class="h2" style="margin-bottom:28px">Keep reading</h2><div class="grid g3">{others}</div></div></section>
{CTA.format(title="Get your free website audit", text="A personal video review of what is costing you leads and what to fix first, within 48 hours.", button="Send me my free audit", page=e(p["title"]))}
</main>
'''
        write(url, head(p["seo_title"], p["meta"], url, [graph(art), faq_schema(p["faqs"]), crumb_schema(items)], image=img) + HEADER + body + FOOTER)

def sitemap():
    latest = POSTS[0]["date"] if POSTS else "2026-12-07"
    urls = [(u, "2026-12-07") for u in ["/", "/about/", "/services/", "/pricing/", "/sprint/", "/work/"]] + [("/blog/", latest)] + [(f"/blog/{p['slug']}/", p["date"]) for p in POSTS] + [(u, "2026-12-07") for u in ["/privacy/", "/terms/"]] + [(f"/services/{s['slug']}/", "2026-12-07") for s in SERVICES]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
        "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(xml); print("wrote sitemap.xml")

def home_and_llms():
    import re
    f = os.path.join(ROOT, "index.html"); h = open(f).read()
    cards = "".join(post_card(p) for p in POSTS[:3])
    h2 = re.sub(r'(id="blog">.*?<div class="grid g3">)(?:<a class="post-card".*?</a>)+</div>', lambda m: m.group(1) + cards + "</div>", h, count=1, flags=re.S)
    open(f, "w").write(h2)
    f = os.path.join(ROOT, "llms.txt"); t = open(f).read()
    lines = "".join(f'- [{p["title"]}]({SITE}/blog/{p["slug"]}/): {p["summary"].split(". ")[0].rstrip(".")}.\n' for p in POSTS)
    t = re.sub(r'((?:- \[[^\]]+\]\(https://mcre8tive\.com/blog/[^)]+/\)[^\n]*\n)+)', lambda m: lines, t, count=1)
    open(f, "w").write(t); print("updated homepage blog cards and llms.txt")

if __name__ == "__main__":
    for s in SERVICES: service_page(s)
    overview_page(); pricing_page(); sprint_page(); work_page()
    about_page()
    blog_pages()
    legal_page("/privacy/", "Privacy Policy | M_Cre8tive", "Privacy Policy", PRIVACY, "How M_Cre8tive collects, uses and protects your personal information.")
    legal_page("/terms/", "Terms of Service | M_Cre8tive", "Terms of Service", TERMS, "Terms that apply to web design, SEO, ads and marketing services from M_Cre8tive.")
    sitemap()
    home_and_llms()
