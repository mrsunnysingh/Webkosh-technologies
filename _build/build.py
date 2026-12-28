#!/usr/bin/env python3
"""Static site generator for webkoshtechnologies.com.

Run from the repository root:  python3 _build/build.py
Writes every page as <folder>/index.html so URLs stay clean (no .html).
"""
import json
import os
import sys
from html import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icons import icon  # noqa: E402
import content as C  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = C.SITE
BUILD_DATE = C.BUILD_DATE
PUBLISHED_DATE = C.PUBLISHED_DATE
ASSET_V = C.ASSET_V
WA = C.WHATSAPP
WRITTEN = []  # (path, priority) for sitemap


def url(path):
    return SITE + path


def wa_link(text):
    from urllib.parse import quote
    return f"https://wa.me/{WA}?text={quote(text)}"


def esc(s):
    return escape(s, quote=True)


# ---------- shared JSON-LD ----------
ORG_ID = SITE + "/#organization"
WEBSITE_ID = SITE + "/#website"
FOUNDER_ID = SITE + "/#founder"


def org_node():
    return {
        "@type": ["ProfessionalService", "Organization"],
        "@id": ORG_ID,
        "name": "Webkosh Technologies",
        "alternateName": "Webkosh",
        "url": SITE + "/",
        "logo": {"@type": "ImageObject", "url": SITE + "/assets/logo.png", "width": 512, "height": 512},
        "image": SITE + "/assets/og-image.png",
        "email": C.EMAIL,
        "telephone": "+91-93959-71997",
        "description": C.ORG_DESC,
        "priceRange": "$199 / ₹5,000 onwards",
        "currenciesAccepted": "USD, INR, AED, GBP, EUR",
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Friday", "Saturday", "Sunday"],
            "opens": "10:00", "closes": "19:00"}],
        "address": {"@type": "PostalAddress", "addressRegion": "Assam", "addressCountry": "IN"},
        "areaServed": [
            {"@type": "Place", "name": "Worldwide"},
            "India", "United States", "United Kingdom", "United Arab Emirates",
            "Saudi Arabia", "Qatar", "Singapore", "Australia", "Canada", "Germany", "Europe"
        ],
        "founder": {"@id": FOUNDER_ID},
        "knowsAbout": [
            "Website development", "UI/UX design", "Figma web design", "Brand identity design",
            "Zoho One implementation", "Zoho CRM", "Zoho Books", "Zoho Desk", "Zoho Creator",
            "Zoho Flow", "Zoho Projects", "Zoho People", "Deluge scripting",
            "HubSpot CRM", "Custom CRM", "AI automation", "AI agents", "AI chatbots",
            "WhatsApp Business API", "International SEO", "Technical SEO", "Google Business Profile"
        ],
        "contactPoint": [{"@type": "ContactPoint", "contactType": "sales", "telephone": "+91-93959-71997",
                          "email": C.EMAIL,
                          "areaServed": ["IN", "US", "GB", "AE", "AU", "CA", "SG"],
                          "availableLanguage": ["English", "Hindi"]}],
        "sameAs": C.SOCIAL_URLS,
    }


def founder_node():
    return {"@type": "Person", "@id": FOUNDER_ID, "name": "Sanjay Kumar Singh", "jobTitle": "Founder",
            "worksFor": {"@id": ORG_ID}, "url": SITE + "/about/"}


def website_node():
    return {"@type": "WebSite", "@id": WEBSITE_ID, "url": SITE + "/", "name": "Webkosh Technologies",
            "inLanguage": "en", "publisher": {"@id": ORG_ID}}


def breadcrumb_node(crumbs):
    return {"@type": "BreadcrumbList", "@id": url(crumbs[-1][1]) + "#breadcrumb", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": url(p)} for i, (n, p) in enumerate(crumbs)]}


def faq_node(path, faqs):
    import re
    return {"@type": "FAQPage", "@id": url(path) + "#faq", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faqs]}


