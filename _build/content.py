# Site constants and page builders
import json
import os
import shutil
from html import escape

from data_services import SERVICES, INDUSTRIES
from data_cases import CASES
from data_posts import POSTS
from icons import icon

SITE = "https://www.webkoshtechnologies.com"
BUILD_DATE = "2026-12-20"
PUBLISHED_DATE = "2026-12-09"
ASSET_V = "20261210"
WHATSAPP = "919395971997"
EMAIL = "info@webkoshtechnologies.com"
ORG_DESC = ("Full-service tech & design studio in Assam, India with specialist teams for UI/UX & web design, "
            "website development, Zoho One & all Zoho apps implementation, HubSpot/custom CRMs, official WhatsApp "
            "Business API workflows and bilingual (English + Hindi) AI automation for clients worldwide.")
SOCIAL = [
    ("LinkedIn", "https://www.linkedin.com/company/webkoshtechnologies", "linkedin"),
    ("Instagram", "https://www.instagram.com/webkoshtech/", "instagram"),
    ("Facebook", "https://www.facebook.com/webkoshtech", "facebook"),
    ("X (Twitter)", "https://x.com/webkoshtech", "xlogo"),
]
SOCIAL_URLS = [u for _, u, _ in SOCIAL]
FORM_SERVICES = ["Website Development", "UI/UX & Brand Design", "Zoho One / All Zoho Apps",
                 "AI Automation / AI Chatbot", "WhatsApp Business API", "CRM Setup (HubSpot / Custom)",
                 "SEO & Global Search Presence", "Website + CRM + WhatsApp (Growth)", "Not sure yet"]
PLANS = [
    ("Launch", "For businesses getting online properly", "₹14,999", "$349",
     ["Modern 5–7 page website", "Mobile-first, fast loading", "WhatsApp button & enquiry form", "Google Business Profile setup",
      "Basic SEO setup", "1 month free support"], "Start with Launch", False),
    ("Growth", "Website + CRM + automation", "₹39,999", "$899",
     ["Everything in Launch", "CRM with your sales pipeline", "Website leads go straight into the CRM",
      "WhatsApp & email auto follow-ups", "Simple AI chatbot for common questions", "Training session for your team",
      "2 months free support"], "Choose Growth", True),
    ("AI Custom", "AI agents built around your workflow", "₹74,999", "$1,799",
     ["Custom AI agent or workflow", "Trained on your documents & FAQs", "Connected to the tools you already use",
      "English + Hindi support", "Dashboard & reports", "Priority support"], "Discuss your idea", False),
]
HOME_FAQS = [
    ("How long does a website take?", "A normal business website takes about 7 to 14 working days once we have your content (text, photos, logo). Bigger projects get their own timeline in the proposal."),
    ("What does “AI automation” actually mean for my business?", "It means letting software handle the repetitive work: answering the same customer questions, sorting new leads, sending reminders, reading documents and updating records. Your team gets that time back for the work only people can do."),
    ("Will my website show up on Google?", "We set up everything Google needs to find and understand your site, plus your Google Business Profile. Ranking takes time, usually a few months, and depends on how competitive your field is. Anyone who promises the first position on day one is not being honest with you."),
    ("Do I need to know anything technical?", "No. We handle the technical side, explain things in plain language and train your team on whatever we set up."),
    ("How do payments work?", "Usually 50% to start, 40% when you approve the work and 10% at launch. International clients can pay by bank transfer or an international payment platform."),
    ("Do you work with clients outside India?", "Yes. We work over video calls, email and WhatsApp, and quote in USD for international clients."),
    ("Who owns the website and data?", "You do. Once the final payment is made, the website, domain and all your data belong to you."),
]

SVC = {s["slug"]: s for s in SERVICES}
IND = {s["slug"]: s for s in INDUSTRIES}
CASE = {c["slug"]: c for c in CASES}
POST = {p["slug"]: p for p in POSTS}


def esc(s):
    return escape(s, quote=True)


def plans_html(g):
    out = []
    for name, for_, inr, usd, items, cta, hot in PLANS:
        lis = "".join(f"<li>{esc(i)}</li>" for i in items)
        btn = "btn-p" if hot else "btn-g"
        out.append(f'''<div class="plan{' hot' if hot else ''} rv"><h3>{name}</h3><p class="for">{for_}</p>
 <div class="price" data-inr="{inr}" data-usd="{usd}">{inr}<small> onwards</small></div>
 <ul>{lis}</ul><a href="/contact/?plan={name.replace(' ', '%20')}" class="btn {btn}">{cta}</a></div>''')
    return f'''<section id="pricing">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">Pricing</span><h2>Starting prices, <span class="grad">in writing.</span></h2><p>These are starting points. After a short call, we send a fixed quote for exactly what you need.</p></div>
  <div class="toggle rv" role="group" aria-label="Currency"><button type="button" class="act" data-cur="inr" aria-pressed="true">₹ INR</button><button type="button" data-cur="usd" aria-pressed="false">$ USD</button></div>
  <div class="plans">{"".join(out)}</div>
  <p class="note rv">Monthly care plans available. Outside costs like domain, hosting, paid APIs and WhatsApp message charges are billed at actual cost, and we tell you about them before you pay anything.</p>
 </div>
</section>'''


def svc_cards(g, big_first=True):
    out = []
    for i, s in enumerate(SERVICES):
        big = " big" if (i == 0 and big_first) else ""
        out.append(f'''<a href="/services/{s["slug"]}/" class="card{big} rv"><span class="num">0{i + 1}</span>
 <div class="icon">{icon(s["icon"], 24)}</div><h3>{esc(s["name"])}</h3><p>{esc(s["lead"])}</p>
 {g["tags"](s["stack"][:5])}<span class="read-more">Explore {esc(s["name"])} {icon("arrow", 16)}</span></a>''')
    out.append(f'''<a href="/contact/" class="card rv"><span class="num">0{len(SERVICES) + 1}</span>
 <div class="icon">{icon("wrench", 24)}</div><h3>Care &amp; Maintenance</h3><p>Updates, backups, security checks and small edits every month. You send us a message, we fix it.</p>
 {g["tags"](["AMC plans", "Priority support", "Backups"])}<span class="read-more">Ask about care plans {icon("arrow", 16)}</span></a>''')
    return "".join(out)


def ind_tiles():
    tiles = "".join(
        f'<a href="/industries/{s["slug"]}/" class="ind-t">{icon(s["icon"], 22)}<b>{esc(s["name"])}</b><span>{esc(s["short"])}</span><small>View solution {icon("arrow", 14)}</small></a>'
        for s in INDUSTRIES)
    more = [("utensils", "Restaurants & Cafés", "Digital menus, table orders, review automation"),
            ("cart", "D2C & E-commerce", "Online stores, COD confirmation, cart recovery"),
            ("school", "Schools", "Admission portals, parent WhatsApp updates"),
            ("factory", "Manufacturers & Traders", "Product catalogues, dealer & B2B enquiry CRM")]
    tiles += "".join(f'<div class="ind-t muted">{icon(ic, 22)}<b>{esc(n)}</b><span>{esc(t)}</span></div>' for ic, n, t in more)
    return f'<div class="ind rv">{tiles}</div>'


# ---------- HOME ----------
def build_home(g):
    flow = [("globe", "Someone enquires", "A visitor fills your website form at 11:40 PM"),
            ("bot", "AI reads it", "Understands what they need and marks how serious the lead is"),
            ("database", "CRM updated", "Contact saved, follow-up task set for your team"),
            ("whatsapp", "WhatsApp reply", "The customer gets a personal reply in under a minute")]
    flow_html = "".join(f'<div class="node"><div class="ic">{icon(i, 18)}</div><h3>{t}</h3><p>{p}</p></div>' for i, t, p in flow)
    tools = ["Zoho One", "Zoho CRM", "Zoho Books", "Zoho Creator", "Zoho Desk", "Zoho Flow", "Figma",
             "Next.js", "WordPress", "Shopify", "OpenAI", "Claude", "Gemini", "n8n", "HubSpot",
             "WhatsApp Business API", "Supabase"]
    track = "".join(f"<span>{t}</span>" for t in tools) * 2
    steps = [("Discover", "A free 30-minute call across your timezone. We map your design, website, Zoho/CRM and automation goals."),
             ("Plan", "You get a written proposal: deliverables, timeline and a fixed quote in USD, INR, AED, GBP or EUR."),
             ("Build", "Our design, web, Zoho and AI teams build in weekly sprints with staging previews so you review early."),
             ("Launch & support", "We go live, train your staff on a short call and stay reachable after. Monthly care plans are optional.")]
    steps_html = "".join(f'<div class="step rv"><h3>{t}</h3><p>{p}</p></div>' for t, p in steps)
    why = [("users", "Dedicated teams, direct founder contact", "Specialist teams for UI/UX design, web engineering, Zoho all-apps and AI — with direct founder accountability."),
           ("file", "Fixed price, written down", "Scope and quote in USD, INR, AED, GBP or EUR agreed before work starts. No surprise bills halfway through."),
           ("shield", "Honest tool advice", "If a simple Zoho or off-the-shelf setup solves your problem, we recommend that instead of an expensive custom build."),
           ("globe", "Global delivery from India", "Serving clients in India, UAE, Saudi Arabia, UK, Europe, US, Canada, Singapore & Australia (Mon–Sat, 10 AM – 7 PM IST).")]
    why_html = "".join(f'<div class="rv">{icon(i, 20)}<div><h3>{t}</h3><p>{p}</p></div></div>' for i, t, p in why)
    faq_items = "".join(f'<details><summary>{esc(q)}</summary><div class="ans"><p>{a}</p></div></details>' for q, a in HOME_FAQS)
    body = f'''<section class="hero">
 <div class="wrap">
  <span class="pill rv"><b>{icon("sparkles", 13)} GLOBAL TECH &amp; DESIGN TEAMS</b> Design · Websites · Zoho All Apps · AI Automation</span>
  <h1 class="rv">Design, Web, Zoho &amp; <span class="grad rot" id="rot">AI automations</span><br/>built for global growth.</h1>
  <p class="lead rv">Webkosh Technologies has dedicated specialist teams for UI/UX design, high-speed websites, Zoho One (all Zoho apps), CRMs and WhatsApp + AI automation. Headquartered in Assam, India — delivering for clients across India, UAE, UK, US, Europe, Singapore and Australia.</p>
  <div class="cta-row rv">
   <a href="/contact/" class="btn btn-p">Get a free strategy call {icon("arrow", 18)}</a>
   <a href="{g["wa_link"]("Hi Webkosh, I would like to discuss a project.")}" target="_blank" rel="noopener" class="btn btn-wa">{icon("whatsapp", 18)} Chat on WhatsApp</a>
   <a href="#demo" class="btn btn-g">{icon("bot", 18)} Try the live AI bot</a>
  </div>
  <ul class="trust rv"><li>{icon("check", 16)} Design, Web, Zoho &amp; AI teams</li><li>{icon("check", 16)} All Zoho One apps</li><li>{icon("check", 16)} Serving clients worldwide</li><li>{icon("check", 16)} Fixed written quotes</li></ul>
  <div class="flow rv" id="flow">{flow_html}</div>
 </div>
</section>

<div class="marquee" aria-hidden="true"><div class="track">{track}</div></div>

<section id="services">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">What we do</span><h2>Design, Website, Zoho &amp; AI. <span class="grad">Specialist teams, one roof.</span></h2><p>Whether you need a high-converting Figma website, the full Zoho One suite (CRM, Books, Desk, Creator, Flow), or 24/7 WhatsApp + AI automation — our teams build and connect everything under one roof.</p></div>
  <div class="svc">{svc_cards(g)}</div>
 </div>
</section>

<section id="work" class="tight">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">Case studies</span><h2>What we build: <span class="grad">before vs. after.</span></h2><p>Sample projects showing how a website + CRM + WhatsApp stack replaces manual spreadsheet chasing — the problem, what we build and the targets each system is designed to hit.</p></div>
  <div class="grid-2">{"".join(g["case_card"](c) for c in CASES)}</div>
  <div class="center rv"><a href="/case-studies/" class="btn btn-g">View all case studies {icon("arrow", 18)}</a></div>
 </div>
</section>

<section id="demo" class="tight">
 <div class="wrap">
  <div class="live-box rv">
   <div>
    <span class="eyebrow">Try it yourself</span>
    <h2 class="live-h">Test our <span class="grad">English + Hindi</span> WhatsApp AI assistant.</h2>
    <p class="muted">This is how an AI assistant handles enquiries on your WhatsApp number or website at 11 PM. Ask about pricing, pick an industry flow, type in Hinglish — or ask it for a quote and watch it qualify you as a lead.</p>
    <ul class="checklist">
     <li>Understands English, हिंदी and Hinglish</li>
     <li>Answers from your prices, timings and policies</li>
     <li>Qualifies the lead, then hands over on WhatsApp with a summary</li>
     <li>Works on your website, WhatsApp and Instagram</li>
    </ul>
    <a href="{g["wa_link"]("Hi Webkosh, I tried your live demo and want something similar for my business.")}" target="_blank" rel="noopener" class="btn btn-p">{icon("whatsapp", 18)} Get this bot for your business</a>
   </div>
   {g["chat_shell"]()}
  </div>
 </div>
</section>

<section id="industries" class="tight">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">Who we work with</span><h2>Setups built around <span class="grad">your industry.</span></h2><p>Every business handles enquiries differently. Explore dedicated workflows for the industries we build for most often, or message us for a custom setup.</p></div>
  {ind_tiles()}
 </div>
</section>

<section id="process">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">How we work</span><h2>Four steps. <span class="grad">No jargon.</span></h2><p>You will always know what is being built, when it goes live and what it costs.</p></div>
  <div class="steps">{steps_html}</div>
 </div>
</section>

{plans_html(g)}

<section id="blog" class="tight">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">From the blog</span><h2>Practical guides for <span class="grad">growing businesses.</span></h2><p>Plain-language playbooks on WhatsApp automation, CRMs, local SEO and turning late-night enquiries into booked calls.</p></div>
  <div class="grid-3">{"".join(g["post_card"](p) for p in POSTS[:3])}</div>
  <div class="center rv"><a href="/blog/" class="btn btn-g">Read all articles {icon("arrow", 18)}</a></div>
 </div>
</section>

<section id="about">
 <div class="wrap">
  <div class="why">
   <div class="rv">
    <span class="eyebrow">Why Webkosh</span>
    <p class="big-quote">In Hindi, “kosh” means <em>treasury</em>. We want every system we build to keep paying you back, <em>long after our invoice is paid.</em></p>
    <a href="/about/" class="btn btn-g" style="margin-top:26px">About Webkosh {icon("arrow", 18)}</a>
   </div>
   <div class="why-list">{why_html}</div>
  </div>
 </div>
</section>

<section id="faq" class="tight">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">FAQ</span><h2>Questions people usually ask us.</h2></div>
  <div class="faq rv">{faq_items}</div>
 </div>
</section>

<section id="contact" class="tight">
 <div class="wrap">
  <div class="contact rv">
   <div>
    <span class="eyebrow">Let's talk</span>
    <h2>What's eating up your team's time?</h2>
    <p class="muted">Tell us a little about your business. We reply within 24 hours with a few practical ideas. It's free, and there's no pressure to sign up.</p>
    {contact_info(g)}
   </div>
   {g["contact_form"]("form", "Homepage")}
  </div>
 </div>
</section>'''
    faq = g["faq_node"]("/", HOME_FAQS)
    g["page"]("/", "Webkosh Technologies | Websites, UI/UX Design, Zoho All Apps & AI Automation Worldwide",
              "Webkosh Technologies builds fast websites, Figma UI/UX designs, Zoho One (all Zoho apps), CRMs and WhatsApp + AI automations for businesses in India, UAE, UK, US & worldwide.",
              body, crumbs=None, graph=[faq], priority="1.0", home=True)