# ---------- layout pieces ----------
def logo_svg(size=34):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="#07070b"/>'
            '<path d="M12 20l9 24 11-18 11 18 9-24" fill="none" stroke="#ff6b35" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def header(active):
    def cls(key):
        return ' aria-current="page" class="on"' if key == active else ""

    svc_items = "".join(
        f'<a href="/services/{s["slug"]}/" class="dd-item">{icon(s["icon"], 18)}<span><b>{esc(s["name"])}</b><small>{esc(s["short"])}</small></span></a>'
        for s in C.SERVICES)
    ind_items = "".join(
        f'<a href="/industries/{s["slug"]}/" class="dd-item">{icon(s["icon"], 18)}<span><b>{esc(s["name"])}</b><small>{esc(s["short"])}</small></span></a>'
        for s in C.INDUSTRIES)
    mob = "".join(f'<a href="/services/{s["slug"]}/">{esc(s["name"])}</a>' for s in C.SERVICES)
    mob_ind = "".join(f'<a href="/industries/{s["slug"]}/">{esc(s["name"])}</a>' for s in C.INDUSTRIES)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
 <div class="wrap">
  <div class="nav">
   <a href="/" class="logo" aria-label="Webkosh Technologies home">{logo_svg()}<span class="logo-t">Webkosh<small>Technologies</small></span></a>
   <nav class="links" aria-label="Main">
    <div class="dd"><a href="/services/"{cls("services")}>Services {icon("chevron", 14)}</a><div class="dd-menu">{svc_items}<a href="/services/" class="dd-all">All services {icon("arrow", 14)}</a></div></div>
    <div class="dd"><a href="/industries/"{cls("industries")}>Industries {icon("chevron", 14)}</a><div class="dd-menu">{ind_items}<a href="/industries/" class="dd-all">All industries {icon("arrow", 14)}</a></div></div>
    <a href="/case-studies/"{cls("cases")}>Sample projects</a>
    <a href="/blog/"{cls("blog")}>Blog</a>
    <a href="/pricing/"{cls("pricing")}>Pricing</a>
    <a href="/about/"{cls("about")}>About</a>
   </nav>
   <a href="tel:+919395971997" class="nav-tel">+91 93959 71997</a>
   <a href="/contact/" class="btn btn-p nav-cta">Book a free call</a>
   <button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mobile" id="burger">{icon("menu", 26)}</button>
  </div>
  <div class="mobile" id="mobile">
   <p class="m-h">Services</p>{mob}
   <p class="m-h">Industries</p>{mob_ind}
   <p class="m-h">Company</p><a href="/case-studies/">Sample projects</a><a href="/blog/">Blog</a><a href="/pricing/">Pricing</a><a href="/about/">About</a><a href="/contact/">Contact</a>
   <a href="/contact/" class="btn btn-p" style="justify-content:center;margin-top:8px">Book a free call</a>
  </div>
 </div>
</header>'''


def footer():
    svc = "".join(f'<a href="/services/{s["slug"]}/">{esc(s["name"])}</a>' for s in C.SERVICES)
    ind = "".join(f'<a href="/industries/{s["slug"]}/">{esc(s["name"])}</a>' for s in C.INDUSTRIES)
    social = "".join(
        f'<a href="{u}" target="_blank" rel="noopener me" aria-label="{n}">{icon(ic, 18)}</a>'
        for n, u, ic in C.SOCIAL)
    return f'''<footer class="site-foot">
 <div class="wrap">
  <div class="foot-grid">
   <div>
    <a href="/" class="logo" aria-label="Webkosh Technologies home">{logo_svg(30)}<span class="logo-t">Webkosh<small>Technologies</small></span></a>
    <p class="foot-about">Websites, CRMs and WhatsApp + AI automation for businesses that run on enquiries. Based in Assam, India, working with clients across India and abroad.</p>
    <ul class="foot-contact">
     <li><a href="{wa_link("Hi Webkosh, I found you on your website.")}" target="_blank" rel="noopener">{icon("whatsapp", 18)}+91 93959 71997</a></li>
     <li><a href="mailto:{C.EMAIL}" data-mail-link>{icon("mail", 18)}<span data-mail-text>{C.EMAIL}</span></a></li>
     <li>{icon("clock", 18)}Fri–Wed, 10 AM – 7 PM IST (Thu closed)</li>
     <li>{icon("pin", 18)}Assam, India</li>
    </ul>
    <div class="social-ic">{social}</div>
   </div>
   <div class="foot-col"><h2>Services</h2>{svc}</div>
   <div class="foot-col"><h2>Industries</h2>{ind}</div>
   <div class="foot-col"><h2>Company</h2><a href="/about/">About</a><a href="/case-studies/">Sample projects</a><a href="/blog/">Blog</a><a href="/pricing/">Pricing</a><a href="/#demo">Live AI demo</a><a href="/website-development-assam/">Websites in Assam</a><a href="/contact/">Contact</a></div>
  </div>
  <div class="legal-bar">
   <span>© <span data-year>{BUILD_DATE[:4]}</span> Webkosh Technologies. All rights reserved.</span>
   <span><a href="/privacy-policy/">Privacy Policy</a> · <a href="/terms/">Terms of Service</a> · <a href="/sitemap.xml">Sitemap</a></span>
  </div>
 </div>