def contact_info(g):
    return f'''<div class="cinfo">
 <a href="{g["wa_link"]("Hi Webkosh, I would like to discuss a project.")}" target="_blank" rel="noopener"><span>{icon("whatsapp", 20)}</span><div>WhatsApp<small>+91 93959 71997</small></div></a>
 <a href="tel:+919395971997"><span>{icon("phone", 20)}</span><div>Call<small>+91 93959 71997</small></div></a>
 <a data-mail-link href="mailto:{EMAIL}"><span>{icon("mail", 20)}</span><div>Email<small data-mail-text>{EMAIL}</small></div></a>
 <div class="citem"><span>{icon("clock", 20)}</span><div>Working hours<small>Mon – Sat, 10:00 AM – 7:00 PM IST</small></div></div>
 <div class="citem"><span>{icon("pin", 20)}</span><div>Location<small>Assam, India · serving Northeast India, pan-India, UAE, UK, US &amp; Europe</small></div></div>
</div>
<div class="social-ic">{"".join(f'<a href="{u}" target="_blank" rel="noopener me" aria-label="{n}">{icon(ic, 18)}</a>' for n, u, ic in SOCIAL)}</div>'''


def hero(eyebrow, h1, lead, ctas=""):
    return f'''<section class="page-hero">
 <div class="wrap">
  <span class="eyebrow">{eyebrow}</span>
  <h1>{h1}</h1>
  <p class="lead">{lead}</p>
  {ctas}
 </div>
</section>'''


# ---------- ABOUT ----------
def build_about(g):
    teams = [("palette", "UI/UX & Brand Design Team", "Crafts Figma interfaces, high-converting landing pages, SaaS dashboards, brand identities and marketing creatives."),
             ("monitor", "Website & App Engineering Team", "Builds fast, responsive Next.js, WordPress, Shopify and custom full-stack web applications engineered for Google speed."),
             ("grid", "Zoho All-Apps & CRM Team", "Implements Zoho One, Zoho CRM, Books, Desk, Creator, Projects, People, Flow and Deluge alongside HubSpot and custom CRMs."),
             ("bot", "AI & WhatsApp Automation Team", "Deploys English/Hindi AI assistants, official WhatsApp Business API flows, n8n/Make pipelines and document automation.")]
    team_cards = "".join(f'<div class="card rv"><div class="icon">{icon(i, 22)}</div><h3>{t}</h3><p>{p}</p></div>' for i, t, p in teams)
    stack = ["Zoho One", "Zoho CRM", "Zoho Books", "Zoho Creator", "Zoho Desk", "Zoho Flow", "Figma", "OpenAI", "Claude",
             "Gemini", "n8n", "Make", "Zapier", "HubSpot", "WhatsApp Cloud API", "Supabase", "Next.js", "WordPress",
             "Shopify", "Cloudflare", "Google Workspace"]
    body = hero("About us", 'Specialist teams building <span class="grad">systems that keep paying back.</span>',
                "Webkosh Technologies is a tech &amp; design studio headquartered in Assam, India, serving clients worldwide. Our dedicated design, web, Zoho all-apps and AI teams help businesses across India, UAE, UK, US, Europe, Singapore and Australia launch faster and never lose an enquiry.") + f'''
<section class="tight">
 <div class="wrap">
  <div class="split">
   <div class="article rv">
    <h2>Why we started Webkosh</h2>
    <p>Across India and international markets, we kept seeing the same problem: ambitious businesses with real demand losing customers because their website looked outdated, their Zoho or CRM tools were half-configured, and enquiries arrived at night with nobody replying until the next afternoon.</p>
    <p>So we assembled specialist teams under one roof: UI/UX &amp; brand designers, full-stack web engineers, Zoho One &amp; CRM specialists, and AI + WhatsApp automation builders — working together so design, software, finance and customer replies move as one system.</p>
    <p>In Hindi, “kosh” means <em>treasury</em>. We want every system we build to keep paying you back long after our invoice is paid.</p>
   </div>
   <div class="facts rv">
    <div><b>Worldwide</b><span>India, UAE, UK, US, EU &amp; APAC</span></div>
    <div><b>4 Teams</b><span>Design, Web, Zoho &amp; AI</span></div>
    <div><b>Zoho One</b><span>All Zoho apps connected</span></div>
    <div><b>100%</b><span>Your ownership of site &amp; data</span></div>
   </div>
  </div>
 </div>
</section>

<section class="tight">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">Our teams</span><h2>Dedicated specialists for every part of your build.</h2></div>
  <div class="grid-2">{team_cards}</div>
 </div>
</section>

<section class="tight">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">The founder</span><h2>Run by someone who listens before he sells.</h2></div>
  <div class="member rv"><div class="avatar">SK</div><div><h3>Sanjay Kumar Singh</h3><div class="role">Founder · Webkosh Technologies</div><p>Sanjay started Webkosh after years of working with customers and running business relationships. He leads client meetings and partnerships, and makes sure what we promise on a call actually gets delivered. You speak to him directly — not to a sales team.</p>
  <div class="social-ic"><a href="https://www.linkedin.com/company/webkoshtechnologies" target="_blank" rel="noopener" aria-label="LinkedIn">{icon("linkedin", 18)}</a><a href="{g["wa_link"]("Hi Sanjay, I would like to discuss a project.")}" target="_blank" rel="noopener" aria-label="WhatsApp">{icon("whatsapp", 18)}</a></div></div></div>
 </div>
</section>

<section class="tight">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">Tools we use</span><h2>Proven platforms, chosen for your needs.</h2><p>We are tool-agnostic: we pick what fits your budget and team, and we make sure you own the accounts.</p></div>
  <div class="rv">{g["tags"](stack)}</div>
 </div>
</section>
''' + g["cta_band"]()
    about = {"@type": "AboutPage", "@id": g["url"]("/about/") + "#webpage", "url": g["url"]("/about/"),
             "name": "About Webkosh Technologies", "isPartOf": {"@id": g["WEBSITE_ID"]}, "about": {"@id": g["ORG_ID"]},
             "mainEntity": {"@id": g["ORG_ID"]}, "breadcrumb": {"@id": g["url"]("/about/") + "#breadcrumb"}}
    g["page"]("/about/", "About Webkosh Technologies — Design, Web, Zoho & AI Teams Worldwide",
              "Meet Webkosh Technologies: dedicated UI/UX design, website development, Zoho One (all apps), CRM and AI automation teams serving clients in India and worldwide.",
              body, crumbs=[("Home", "/"), ("About", "/about/")], active="about", graph=[about], priority="0.7")


# ---------- CONTACT ----------
def build_contact(g):
    faqs = [("How quickly will you reply?", "Within 24 hours on working days, usually much sooner. WhatsApp is the fastest way to reach us."),
            ("Is the first call really free?", "Yes. The 30-minute discovery call is free and there is no obligation to sign up."),
            ("What should I prepare for the call?", "Just tell us where your enquiries come from today, who replies to them and what you would like to fix. Screenshots of your current website or forms help.")]
    body = hero("Contact", 'Let\'s fix how your business <span class="grad">handles enquiries.</span>',
                "Tell us a little about your business. We reply within 24 hours with practical ideas — free, with no pressure to sign up.") + f'''
<section class="tight" style="padding-top:0">
 <div class="wrap">
  <div class="contact rv">
   <div>
    <h2 class="h-sm">Reach us directly</h2>
    <p class="muted">WhatsApp is the fastest. Prefer a call? Pick a time on WhatsApp and we will call you back.</p>
    {contact_info(g)}
   </div>
   {g["contact_form"]("form", "Contact page")}
  </div>
 </div>
</section>
{g["faq_html"]([(q, f"<p>{a}</p>") for q, a in faqs], "Before you get in touch")}'''
    cp = {"@type": "ContactPage", "@id": g["url"]("/contact/") + "#webpage", "url": g["url"]("/contact/"),
          "name": "Contact Webkosh Technologies", "isPartOf": {"@id": g["WEBSITE_ID"]}, "about": {"@id": g["ORG_ID"]},
          "breadcrumb": {"@id": g["url"]("/contact/") + "#breadcrumb"}}
    g["page"]("/contact/", "Contact Webkosh Technologies — Book a Free Call",
              "Contact Webkosh Technologies on WhatsApp (+91 93959 71997), email or the enquiry form. Free 30-minute call for websites, CRM, WhatsApp API and AI automation.",
              body, crumbs=[("Home", "/"), ("Contact", "/contact/")], active="contact",
              graph=[cp, g["faq_node"]("/contact/", faqs)], priority="0.8")


# ---------- SERVICES ----------
def build_services(g):
    body = hero("Services", 'Design, Websites, Zoho &amp; AI <span class="grad">under one roof.</span>',
                "Dedicated teams across UI/UX &amp; brand design, fast websites, Zoho One (all Zoho apps), CRMs, official WhatsApp Business API, AI agents and global SEO.") + f'''
<section class="tight" style="padding-top:0"><div class="wrap"><div class="svc">{svc_cards(g)}</div></div></section>
{plans_html(g)}
{g["cta_band"]()}'''
    items = {"@type": "ItemList", "@id": g["url"]("/services/") + "#list", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": g["url"](f"/services/{s['slug']}/"), "name": s["name"]}
        for i, s in enumerate(SERVICES)]}
    g["page"]("/services/", "Services — Design, Websites, Zoho All Apps, AI & SEO | Webkosh",
              "UI/UX design, website development, Zoho One & all Zoho apps, AI chatbots, CRM setup, WhatsApp API and global SEO. Fixed quotes in USD, INR, AED, GBP & EUR.",
              body, crumbs=[("Home", "/"), ("Services", "/services/")], active="services", graph=[items], priority="0.9")

    for s in SERVICES:
        path = f"/services/{s['slug']}/"
        inr, usd, plan = s["price"]
        probs = "".join(f"<li>{esc(p)}</li>" for p in s["problems"])
        feats = "".join(f'<div class="card rv"><div class="icon">{icon(i, 22)}</div><h3>{esc(t)}</h3><p>{esc(p)}</p></div>' for i, t, p in s["features"])
        proc = "".join(f'<div class="step rv"><h3>{esc(t)}</h3><p>{esc(p)}</p></div>' for t, p in s["process"])
        inds = "".join(f'<a href="/industries/{x}/" class="ind-t">{icon(IND[x]["icon"], 22)}<b>{esc(IND[x]["name"])}</b><span>{esc(IND[x]["short"])}</span></a>' for x in s["industries"])
        cases = [c for c in CASES if s["slug"] in c["services"]][:2]
        case_html = ""
        if cases:
            case_html = f'''<section class="tight"><div class="wrap"><div class="head rv"><span class="eyebrow">Case studies</span><h2>See it in a real workflow.</h2></div>
<div class="grid-2">{"".join(g["case_card"](c) for c in cases)}</div></div></section>'''
        ctas = f'''<div class="cta-row left">
 <a href="/contact/?service={s['slug']}" class="btn btn-p">Get a fixed quote {icon("arrow", 18)}</a>
 <a href="{g["wa_link"]("Hi Webkosh, I am interested in " + s["name"] + ".")}" target="_blank" rel="noopener" class="btn btn-g">{icon("whatsapp", 18)} Ask on WhatsApp</a>
</div>
<p class="from">Starting from <b>{inr}</b> / {usd} · {esc(plan)}</p>'''
        body = hero(esc(s["eyebrow"]), s["h1"], esc(s["lead"]), ctas) + f'''
<section class="tight" style="padding-top:10px">
 <div class="wrap">
  <div class="pain rv"><div><span class="eyebrow">Sound familiar?</span><h2 class="h-sm">Problems we fix</h2></div><ul class="x-list">{probs}</ul></div>
 </div>
</section>
<section class="tight">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">What's included</span><h2>What you get with {esc(s["name"])}.</h2></div>
  <div class="grid-3">{feats}</div>
 </div>
</section>
<section class="tight">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">Process</span><h2>How the project runs.</h2></div>
  <div class="steps">{proc}</div>
  <div class="rv" style="margin-top:34px"><p class="muted small">Tools we commonly use:</p>{g["tags"](s["stack"])}</div>
 </div>
</section>
{case_html}
<section class="tight">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">Industries</span><h2>Built for businesses like yours.</h2></div>
  <div class="ind ind-4 rv">{inds}</div>
 </div>
</section>
{g["faq_html"]([(q, f"<p>{a}</p>") for q, a in s["faqs"]], f"{esc(s['name'])}: common questions")}
{g["related_posts"](s["posts"])}
{g["cta_band"]("Get a fixed quote for " + esc(s["name"]) + ".")}'''
        num = inr.replace("₹", "").replace(",", "")
        service = {"@type": "Service", "@id": g["url"](path) + "#service", "name": s["name"], "serviceType": s["name"],
                   "description": s["desc"], "provider": {"@id": g["ORG_ID"]}, "url": g["url"](path),
                   "areaServed": ["Worldwide", "India", "United States", "United Kingdom", "United Arab Emirates", "Singapore", "Australia", "Canada", "Europe"],
                   "offers": {"@type": "Offer", "priceCurrency": "INR", "price": num,
                              "priceSpecification": {"@type": "PriceSpecification", "priceCurrency": "INR", "minPrice": num},
                              "url": g["url"](path), "availability": "https://schema.org/InStock"}}
        g["page"](path, s["title"], s["desc"], body,
                  crumbs=[("Home", "/"), ("Services", "/services/"), (s["name"], path)], active="services",
                  graph=[service, g["faq_node"](path, s["faqs"])], priority="0.9")