</footer>'''


def chat_shell(compact=False, title="Webkosh AI Assistant"):
    ph = "Type a message… (English / हिंदी / Hinglish)" if not compact else "Type a message…"
    return f'''<div class="chat-shell{' compact' if compact else ''}" data-chat-shell>
 <div class="chat-head">
  <div class="chat-agent">
   <div class="chat-avatar">{icon("bot", 18)}</div>
   <div><div class="chat-name">{title}</div><div class="chat-status"><span class="live-dot"></span><span data-status>Demo, replies instantly</span></div></div>
  </div>
  <div class="chat-tools">
   <div class="lang-sw" role="group" aria-label="Bot language"><button type="button" data-lang="en" class="act">EN</button><button type="button" data-lang="hi">हिंदी</button></div>
   <button type="button" class="ic-btn" data-reset aria-label="Restart chat" title="Restart chat">{icon("reset", 17)}</button>
   {'<button type="button" class="ic-btn" data-close aria-label="Close chat">' + icon("x", 18) + '</button>' if compact else ''}
  </div>
 </div>
 <div class="chat-log" aria-live="polite"></div>
 <div class="chat-chips"></div>
 <form class="chat-in" data-chat-form>
  <input type="text" placeholder="{ph}" aria-label="Message the assistant" autocomplete="off" maxlength="300" />
  <button type="submit" aria-label="Send">{icon("send", 18)}</button>
 </form>
</div>'''


def drawer():
    return f'''<button class="fab" id="chatFab" type="button" aria-expanded="false" aria-controls="chatDrawer">{icon("message", 20)}<span>Ask our assistant</span></button>
<nav class="action-bar" aria-label="Quick contact">
 <a href="tel:+919395971997">{icon("phone", 20)}Call</a>
 <a href="{wa_link("Hi Webkosh, I would like to discuss a project.")}" target="_blank" rel="noopener">{icon("whatsapp", 20)}WhatsApp</a>
 <a href="/contact/" class="main">Free call</a>
</nav>
<div class="drawer" id="chatDrawer" role="dialog" aria-label="Webkosh AI assistant">{chat_shell(compact=True, title="Webkosh AI Bot")}</div>'''


def cta_band(title="Want to talk about your business?", text="Tell us how customers reach you today and what goes wrong. The first call is free."):
    return f'''<section class="cta-sec">
 <div class="wrap">
  <div class="cta-band">
   <div><h2>{title}</h2><p>{text}</p></div>
   <div class="cta-row">
    <a href="/contact/" class="btn btn-p">Book a free call</a>
    <a href="{wa_link("Hi Webkosh, I would like to discuss a project.")}" target="_blank" rel="noopener" class="btn btn-g">{icon("whatsapp", 18)} Chat on WhatsApp</a>
   </div>
  </div>
 </div>