# ---------- INDUSTRIES ----------
def build_industries(g):
    body = hero("Industries", 'Automation built around <span class="grad">how your industry works.</span>',
                "Clinics, coaching institutes, real estate and CA firms each lose enquiries in different places. We build around those exact moments.") + f'''
<section class="tight" style="padding-top:0"><div class="wrap">{ind_tiles()}</div></section>
{g["cta_band"]("Don't see your industry?", "We also work with restaurants, D2C brands, schools, manufacturers and traders. Tell us how your enquiries come in.")}'''
    items = {"@type": "ItemList", "@id": g["url"]("/industries/") + "#list", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": g["url"](f"/industries/{s['slug']}/"), "name": s["name"]}
        for i, s in enumerate(INDUSTRIES)]}
    g["page"]("/industries/", "Industries We Serve — Clinics, Coaching, Real Estate, CA Firms | Webkosh",
              "WhatsApp automation, CRM and websites tailored for clinics, coaching institutes, real estate developers, CA firms, D2C brands and schools across India.",
              body, crumbs=[("Home", "/"), ("Industries", "/industries/")], active="industries", graph=[items], priority="0.8")

    for s in INDUSTRIES:
        path = f"/industries/{s['slug']}/"
        bt, bl = s["before"]
        at, al = s["after"]
        stack = "".join(f'<div class="card rv"><div class="icon">{icon(i, 22)}</div><h3>{esc(t)}</h3><p>{esc(p)}</p></div>' for i, t, p in s["stack"])
        svcs = "".join(f'<a href="/services/{x}/" class="svc-link rv">{icon(SVC[x]["icon"], 20)}<span><b>{esc(SVC[x]["name"])}</b><small>{esc(SVC[x]["short"])}</small></span>{icon("arrow", 16)}</a>' for x in s["services"])
        case_html = ""
        if s["case"]:
            c = CASE[s["case"]]
            case_html = f'''<section class="tight"><div class="wrap"><div class="feature-case rv">
 <div><span class="eyebrow">Case study</span><h2 class="h-sm">{esc(c["title"])}</h2><p class="muted">{esc(c["summary"])}</p>
 <a href="/case-studies/{c["slug"]}/" class="btn btn-g">Read the case study {icon("arrow", 18)}</a></div>
 {g["chat_mock"](c["chat"], "WhatsApp · " + c["industry"])}
</div></div></section>'''
        ctas = f'''<div class="cta-row left">
 <a href="{g["wa_link"](s["wa"])}" target="_blank" rel="noopener" class="btn btn-p">{icon("whatsapp", 18)} Discuss on WhatsApp</a>
 <a href="/#demo" class="btn btn-g">{icon("bot", 18)} Try the live AI demo</a>
</div>'''
        body = hero(esc(s["eyebrow"]), s["h1"], esc(s["lead"]), ctas) + f'''
<section class="tight" style="padding-top:10px">
 <div class="wrap">
  <div class="grid-2">
   <div class="card ba-card before rv"><span class="num">BEFORE</span><h3>{esc(bt)}</h3><ul class="x-list">{"".join(f"<li>{esc(x)}</li>" for x in bl)}</ul></div>
   <div class="card ba-card after rv"><span class="num">AFTER WEBKOSH</span><h3>{esc(at)}</h3><ul class="checklist">{"".join(f"<li>{esc(x)}</li>" for x in al)}</ul></div>
  </div>
 </div>
</section>
<section class="tight">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">Included</span><h2>{esc(s["stack_head"])}</h2></div>
  <div class="grid-3">{stack}</div>
 </div>
</section>
{case_html}
<section class="tight">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">Services</span><h2>Services used in this setup.</h2></div>
  <div class="svc-links">{svcs}</div>
 </div>
</section>
{g["faq_html"]([(q, f"<p>{a}</p>") for q, a in s["faqs"]], f"Questions from {esc(s['name'].lower())}")}
{g["related_posts"](s["posts"])}
{g["cta_band"]()}'''
        service = {"@type": "Service", "@id": g["url"](path) + "#service", "name": s["title"].split(" | ")[0],
                   "serviceType": "Website, CRM & WhatsApp automation", "description": s["desc"],
                   "provider": {"@id": g["ORG_ID"]}, "audience": {"@type": "BusinessAudience", "name": s["name"]},
                   "areaServed": ["Worldwide", "India", "United Arab Emirates", "United Kingdom", "United States", "Singapore", "Australia"], "url": g["url"](path)}
        g["page"](path, s["title"], s["desc"], body,
                  crumbs=[("Home", "/"), ("Industries", "/industries/"), (s["name"], path)], active="industries",
                  graph=[service, g["faq_node"](path, s["faqs"])], priority="0.8")


# ---------- CASE STUDIES ----------
SAMPLE_NOTE = ("Sample project: this case study describes a typical system we build for this type of business. "
               "Business names and figures are illustrative, and the numbers shown are what the build is designed to achieve — "
               "not a guarantee. Ask us for references from live projects.")


def build_cases(g):
    body = hero("Case studies", 'Real workflows. <span class="grad">Clear before and after.</span>',
                "How we turn missed calls, cold spreadsheets and manual follow-ups into systems that reply in seconds and remind your team what to do next.") + f'''
<section class="tight" style="padding-top:0">
 <div class="wrap">
  <p class="disclaimer rv">{icon("info", 16)} {SAMPLE_NOTE}</p>
  <div class="grid-2">{"".join(g["case_card"](c) for c in CASES)}</div>
 </div>
</section>
{g["cta_band"]("Want a system like this?", "Tell us where your enquiries get stuck. We will map the workflow on a free call.")}'''
    items = {"@type": "ItemList", "@id": g["url"]("/case-studies/") + "#list", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": g["url"](f"/case-studies/{c['slug']}/"), "name": c["title"]}
        for i, c in enumerate(CASES)]}
    cp = {"@type": "CollectionPage", "@id": g["url"]("/case-studies/") + "#webpage", "url": g["url"]("/case-studies/"),
          "name": "Case Studies — Webkosh Technologies", "isPartOf": {"@id": g["WEBSITE_ID"]},
          "breadcrumb": {"@id": g["url"]("/case-studies/") + "#breadcrumb"}, "mainEntity": {"@id": g["url"]("/case-studies/") + "#list"}}
    g["page"]("/case-studies/", "Case Studies — WhatsApp, CRM & AI Automation Projects | Webkosh",
              "Case studies of WhatsApp booking bots, admission CRMs, real estate lead qualification and D2C order automation built by Webkosh Technologies.",
              body, crumbs=[("Home", "/"), ("Case Studies", "/case-studies/")], active="cases", graph=[cp, items], priority="0.9")

    for c in CASES:
        path = f"/case-studies/{c['slug']}/"
        chal = "".join(f"<p>{esc(p)}</p>" for p in c["challenge"])
        goals = "".join(f"<li>{esc(x)}</li>" for x in c["goals"])
        sol = "".join(f'<li><b>{esc(t)}</b><span>{esc(p)}</span></li>' for t, p in c["solution"])
        tg = "".join(f'<div class="rv"><b>{esc(v)}</b><span>{esc(l)}</span></div>' for v, l in c["targets"])
        svcs = "".join(f'<a href="/services/{x}/" class="svc-link rv">{icon(SVC[x]["icon"], 20)}<span><b>{esc(SVC[x]["name"])}</b><small>{esc(SVC[x]["short"])}</small></span>{icon("arrow", 16)}</a>' for x in c["services"])
        ind_link = f'<a href="/industries/{c["industry_slug"]}/">{esc(c["industry"])}</a>' if c["industry_slug"] else esc(c["industry"])
        others = [x for x in CASES if x["slug"] != c["slug"]][:2]
        body = f'''<section class="page-hero case-hero">
 <div class="wrap">
  <span class="eyebrow">Case study · {esc(c["industry"])}</span>
  <h1>{esc(c["title"])}</h1>
  <p class="lead">{esc(c["summary"])}</p>
  <dl class="case-facts">
   <div><dt>Client type</dt><dd>{esc(c["client"])}</dd></div>
   <div><dt>Industry</dt><dd>{ind_link}</dd></div>
   <div><dt>Build time</dt><dd>{esc(c["timeline"])}</dd></div>
   <div><dt>Stack</dt><dd>{esc(", ".join(c["stack"]))}</dd></div>
  </dl>
 </div>
</section>
<section class="tight" style="padding-top:0">
 <div class="wrap">
  <p class="disclaimer rv">{icon("info", 16)} {SAMPLE_NOTE}</p>
  <div class="case-grid">
   <article class="article">
    <h2>The challenge</h2>{chal}
    <h2>Goals</h2><ul class="checklist">{goals}</ul>
    <h2>What we built</h2><ol class="sol-list">{sol}</ol>
    <h2>Key takeaway</h2><div class="callout">{esc(c["lesson"])}</div>
   </article>
   <aside class="case-side">{g["chat_mock"](c["chat"], "WhatsApp · " + c["industry"])}</aside>
  </div>
 </div>
</section>
<section class="tight">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">Build targets</span><h2>What the system is designed to do.</h2></div>
  <div class="targets">{tg}</div>
 </div>
</section>
<section class="tight">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">Services used</span><h2>The services behind this build.</h2></div>
  <div class="svc-links">{svcs}</div>
 </div>
</section>
<section class="tight">
 <div class="wrap">
  <div class="head rv"><span class="eyebrow">More case studies</span><h2>Other workflows we build.</h2></div>
  <div class="grid-2">{"".join(g["case_card"](x) for x in others)}</div>
 </div>
</section>
{g["cta_band"]("Want this for your business?")}'''
        art = {"@type": "Article", "@id": g["url"](path) + "#article", "headline": c["title"], "description": c["desc"],
               "image": g["SITE"] + "/assets/og-image.png", "datePublished": g["PUBLISHED_DATE"], "dateModified": g["BUILD_DATE"],
               "author": {"@id": g["ORG_ID"]}, "publisher": {"@id": g["ORG_ID"]},
               "mainEntityOfPage": {"@id": g["url"](path) + "#webpage"}, "articleSection": "Case studies",
               "about": c["industry"], "inLanguage": "en"}
        g["page"](path, c["meta_title"], c["desc"], body,
                  crumbs=[("Home", "/"), ("Case Studies", "/case-studies/"), (c["title"].split(" for ")[0], path)],
                  active="cases", graph=[art], og_type="article", priority="0.8")


# ---------- BLOG ----------
def build_blog(g):
    cats = sorted({p["category"] for p in POSTS})
    chips = '<button type="button" class="chip act" data-filter="all">All</button>' + "".join(
        f'<button type="button" class="chip" data-filter="{esc(c)}">{esc(c)}</button>' for c in cats)
    feat = POSTS[0]
    cards = "".join(g["post_card"](p).replace('class="post-card rv"', f'class="post-card rv" data-cat="{esc(p["category"])}"', 1) for p in POSTS)
    body = hero("Blog", 'Guides on Design, Websites, Zoho, <span class="grad">AI &amp; Global SEO.</span>',
                "Plain-language playbooks for businesses worldwide on Zoho One &amp; all Zoho apps, WhatsApp automation, CRMs, AI chatbots and search visibility.") + f'''
<section class="tight" style="padding-top:0">
 <div class="wrap">
  <a href="/blog/{feat["slug"]}/" class="featured rv">
   <div class="thumb t-{feat["tone"]} big">{icon(feat["icon"], 44)}<span>{esc(feat["category"])}</span></div>
   <div><span class="post-meta">Featured · {esc(feat["category"])} · {feat["read"]} min read</span><h2>{esc(feat["title"])}</h2><p class="muted">{esc(feat["excerpt"])}</p><span class="read-more">Read article {icon("arrow", 16)}</span></div>
  </a>
  <div class="filters rv" role="group" aria-label="Filter articles by topic">{chips}</div>
  <div class="grid-3" data-post-grid>{cards}</div>
 </div>
</section>
{g["cta_band"]("Prefer to talk it through?", "Send us your question on WhatsApp — we answer in plain language, usually the same day.")}'''
    blog = {"@type": "Blog", "@id": g["url"]("/blog/") + "#blog", "name": "Webkosh Technologies Blog", "url": g["url"]("/blog/"),
            "publisher": {"@id": g["ORG_ID"]}, "inLanguage": "en",
            "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": g["url"](f"/blog/{p['slug']}/"),
                          "datePublished": g["PUBLISHED_DATE"]} for p in POSTS]}
    g["page"]("/blog/", "Blog — WhatsApp Automation, CRM, AI & Local SEO Guides | Webkosh",
              "Practical guides on WhatsApp Business API, CRM setup, AI chatbots, website costs and Google Business Profile for small businesses in India.",
              body, crumbs=[("Home", "/"), ("Blog", "/blog/")], active="blog", graph=[blog], priority="0.9")

    import re
    for p in POSTS:
        path = f"/blog/{p['slug']}/"
        heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', p["body"])
        toc = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in heads)
        faqs = p.get("faqs") or []
        faq_block = ""
        if faqs:
            faq_block = '<h2 id="faq">Frequently asked questions</h2>' + "".join(
                f'<details><summary>{esc(q)}</summary><div class="ans"><p>{a}</p></div></details>' for q, a in faqs)
        share_url = g["url"](path)
        from urllib.parse import quote
        share = (f'<a href="https://wa.me/?text={quote(p["title"] + " " + share_url)}" target="_blank" rel="noopener" aria-label="Share on WhatsApp">{icon("whatsapp", 18)}</a>'
                 f'<a href="https://www.linkedin.com/sharing/share-offsite/?url={quote(share_url)}" target="_blank" rel="noopener" aria-label="Share on LinkedIn">{icon("linkedin", 18)}</a>'
                 f'<a href="https://x.com/intent/post?text={quote(p["title"])}&amp;url={quote(share_url)}" target="_blank" rel="noopener" aria-label="Share on X">{icon("xlogo", 18)}</a>')
        body = f'''<section class="page-hero post-hero">
 <div class="wrap">
  <span class="eyebrow">{esc(p["category"])} · {p["read"]} min read</span>
  <h1>{esc(p["title"])}</h1>
  <p class="lead">{esc(p["lead"])}</p>
  <div class="byline"><div class="avatar sm">SK</div><div><b>Sanjay Kumar Singh</b><span>Founder, Webkosh · <time datetime="{g["PUBLISHED_DATE"]}">9 December 2026</time></span></div></div>
 </div>
</section>
<section class="tight" style="padding-top:0">
 <div class="wrap post-grid">
  <aside class="toc"><p>On this page</p><ol>{toc}{'<li><a href="#faq">FAQ</a></li>' if faqs else ''}</ol><div class="share"><span>Share</span>{share}</div></aside>
  <article class="article">
   {p["body"]}
   {faq_block}
   <div class="author-box"><div class="avatar">SK</div><div><b>Written by Sanjay Kumar Singh</b><p>Founder of Webkosh Technologies. Works with clinics, coaching institutes, real estate and service businesses on websites, CRMs and WhatsApp automation. <a href="/about/">About Webkosh</a></p></div></div>
  </article>
 </div>
</section>
{g["related_posts"](p["related"], "Keep reading")}
{g["cta_band"]()}'''
        bp = {"@type": "BlogPosting", "@id": g["url"](path) + "#article", "headline": p["title"], "description": p["desc"],
              "image": g["SITE"] + "/assets/og-image.png", "datePublished": g["PUBLISHED_DATE"], "dateModified": g["BUILD_DATE"],
              "author": {"@id": g["FOUNDER_ID"]}, "publisher": {"@id": g["ORG_ID"]},
              "mainEntityOfPage": {"@id": g["url"](path) + "#webpage"}, "articleSection": p["category"],
              "inLanguage": "en", "isPartOf": {"@id": g["url"]("/blog/") + "#blog"}}
        graph = [bp] + ([g["faq_node"](path, faqs)] if faqs else [])
        g["page"](path, p["meta_title"], p["desc"], body,
                  crumbs=[("Home", "/"), ("Blog", "/blog/"), (p["title"], path)], active="blog",
                  graph=graph, og_type="article", priority="0.7",
                  extra_head=f'<meta property="article:published_time" content="{g["PUBLISHED_DATE"]}" />\n<meta property="article:section" content="{esc(p["category"])}" />\n')