</section>'''


def breadcrumbs_html(crumbs):
    parts = []
    for i, (n, p) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            parts.append(f'<li aria-current="page">{esc(n)}</li>')
        else:
            parts.append(f'<li><a href="{p}">{esc(n)}</a></li>')
    return f'<nav class="breadcrumb" aria-label="Breadcrumb"><ol>{"".join(parts)}</ol></nav>'


def page(path, title, desc, body, crumbs=None, active="", graph=None, og_type="website",
         priority="0.7", home=False, robots="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1",
         in_sitemap=True, extra_head=""):
    canonical = url(path)
    nodes = [org_node(), founder_node(), website_node()]
    page_type = "WebPage"
    for n in graph or []:
        if n.get("@type") in ("AboutPage", "ContactPage", "CollectionPage"):
            page_type = None
    if page_type:
        wp = {"@type": "WebPage", "@id": canonical + "#webpage", "url": canonical, "name": title,
              "description": desc, "isPartOf": {"@id": WEBSITE_ID}, "about": {"@id": ORG_ID},
              "inLanguage": "en", "dateModified": BUILD_DATE,
              "primaryImageOfPage": {"@type": "ImageObject", "url": SITE + "/assets/og-image.png"}}
        if crumbs:
            wp["breadcrumb"] = {"@id": canonical + "#breadcrumb"}
        nodes.append(wp)
    if crumbs:
        nodes.append(breadcrumb_node(crumbs))
    nodes += graph or []
    ld = json.dumps({"@context": "https://schema.org", "@graph": nodes}, ensure_ascii=False, indent=1)
    crumb_html = breadcrumbs_html(crumbs) if crumbs and not home else ""
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}" />
<meta name="robots" content="{robots}" />
<link rel="canonical" href="{canonical}" />
<link rel="alternate" hreflang="en" href="{canonical}" />
<link rel="alternate" hreflang="x-default" href="{canonical}" />
<meta property="og:site_name" content="Webkosh Technologies" />
<meta property="og:locale" content="en_US" />
<meta property="og:locale:alternate" content="en_IN" />
<meta property="og:locale:alternate" content="en_GB" />
<meta property="og:locale:alternate" content="en_AE" />
<meta property="og:type" content="{og_type}" />
<meta property="og:title" content="{esc(title)}" />
<meta property="og:description" content="{esc(desc)}" />
<meta property="og:url" content="{canonical}" />
<meta property="og:image" content="{SITE}/assets/og-image.png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="Webkosh Technologies: websites, Zoho, CRM and WhatsApp automation" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:site" content="@webkoshtech" />
<meta name="twitter:title" content="{esc(title)}" />
<meta name="twitter:description" content="{esc(desc)}" />
<meta name="twitter:image" content="{SITE}/assets/og-image.png" />
<meta name="theme-color" content="#123d2f" />
<meta name="geo.region" content="IN-AS" />
<meta name="geo.placename" content="Assam, India" />
<link rel="icon" href="/favicon.svg" type="image/svg+xml" />
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<link rel="manifest" href="/site.webmanifest" />
<link rel="preload" href="/assets/fonts/anek-latin.woff2" as="font" type="font/woff2" crossorigin />
<link rel="stylesheet" href="/assets/styles.css?v={ASSET_V}" />
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
dataLayer.push({{'gtm.start': Date.now(), event: 'gtm.js'}});
addEventListener('load', function () {{
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtm.js?id=GTM-WVT2ZNS7';
  document.head.appendChild(s);
}});
</script>
{extra_head}<script type="application/ld+json">
{ld}
</script>
</head>
<body>
{header(active)}
<main id="main">
{crumb_html and '<div class="wrap crumb-wrap">' + crumb_html + '</div>'}
{body}
</main>
{footer()}
{drawer()}
<script src="/assets/app.js?v={ASSET_V}" defer></script>
</body>
</html>
'''
    html = html.replace('.</h2>', '</h2>')
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    if path.endswith(".html"):
        out = os.path.join(ROOT, path.strip("/"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    if in_sitemap:
        WRITTEN.append((path, priority))


# ---------- reusable blocks ----------
def faq_html(faqs, heading="Frequently asked questions"):
    items = "".join(f'<details><summary>{esc(q)}</summary><div class="ans">{a}</div></details>' for q, a in faqs)
    return f'''<section id="faq">
 <div class="wrap faq-split">
  <div class="head"><h2>{heading}</h2></div>
  <div class="faq">{items}</div>
 </div>
</section>'''


def tags(lst):
    return '<div class="tags">' + "".join(f"<i>{esc(t)}</i>" for t in lst) + "</div>"


def post_card(p):
    return f'''<a href="/blog/{p["slug"]}/" class="post-card">
 <h3>{esc(p["title"])}</h3>
 <p>{esc(p["excerpt"])}</p>
 <span class="post-meta">{esc(p["category"])}, {p["read"]} min read</span>
</a>'''


def case_card(c):
    metrics = "".join(f'<li><b>{esc(v)}</b> {esc(l)}</li>' for v, l in c["targets"][:3])
    return f'''<a href="/case-studies/{c["slug"]}/" class="case-card">
 <span class="post-meta">{esc(c["industry"])}, sample project</span>
 <h3>{esc(c["title"])}</h3>
 <p>{esc(c["summary"])}</p>
 <ul class="case-metrics">{metrics}</ul>
</a>'''


def chat_mock(lines, label):
    out = []
    for who, text in lines:
        if who == "u":
            out.append(f'<div class="mk mk-u">{text}</div>')
        else:
            out.append(f'<div class="mk mk-b">{text}<small>{icon("checks", 14)} Delivered</small></div>')
    return f'''<div class="phone-mock" aria-label="{esc(label)}">
 <div class="pm-head">{icon("whatsapp", 18)}<span>{esc(label)}</span></div>
 <div class="pm-body">{"".join(out)}</div>
</div>'''


def related_posts(slugs, heading="Related reading"):
    ps = [p for p in C.POSTS if p["slug"] in slugs]
    if not ps:
        return ""
    return f'''<section class="tight">
 <div class="wrap">
  <div class="head"><h2>{heading}</h2></div>
  <div class="grid-3">{"".join(post_card(p) for p in ps[:3])}</div>
 </div>
</section>'''


def contact_form(fid="form", source="Website"):
    opts = "".join(f"<option>{esc(o)}</option>" for o in C.FORM_SERVICES)
    return f'''<form class="lead-form" id="{fid}" data-lead-form data-source="{esc(source)}" novalidate>
 <div class="hp" aria-hidden="true"><label>Leave this empty<input type="text" name="_honey" tabindex="-1" autocomplete="off" /></label></div>
 <div class="row">
  <label class="fld"><span>Your name *</span><input name="name" autocomplete="name" required maxlength="80" /></label>
  <label class="fld"><span>Business name</span><input name="company" autocomplete="organization" maxlength="100" /></label>
 </div>
 <div class="row">
  <label class="fld"><span>Email</span><input name="email" type="email" autocomplete="email" inputmode="email" maxlength="120" /></label>
  <label class="fld"><span>Phone / WhatsApp *</span><input name="phone" type="tel" autocomplete="tel" inputmode="tel" maxlength="20" placeholder="+91 98765 43210" /></label>
 </div>
 <label class="fld"><span>What do you need?</span><select name="service">{opts}</select></label>
 <label class="fld"><span>Tell us about your business</span><textarea name="msg" maxlength="2000" placeholder="What does your business do, and what would you like to fix?"></textarea></label>
 <p class="consent">We use these details only to reply to your enquiry, by WhatsApp, phone or email. See our <a href="/privacy-policy/">privacy policy</a>.</p>
 <div class="form-actions">
  <button class="btn btn-p" type="submit">Send enquiry</button>
  <a href="{wa_link("Hi Webkosh, I would like to discuss a project.")}" target="_blank" rel="noopener" class="btn btn-wa">{icon("whatsapp", 18)} Chat on WhatsApp</a>
 </div>
 <p class="fmsg" role="status" aria-live="polite"></p>
</form>'''


# ---------- page builders ----------
def build_home():
    C.build_home(globals())


def build_all():
    for name in ["build_home", "build_about", "build_contact", "build_pricing", "build_assam", "build_services", "build_industries",
                 "build_cases", "build_blog", "build_legal", "build_404"]:
        getattr(C, name)(globals())
    C.build_meta_files(globals())


if __name__ == "__main__":
    build_all()
    print(f"Built {len(WRITTEN)} pages")