# ---------- LEGAL & 404 ----------
def build_legal(g):
    privacy = f'''<h2>1. Who we are</h2>
<p>Webkosh Technologies (“we”, “our”, “us”) operates <a href="/">webkoshtechnologies.com</a> and provides website development, CRM setup, WhatsApp Business automation and AI workflow services. We are based in Assam, India.</p>
<h2>2. Information you share with us</h2>
<p>When you submit an enquiry form, use the lead option in our demo assistant, or message us by email or WhatsApp, we collect only what you choose to share: your name, business name, email address, phone/WhatsApp number, service interest and message.</p>
<h2>3. How we use your information</h2>
<ul><li>To reply to your enquiry and prepare a proposal or schedule a call.</li><li>To communicate about active projects, support and billing.</li><li>We never sell, rent or trade your contact details to lead brokers or marketing lists.</li></ul>
<h2>4. Third-party services</h2>
<p>Website forms are delivered to our inbox through FormSubmit. If you choose to continue on WhatsApp, WhatsApp (Meta) processes that conversation under its own privacy policy. If analytics tags (such as Google Analytics 4, Meta Pixel or LinkedIn Insight Tag) are enabled, they measure aggregate traffic and campaign performance under their respective policies.</p>
<h2>5. Demo AI assistant</h2>
<p>The demo assistant on our website runs in your browser and does not store chat transcripts on our servers. If you ask it for a quote and share your details, only the summary you confirm is sent to us through the enquiry form or WhatsApp.</p>
<h2>6. How long we keep data</h2>
<p>We keep enquiry records only as long as needed to respond and, for clients, for the duration of the project and as required by law for billing records.</p>
<h2>7. Your choices</h2>
<p>You may request access, correction or deletion of your records at any time by emailing <a data-mail-link href="mailto:{EMAIL}">{EMAIL}</a> or messaging us on WhatsApp at +91 93959 71997.</p>'''
    terms = f'''<h2>1. Scope &amp; written proposals</h2>
<p>Every project starts with a written proposal listing deliverables, timeline and a fixed fee. Starting prices on this website are indicative; final pricing is confirmed in writing before work begins.</p>
<h2>2. Payment milestones</h2>
<p>Unless agreed otherwise in the proposal, billing follows a 50% advance to start, 40% on staging approval and 10% before final launch handover.</p>
<h2>3. Client ownership</h2>
<p>After final payment, all custom website code, configured assets, domains registered for you and business data created under the project belong to the client.</p>
<h2>4. Third-party subscriptions &amp; API charges</h2>
<p>Domain registration, hosting, CRM licences (e.g. HubSpot, Zoho), AI model usage and WhatsApp Business API message charges are billed to the client at actual vendor cost and disclosed before activation.</p>
<h2>5. Timelines &amp; client content</h2>
<p>Delivery estimates begin once required client inputs (copy, logos, photos, account access) are received. Post-launch support windows are as stated in your selected plan.</p>
<h2>6. Contact</h2>
<p>Questions about these terms can be sent to <a data-mail-link href="mailto:{EMAIL}">{EMAIL}</a>.</p>'''
    for path, title, desc, h1, content in [
        ("/privacy-policy/", "Privacy Policy | Webkosh Technologies", "How Webkosh Technologies collects, uses and protects information you share through our website, forms, demo assistant and WhatsApp.", "Privacy Policy", privacy),
        ("/terms/", "Terms of Service | Webkosh Technologies", "Terms of service for website, CRM, WhatsApp Business API and AI automation projects delivered by Webkosh Technologies.", "Terms of Service", terms)]:
        body = hero("Legal", h1, "Effective date: December 2026 · Last updated: 9 December 2026") + \
            f'<section class="tight" style="padding-top:0"><div class="wrap"><article class="article">{content}</article></div></section>'
        g["page"](path, title, desc, body, crumbs=[("Home", "/"), (h1, path)], priority="0.3")


def build_404(g):
    body = f'''<section class="page-hero center-hero">
 <div class="wrap">
  <span class="eyebrow">Error 404</span>
  <h1>This page <span class="grad">went cold.</span></h1>
  <p class="lead">The page you are looking for has moved or does not exist. Try one of these instead — or ask our assistant.</p>
  <div class="cta-row"><a href="/" class="btn btn-p">Go to homepage {icon("arrow", 18)}</a><a href="/blog/" class="btn btn-g">Read the blog</a><a href="/contact/" class="btn btn-g">Contact us</a></div>
 </div>
</section>'''
    g["page"]("/404.html", "Page not found | Webkosh Technologies", "The page you are looking for could not be found.",
              body, robots="noindex, follow", in_sitemap=False)


# ---------- SEO / META FILES ----------
REDIRECTS = {
    "/index.html": "/",
    "/privacy-policy.html": "/privacy-policy/",
    "/terms.html": "/terms/",
    "/industries/clinics.html": "/industries/clinics/",
    "/industries/coaching-institutes.html": "/industries/coaching-institutes/",
    "/industries/real-estate.html": "/industries/real-estate/",
    "/industries/ca-firms.html": "/industries/ca-firms/",
    "/resources/index.html": "/blog/",
    "/resources/": "/blog/",
    "/resources/whatsapp-60-second-reply.html": "/blog/whatsapp-60-second-reply/",
    "/resources/crm-setup-small-business-india.html": "/blog/crm-setup-small-business-india/",
    "/resources/whatsapp-business-api-guide.html": "/blog/whatsapp-business-api-guide/",
}


def write(path, text):
    full = os.path.join(ROOT_DIR, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def build_meta_files(g):
    site = g["SITE"]
    # Redirect stubs for old .html URLs (work on any static host)
    for old, new in REDIRECTS.items():
        if old in ("/index.html",) or old.endswith("/"):
            continue
        target = site + new
        write(old, f'''<!DOCTYPE html>
<html lang="en-IN"><head><meta charset="UTF-8" /><title>Moved | Webkosh Technologies</title>
<link rel="canonical" href="{target}" />
<meta http-equiv="refresh" content="0; url={new}" />
<script>location.replace("{new}" + location.hash);</script>
</head><body><p>This page has moved to <a href="{new}">{target}</a>.</p></body></html>
''')
    # Apache / Hostinger / cPanel
    rules = "\n".join(f"Redirect 301 {o} {n}" for o, n in REDIRECTS.items() if o != "/resources/")
    write("/.htaccess", f'''# Webkosh Technologies — clean URLs and permanent redirects (Apache / LiteSpeed)
Options -MultiViews -Indexes
DirectoryIndex index.html
ErrorDocument 404 /404.html

RewriteEngine On
# Force HTTPS
RewriteCond %{{HTTPS}} off
RewriteCond %{{HTTP:X-Forwarded-Proto}} !https
RewriteRule ^ https://%{{HTTP_HOST}}%{{REQUEST_URI}} [L,R=301]
# Force www (canonical host)
RewriteCond %{{HTTP_HOST}} ^webkoshtechnologies\\.com$ [NC]
RewriteRule ^ https://www.webkoshtechnologies.com%{{REQUEST_URI}} [L,R=301]
# Block the generator folder
RewriteRule ^_build/ - [F,L]

# Old .html URLs -> clean URLs
{rules}
RedirectMatch 301 ^/resources/?$ /blog/

<IfModule mod_headers.c>
  <FilesMatch "\\.(css|js|png|svg|webp|woff2)$">
    Header set Cache-Control "public, max-age=2592000"
  </FilesMatch>
  Header always set X-Content-Type-Options "nosniff"
  Header always set Referrer-Policy "strict-origin-when-cross-origin"
</IfModule>
''')
    # Netlify / Cloudflare Pages
    nl = "\n".join(f"{o}  {n}  301" for o, n in REDIRECTS.items())
    write("/_redirects", f"https://webkoshtechnologies.com/*  https://www.webkoshtechnologies.com/:splat  301!\n{nl}\n/resources  /blog/  301\n")

    # Vercel
    vredirects = [
        {
            "source": "/:path*",
            "has": [{"type": "host", "value": "webkoshtechnologies.com"}],
            "destination": "https://www.webkoshtechnologies.com/:path*",
            "permanent": True,
        }
    ] + [{"source": o, "destination": n, "permanent": True} for o, n in REDIRECTS.items() if o != "/resources/"]
    vredirects.append({"source": "/resources", "destination": "/blog/", "permanent": True})
    write("/vercel.json", json.dumps({
        "$schema": "https://openapi.vercel.sh/vercel.json",
        "cleanUrls": False,
        "trailingSlash": True,
        "redirects": vredirects,
        "headers": [
            {"source": "/assets/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=2592000"}]},
            {"source": "/(.*)", "headers": [
                {"key": "X-Content-Type-Options", "value": "nosniff"},
                {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"}]}
        ]}, indent=2) + "\n")
    write("/.vercelignore", "_build\n.htaccess\n_redirects\nREADME.md\n")

    # Sitemap
    urls = "\n".join(
        f"  <url>\n    <loc>{site}{p}</loc>\n    <lastmod>{g['BUILD_DATE']}</lastmod>\n    <priority>{pr}</priority>\n  </url>"
        for p, pr in g["WRITTEN"])
    write("/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')

    write("/robots.txt", f'''# Webkosh Technologies
User-agent: *
Allow: /
Disallow: /_build/

# Search and AI answer engines are welcome
User-agent: Googlebot
Allow: /
Disallow: /_build/

User-agent: Bingbot
Allow: /
Disallow: /_build/

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: GPTBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Applebot
Allow: /

Sitemap: {site}/sitemap.xml
''')

    # llms.txt
    svc = "\n".join(f"- [{s['name']}]({site}/services/{s['slug']}/): {s['desc']}" for s in SERVICES)
    ind = "\n".join(f"- [{s['name']}]({site}/industries/{s['slug']}/): {s['desc']}" for s in INDUSTRIES)
    cs = "\n".join(f"- [{c['title']}]({site}/case-studies/{c['slug']}/): {c['desc']}" for c in CASES)
    bl = "\n".join(f"- [{p['title']}]({site}/blog/{p['slug']}/): {p['desc']}" for p in POSTS)
    write("/llms.txt", f'''# Webkosh Technologies

> Full-service tech & design studio headquartered in Assam, India with dedicated teams for UI/UX & web design, fast website development, Zoho One & all Zoho apps implementation, HubSpot/custom CRMs, official WhatsApp Business API workflows and bilingual (English + Hindi) AI automation — serving clients worldwide (India, US, UK, UAE, Saudi Arabia, Europe, Singapore, Australia & Canada).

- Website: {site}/
- Headquarters: Assam, India
- Global Service Regions: Worldwide — India, United States, United Kingdom, United Arab Emirates, Saudi Arabia, Qatar, Singapore, Australia, Canada, Germany & Europe
- Teams: UI/UX & Brand Design Team, Website & Full-Stack Engineering Team, Zoho All-Apps & CRM Team, AI & WhatsApp Automation Team, Global & Local SEO Team
- Zoho Suite Expertise: Zoho One, Zoho CRM, Zoho Bigin, Zoho Books, Zoho Inventory, Zoho Desk, Zoho SalesIQ, Zoho Creator, Zoho Flow, Zoho Projects, Zoho People, Zoho Campaigns, Zoho Mail & Deluge scripting
- Founder: Sanjay Kumar Singh
- Email: {EMAIL}
- WhatsApp / Phone: +91 93959 71997
- Hours: Mon–Sat, 10:00 AM – 7:00 PM IST (overlaps UAE/Gulf, UK/Europe & APAC business hours)
- Currencies Accepted: USD, INR, AED, GBP, EUR
- Pricing: Launch website from $349 / ₹14,999; UI/UX Design from $449 / ₹19,999; Growth (Website + Zoho/CRM + WhatsApp automation) from $899 / ₹39,999; AI Custom from $1,799 / ₹74,999

## Services
{svc}

## Industries
{ind}

## Case studies
{cs}

## Blog
{bl}

## Company
- [About]({site}/about/)
- [Contact]({site}/contact/)
- [Pricing]({site}/#pricing)
- [Live English + Hindi AI demo]({site}/#demo)
- [Full profile (llms-full.txt)]({site}/llms-full.txt)
- [Privacy Policy]({site}/privacy-policy/)
- [Terms of Service]({site}/terms/)
''')
    full = [f"# Webkosh Technologies — Complete Business & Service Profile\n\n## Overview\n{ORG_DESC} Founded by Sanjay Kumar Singh. Website: {site}/\n",
            f"## Specialist Teams & Global Delivery\n- UI/UX & Brand Design Team: Figma UI/UX, landing pages, SaaS dashboards, brand identity.\n- Website & Full-Stack Engineering Team: Next.js, React, WordPress, Shopify, high-PageSpeed static & web apps.\n- Zoho All-Apps & CRM Team: Full Zoho One ecosystem (Zoho CRM, Bigin, Books, Inventory, Desk, SalesIQ, Creator, Flow, Projects, People, Campaigns, Mail, Deluge scripting), HubSpot & custom CRMs.\n- AI & WhatsApp Automation Team: Custom AI agents, RAG chatbots (English & Hindi), official WhatsApp Business API, n8n/Make workflows.\n- SEO & Growth Team: Technical SEO, International SEO, schema markup, Google Business Profile & AI search (GEO) readiness.\n",
            f"## Contact & Global Coverage\n- Email: {EMAIL}\n- Phone / WhatsApp: +91 93959 71997\n- Hours: Mon–Sat, 10:00 AM – 7:00 PM IST\n- Headquarters: Assam, India\n- Regions Served: Worldwide — India, United States, United Kingdom, United Arab Emirates, Saudi Arabia, Qatar, Singapore, Australia, Canada, Germany and Europe\n- Currencies: USD, INR, AED, GBP, EUR\n",
            "## Pricing\n" + "\n".join(f"- {n} ({inr} / {usd} onwards): {', '.join(items)}" for n, _, inr, usd, items, _, _ in PLANS) +
            "\n- Payment terms: typically 50% advance, 40% on staging approval, 10% at launch. The client owns code, domain and data after final payment.\n"]
    for s in SERVICES:
        full.append(f"## Service: {s['name']}\nURL: {site}/services/{s['slug']}/\n{s['lead']}\n" +
                    "\n".join(f"- {t}: {p}" for _, t, p in s["features"]) + "\n" +
                    "\n".join(f"Q: {q}\nA: {a}" for q, a in s["faqs"]) + "\n")
    for s in INDUSTRIES:
        full.append(f"## Industry: {s['name']}\nURL: {site}/industries/{s['slug']}/\n{s['lead']}\n" +
                    "\n".join(f"- {x}" for x in s["after"][1]) + "\n")
    for c in CASES:
        full.append(f"## Case study (sample project): {c['title']}\nURL: {site}/case-studies/{c['slug']}/\n{c['summary']}\n")
    full.append("## FAQ\n" + "\n".join(f"Q: {q}\nA: {a}" for q, a in HOME_FAQS) + "\n")
    write("/llms-full.txt", "\n".join(full))

    write("/site.webmanifest", json.dumps({
        "name": "Webkosh Technologies", "short_name": "Webkosh", "start_url": "/", "display": "standalone",
        "background_color": "#07070b", "theme_color": "#07070b",
        "icons": [{"src": "/assets/logo.png", "sizes": "512x512", "type": "image/png"},
                  {"src": "/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"}]}, indent=2))
    write("/favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#07070b"/><path d="M12 20l9 24 11-18 11 18 9-24" fill="none" stroke="#ff6b35" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>\n')
    try:
        from PIL import Image
        im = Image.open(os.path.join(ROOT_DIR, "assets", "logo.png")).convert("RGBA")
        bg = Image.new("RGBA", im.size, (7, 7, 11, 255))
        bg.alpha_composite(im)
        bg.convert("RGB").resize((180, 180), Image.LANCZOS).save(os.path.join(ROOT_DIR, "apple-touch-icon.png"), optimize=True)
        im.resize((32, 32), Image.LANCZOS).save(os.path.join(ROOT_DIR, "favicon-32.png"), optimize=True)
    except ImportError:
        pass
