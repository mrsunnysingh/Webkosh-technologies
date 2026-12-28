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
BUILD_DATE = "2026-12-28"
PUBLISHED_DATE = "2026-12-09"
ASSET_V = "20261228g"
WHATSAPP = "919395971997"
EMAIL = "info@webkoshtechnologies.com"
ORG_DESC = ("Technology company in Assam, India. Builds business websites, sets up Zoho, HubSpot and custom CRMs, official "
            "WhatsApp Business API and English + Hindi chat assistants, and designs in Figma, for clients in India and abroad.")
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
    ("Launch", "For businesses getting online properly", "₹5,000", "$199",
     ["Modern 5–7 page website", "Mobile-first, fast loading", "WhatsApp button & enquiry form", "Google Business Profile setup",
      "Basic SEO setup", "1 month free support"], "Start with Launch", False),
    ("Growth", "Website + CRM + automation", "₹24,999", "$499",
     ["Everything in Launch", "CRM with your sales pipeline", "Website leads go straight into the CRM",
      "WhatsApp & email auto follow-ups", "Simple AI chatbot for common questions", "Training session for your team",
      "2 months free support"], "Choose Growth", True),
    ("AI Custom", "AI agents built around your workflow", "₹44,999", "$999",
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


def plans_html(g, heading="Starting prices, in writing", full=False):
    out = []
    for name, for_, inr, usd, items, cta, hot in PLANS:
        lis = "".join(f"<li>{esc(i)}</li>" for i in items)
        btn = "btn-p" if hot else "btn-g"
        out.append(f'''<div class="plan{' hot' if hot else ''}"><h3>{name}</h3><p class="for">{for_}</p>
 <div class="price" data-inr="{inr}" data-usd="{usd}">{inr}<small> onwards</small></div>
 <ul>{lis}</ul><a href="/contact/?plan={name.replace(' ', '%20')}" class="btn {btn}">{cta}</a></div>''')
    head = "" if full else f'<div class="head"><h2>{heading}</h2><p>After a short call you get a fixed quote for exactly what you need, before any work starts.</p></div>'
    return f'''<section id="pricing">
 <div class="wrap">
  <div class="price-top">{head}
  <div class="toggle" role="group" aria-label="Currency"><button type="button" class="act" data-cur="inr" aria-pressed="true">₹ INR</button><button type="button" data-cur="usd" aria-pressed="false">$ USD</button></div></div>
  <div class="plans">{"".join(out)}</div>
  <p class="note">Domain, hosting, paid APIs and WhatsApp message charges are billed at actual cost, and we tell you about them before you pay anything.</p>
 </div>
</section>'''


def ind_tiles():
    tiles = "".join(
        f'<a href="/industries/{s["slug"]}/" class="ind-t"><b>{esc(s["name"])}</b><span>{esc(s["short"])}</span></a>'
        for s in INDUSTRIES)
    return (f'<div class="ind">{tiles}</div>'
            '<p class="note">We also build for restaurants, online stores, schools, manufacturers and traders. '
            '<a href="/contact/">Tell us how your enquiries come in.</a></p>')


# ---------- HOME ----------
REGISTER = [
    ("9:12 PM", "Fee and batch details for NEET 2027", "Instagram ad", "Replied in 9 sec",
     "NEET 2027 batch ki fees kitni hai?",
     "Namaste! NEET 2027 ka brochure aur fee structure yeh raha. Kya counsellor aapko kal call karein?",
     "Brochure sent", "Counsellor call, 11 AM"),
    ("10:40 PM", "Dental checkup tomorrow evening", "Website form", "Replied in 14 sec",
     "Hi, I need a dental checkup tomorrow evening.",
     "Hello! Two slots are free tomorrow: 5:30 PM and 6:15 PM. Which one suits you?",
     "Slot booked, 5:30 PM", "Reminder, 3:30 PM"),
    ("11:25 PM", "Price of a 3BHK, budget ₹80 lakh", "WhatsApp", "Replied in 11 sec",
     "Price of 3BHK?",
     "3BHK homes start at ₹74 lakh. Here is the floor plan. Would Saturday 11 AM work for a visit?",
     "Budget and flat type noted", "Site visit, Sat 11 AM"),
    ("12:08 AM", "Documents needed for ITR filing", "Website chat", "Replied in 8 sec",
     "What documents do you need for ITR?",
     "Please keep your PAN, Form 16, bank statements and investment proofs ready. Shall I send the full checklist?",
     "ITR filing enquiry", "Document follow-up, Friday"),
]


def register_html():
    rows = []
    for i, (t, ask, src, rep, u, b, saved, nxt) in enumerate(REGISTER):
        rows.append(f'''<details name="register"{" open" if i == 1 else ""}>
 <summary><time>{t}</time><span class="r-ask">{ask}<small>{src}</small></span><span class="r-ok">{rep}</span></summary>
 <div class="r-body"><p class="r-u">{u}</p><p class="r-b">{b}</p>
 <dl><div><dt>Saved in CRM</dt><dd>{saved}</dd></div><div><dt>Next step</dt><dd>{nxt}</dd></div></dl></div>
</details>''')
    return f'''<div class="register" aria-label="Example of an enquiry register">
 <div class="r-head"><b>Enquiry register</b><span>Example of one evening, after closing time</span></div>
 {"".join(rows)}
 <p class="r-foot">Open an entry to see the reply.</p>
</div>'''


def founder_photo(cls="photo"):
    # Shown only when a real photo is saved as assets/sanjay.jpg
    if os.path.exists(os.path.join(ROOT_DIR, "assets", "sanjay.jpg")):
        return f'<img class="{cls}" src="/assets/sanjay.jpg" alt="Sanjay Kumar Singh, founder of Webkosh Technologies" width="480" height="560" loading="lazy" />'
    return ""


def rate_card():
    order = ["website-development", "whatsapp-business-api", "zoho-all-apps", "crm-setup", "ai-automation", "ui-ux-design", "seo-google-business-profile"]
    about = {
        "website-development": "A 5 to 7 page site that opens fast on a phone, with call and WhatsApp buttons.",
        "whatsapp-business-api": "Automatic replies, reminders and one shared number for your whole staff.",
        "zoho-all-apps": "CRM, Books, Desk, Creator and the rest, set up and connected.",
        "crm-setup": "Zoho, HubSpot or a small custom CRM, so leads stop living in Excel.",
        "ai-automation": "An assistant that answers common questions in English and Hindi.",
        "ui-ux-design": "Website, app and logo design in Figma.",
        "seo-google-business-profile": "Google Maps listing, page titles and the basics Google needs.",
    }
    rows = "".join(f'<li><a href="/services/{x}/"><b>{esc(SVC[x]["name"])}</b><span>{about[x]}</span><em>from {SVC[x]["price"][0]}</em></a></li>' for x in order)
    return f'<ul class="rate">{rows}</ul>'


# Sample website designs made by Webkosh; the businesses are invented
SAMPLES = [("tea", "Tea shop", "Dikhow Tea"), ("clinic", "Clinic", "Luit Dental"),
           ("coaching", "Coaching", "Agni Classes"), ("stay", "Homestay", "Bokul Homestay")]


def showcase_html():
    tabs = "".join(f'<button type="button" data-sample="{k}" data-name="{n}" aria-pressed="{"true" if i == 0 else "false"}">{t}</button>' for i, (k, t, n) in enumerate(SAMPLES))
    k, t, n = SAMPLES[0]
    return f'''<div class="showcase" data-showcase>
 <div class="sc-tabs" role="group" aria-label="Choose a type of business"><span>Show me one for a</span>{tabs}</div>
 <div class="sc-stage">
  <img class="sc-desk" src="/assets/samples/{k}.webp" width="1200" height="760" alt="Sample website design for {n}, on a computer" fetchpriority="high" />
  <img class="sc-phone" src="/assets/samples/{k}-m.webp" width="390" height="760" alt="Sample website design for {n}, on a phone" />
 </div>
 <p class="sc-note">Sample designs we made. The businesses are not real, yours will be.</p>
</div>'''


def samples_grid(heading="Designs we made to show the range"):
    items = "".join(f'<figure><img src="/assets/samples/{k}.webp" width="1200" height="760" loading="lazy" alt="Sample website design for {n}" /><figcaption>{t}</figcaption></figure>' for k, t, n in SAMPLES)
    return f'''<section class="tight"><div class="wrap"><div class="head"><h2>{heading}</h2><p>These are sample designs for invented businesses. Yours starts from your own colours, photos and customers.</p></div><div class="samples">{items}</div></div></section>'''


def voice_crm(g):
    # Upcoming product: keep the status visible until it launches
    heights = [18, 34, 58, 92, 64, 120, 150, 96, 138, 72, 108, 60, 84, 44, 66, 30, 48, 22]
    bars = "".join(f'<rect x="{i * 20}" y="{80 - h / 2:g}" width="10" height="{h}" rx="5"/>' for i, h in enumerate(heights))
    link = g["wa_link"]("Hi Webkosh, please tell me when the AI Voice CRM is ready.")
    return f'''<section id="voice-crm" class="voice">
 <div class="wrap voice-grid">
  <div>
   <p class="status">In development</p>
   <h2>AI Voice CRM</h2>
   <p class="lead">We are building our own CRM that you use by speaking, not typing. It is not ready to buy yet. Leave your name and we will message you when it can be tried.</p>
   <div class="cta-row"><a href="{link}" target="_blank" rel="noopener" class="btn btn-dark">{icon("whatsapp", 20)} Tell me when it is ready</a></div>
  </div>
  <svg class="wave" viewBox="0 0 350 160" aria-hidden="true">{bars}</svg>
 </div>
</section>'''


def build_home(g):
    faq_items = "".join(f'<details><summary>{esc(q)}</summary><div class="ans"><p>{a}</p></div></details>' for q, a in HOME_FAQS)
    work = "".join(f'<li><a href="/case-studies/{c["slug"]}/"><b>{esc(c["title"])}</b><span>{esc(c["summary"])}</span></a></li>' for c in CASES)
    posts = "".join(f'<li><a href="/blog/{x}/">{esc(POST[x]["title"])}</a></li>' for x in
                    ("website-cost-india", "google-business-profile-checklist", "whatsapp-business-api-guide", "crm-setup-small-business-india", "hindi-english-chatbot"))
    ind = {s["slug"]: f'<a href="/industries/{s["slug"]}/">{t}</a>' for s, t in zip(INDUSTRIES, ("clinics", "coaching institutes", "real estate", "CA firms"))}
    wa = g["wa_link"]("Hi Webkosh, I would like to discuss a project.")
    body = f'''<section class="hero s-tea" data-hero>
 <div class="wrap hero-grid">
  <div>
   <h1>A website your customers will remember, from ₹5,000</h1>
   <p class="lead">We design it, build it, connect your WhatsApp and put you on Google. Zoho and CRM too, when you are ready for them.</p>
   <div class="cta-row">
    <a href="{wa}" target="_blank" rel="noopener" class="btn btn-p">{icon("whatsapp", 20)} Get my website</a>
    <a href="tel:+919395971997" class="btn btn-g">Call +91 93959 71997</a>
   </div>
   <p class="hours">Live in 7 to 14 working days. The first call is free.</p>
  </div>
  {showcase_html()}
 </div>
</section>

<section id="services" class="ruled">
 <div class="wrap">
  <h2>What we do, and what it costs</h2>
  {rate_card()}
  <p class="note">These are starting prices. You get the exact figure in writing before we begin. <a href="/pricing/">See what each plan includes</a></p>
  <p class="note">We have ready setups for {ind["clinics"]}, {ind["coaching-institutes"]}, {ind["real-estate"]} and {ind["ca-firms"]}, but any business that gets enquiries can use these services.</p>
 </div>
</section>

<section id="replies" class="ruled">
 <div class="wrap reg-grid">
  <div>
   <h2>Then make sure every message gets a reply</h2>
   <p class="lead">Customers write at night, on Sundays, while you are busy with someone else. With WhatsApp automation they get an answer in seconds, and you wake up to a list of who wants what.</p>
   <div class="cta-row"><a href="/services/whatsapp-business-api/" class="btn btn-g">See how WhatsApp replies work</a></div>
  </div>
  {register_html()}
 </div>
</section>

<section id="demo" class="deep">
 <div class="wrap live-box">
  <div>
   <h2>Try the chat assistant</h2>
   <p>This is a demo of what we set up on WhatsApp and websites. Type the way your customers do, for example “website kitne ka hai?”</p>
   <p>On your business it would use your own prices, timings and rules, and pass the chat to your staff when it isn't sure.</p>
  </div>
  {g["chat_shell"]()}
 </div>
</section>

{voice_crm(g)}

<section id="about" class="mist">
 <div class="wrap two letter">
  <div><h2>Why we started Webkosh</h2>{founder_photo()}</div>
  <div>
   <p>We kept seeing the same thing. A good business, with real demand, losing customers because the website looked old, the CRM was half set up, and messages that came at night were answered the next afternoon.</p>
   <p>Fixing that is most of what we do. If a basic Zoho setup is enough for you, we will say so and not sell you something bigger. The website, the domain and the data are yours once the final payment is made.</p>
   <p>“Kosh” is Hindi for treasury. That is where the name comes from.</p>
   <p class="sign"><b>Sanjay Kumar Singh</b><br/>Founder. You will be speaking to him, not to a sales team.</p>
  </div>
 </div>
</section>

<section id="work">
 <div class="wrap two">
  <div><h2>Sample projects</h2><p class="muted">These are worked examples, not client stories. Each one shows the problem, what we would build and how long it takes.</p></div>
  <ul class="rows">{work}</ul>
 </div>
</section>

<section id="process">
 <div class="wrap two">
  <div><h2>How a project goes</h2><p class="muted">A normal website takes 7 to 14 working days once we have your text and photos.</p></div>
  <table class="flow-t"><tbody>
   <tr><th scope="row">First call</th><td>About 30 minutes. You show us where enquiries come from and what goes wrong.</td><td>Free</td></tr>
   <tr><th scope="row">Written quote</th><td>What we will make, by when, and a fixed price.</td><td>50% to start</td></tr>
   <tr><th scope="row">Building</th><td>You get a link to check the work as it happens and tell us what to change.</td><td>40% when you approve</td></tr>
   <tr><th scope="row">Going live</th><td>We put it online and show your staff how to use it.</td><td>10%</td></tr>
  </tbody></table>
 </div>
</section>

<section id="faq" class="ruled">
 <div class="wrap two">
  <div><h2>Common questions</h2></div>
  <div class="faq">{faq_items}</div>
 </div>
</section>

<section id="blog" class="ruled">
 <div class="wrap two">
  <div><h2>From our blog</h2><p class="muted"><a class="u" href="/blog/">All articles</a></p></div>
  <ul class="links-list">{posts}</ul>
 </div>
</section>

<section id="contact" class="mist">
 <div class="wrap contact">
  <div>
   <h2>Send us a message</h2>
   <p class="muted">Write in English or Hindi. We reply within 24 hours on working days.</p>
   {contact_info(g)}
  </div>
  {g["contact_form"]("form", "Homepage")}
 </div>
</section>'''
    faq = g["faq_node"]("/", HOME_FAQS)
    g["page"]("/", "Webkosh Technologies: Websites, Zoho & WhatsApp Automation, Assam",
              "Webkosh Technologies builds business websites and sets up Zoho, CRM and WhatsApp replies for small businesses. Based in Assam. Websites from ₹5,000.",
              body, crumbs=None, graph=[faq], priority="1.0", home=True)


# ---------- PRICING ----------
PRICING_FAQS = [
    ("Why do the prices say “onwards”?", "Because the number of pages, integrations and languages changes the work. After a short call you get a fixed price in writing, and that price does not change unless you change the scope."),
    ("What is not included in these prices?", "Domain, hosting, CRM licences, AI usage and WhatsApp message charges are paid at the provider's actual price. We tell you the expected amount before you pay anything."),
    ("When do I pay?", "Usually 50% to start, 40% when you approve the work and 10% at launch."),
    ("Can I start small and add more later?", "Yes. Many projects can begin with a website and add CRM or WhatsApp automation later, without rebuilding the site."),
]


def build_pricing(g):
    rows = "".join(f'<tr><th scope="row"><a href="/services/{s["slug"]}/">{esc(s["name"])}</a></th><td>{s["price"][0]}</td><td>{s["price"][1]}</td><td>{esc(s["price"][2])}</td></tr>' for s in SERVICES)
    body = hero("", "Website, CRM and automation pricing",
                "Starting prices for the work people ask us for most. Your final quote is fixed and written down before we begin.") + \
        plans_html(g, full=True) + f'''
<section class="ruled"><div class="wrap">
 <div class="head"><h2>Starting price by service</h2></div>
 <div class="tbl"><table><thead><tr><th>Service</th><th>India</th><th>International</th><th>What it covers</th></tr></thead><tbody>{rows}</tbody></table></div>
 <p class="note">Comparing quotes? Read <a href="/blog/website-cost-india/">what a business website costs in India</a> and where people overpay.</p>
</div></section>
''' + g["faq_html"]([(q, f"<p>{a}</p>") for q, a in PRICING_FAQS], "Pricing questions") + g["cta_band"]("Get a fixed quote", "Tell us what you need. You will have a written price before any work starts.")
    g["page"]("/pricing/", "Website, CRM & WhatsApp Automation Pricing | Webkosh",
              "Clear starting prices: business websites from ₹5,000 / $199, website + CRM + WhatsApp from ₹24,999 / $499, custom AI assistants from ₹44,999 / $999.",
              body, crumbs=[("Home", "/"), ("Pricing", "/pricing/")], active="pricing",
              graph=[g["faq_node"]("/pricing/", PRICING_FAQS)], priority="0.9")


# ---------- LOCAL LANDING PAGE ----------
ASSAM_FAQS = [
    ("How much does a business website cost in Assam?", "Our Launch plan starts at ₹5,000 for a 5–7 page website with a WhatsApp button, enquiry form, Google Business Profile setup and basic SEO. Domain and hosting are billed at actual cost."),
    ("Do we need to meet in person?", "No. Planning, reviews and training happen over phone, video call and WhatsApp, so it makes no difference which district you are in."),
    ("How long will it take?", "Usually 7 to 14 working days after we receive your text, photos and logo. If you do not have text ready, we can write it from a short interview."),
    ("Will my business appear on Google Maps?", "We set up or correct your Google Business Profile as part of the Launch plan. Google decides verification and ranking, and results depend on your competition and reviews."),
]


def build_assam(g):
    path = "/website-development-assam/"
    body = hero("", "Website development company in Assam",
                "We build websites for clinics, coaching centres, shops, builders and service firms across Assam. Your customers can find you on Google, see what you offer and message you on WhatsApp in one tap.",
                f'''<div class="cta-row"><a href="{g["wa_link"]("Hi Webkosh, I need a website for my business in Assam.")}" target="_blank" rel="noopener" class="btn btn-p">{icon("whatsapp", 20)} Ask on WhatsApp</a>
 <a href="tel:+919395971997" class="btn btn-g">Call +91 93959 71997</a></div><p class="from">Websites from <b>₹5,000</b></p>''') + f'''
<section><div class="wrap split">
 <article class="article">
  <h2>What a local business website has to do</h2>
  <p>Most people will open your site on a phone, often on a patchy connection, after searching for a service near them. They want four things: what you do, what it costs, where you are and how to reach you. We put those first and keep the pages light, so they open without a wait.</p>
  <h2>What you get</h2>
  <ul class="checklist">
   <li>5–7 pages written in plain language, with help on the text</li>
   <li>WhatsApp and call buttons on every page</li>
   <li>Google Business Profile set up with correct hours, services and photos</li>
   <li>Page titles, sitemap and Search Console set up so Google can find you</li>
   <li>Domain registered in your name, not ours</li>
   <li>One month of free support after launch</li>
  </ul>
  <h2>Where we work</h2>
  <p>Webkosh is based in Assam. We work with businesses anywhere in the state, including Guwahati, Dibrugarh, Jorhat, Silchar, Tezpur, Nagaon and Tinsukia, and in the rest of the Northeast. Calls, previews and training all happen online, Friday to Wednesday, 10 AM to 7 PM (Thursday closed).</p>
  <h2>When a website is not enough</h2>
  <p>If you already get enquiries but lose track of them, start with <a href="/services/crm-setup/">CRM setup</a>. If customers message after you close, look at <a href="/services/whatsapp-business-api/">WhatsApp auto-replies</a>. If people nearby cannot find you, begin with your <a href="/services/seo-google-business-profile/">Google Business Profile</a>.</p>
 </article>
 {g["contact_form"]("form", "Assam page")}
</div></section>
{samples_grid("What your website could look like")}
<section class="ruled"><div class="wrap"><div class="head"><h2>Set up for your kind of business</h2></div>{ind_tiles()}</div></section>
''' + g["faq_html"]([(q, f"<p>{a}</p>") for q, a in ASSAM_FAQS], "Questions from local businesses") + \
        g["related_posts"](["website-cost-india", "google-business-profile-checklist", "whatsapp-60-second-reply"], "Read before you choose a developer")
    service = {"@type": "Service", "@id": g["url"](path) + "#service", "name": "Website development in Assam",
               "serviceType": "Website development", "provider": {"@id": g["ORG_ID"]}, "url": g["url"](path),
               "areaServed": [{"@type": "State", "name": "Assam"}] + [{"@type": "City", "name": n} for n in ("Guwahati", "Dibrugarh", "Jorhat", "Silchar", "Tezpur", "Nagaon", "Tinsukia")],
               "offers": {"@type": "Offer", "priceCurrency": "INR", "price": "5000", "url": g["url"](path)}}
    g["page"](path, "Website Development Company in Assam, from ₹5,000 | Webkosh",
              "Mobile-first business websites in Guwahati and across Assam, with WhatsApp enquiries and Google Business Profile setup. From ₹5,000, live in 7–14 working days.",
              body, crumbs=[("Home", "/"), ("Services", "/services/"), ("Website development in Assam", path)], active="services",
              graph=[service, g["faq_node"](path, ASSAM_FAQS)], priority="0.9")


def contact_info(g):
    return f'''<div class="cinfo">
 <a href="{g["wa_link"]("Hi Webkosh, I would like to discuss a project.")}" target="_blank" rel="noopener"><span>{icon("whatsapp", 20)}</span><div>WhatsApp<small>+91 93959 71997</small></div></a>
 <a href="tel:+919395971997"><span>{icon("phone", 20)}</span><div>Call<small>+91 93959 71997</small></div></a>
 <a data-mail-link href="mailto:{EMAIL}"><span>{icon("mail", 20)}</span><div>Email<small data-mail-text>{EMAIL}</small></div></a>
 <div class="citem"><span>{icon("clock", 20)}</span><div>Working hours<small>Fri – Wed, 10:00 AM – 7:00 PM IST (Thu closed)</small></div></div>
 <div class="citem"><span>{icon("pin", 20)}</span><div>Location<small>Assam, India · serving Northeast India, pan-India, UAE, UK, US &amp; Europe</small></div></div>
</div>
<div class="social-ic">{"".join(f'<a href="{u}" target="_blank" rel="noopener me" aria-label="{n}">{icon(ic, 18)}</a>' for n, u, ic in SOCIAL)}</div>'''


def hero(eyebrow, h1, lead, ctas=""):
    h1 = h1.rstrip(".")
    # eyebrow is kept in the signature for existing callers but no longer shown
    return f'''<section class="page-hero">
 <div class="wrap">
  <h1>{h1}</h1>
  <p class="lead">{lead}</p>
  {ctas}
 </div>
</section>'''


# ---------- ABOUT ----------
def build_about(g):
    teams = [("monitor", "Websites", "Business sites and online stores, in plain code, WordPress, Shopify or Next.js."),
             ("palette", "Design", "Website and app screens in Figma, logos and basic brand guidelines."),
             ("grid", "Zoho and CRM", "Zoho CRM, Books, Desk, Creator and Flow, Deluge scripts, HubSpot and small custom CRMs."),
             ("bot", "WhatsApp and AI", "Official WhatsApp Business API, chat assistants in English and Hindi, and automations in n8n or Make.")]
    team_cards = "".join(f'<div class="card"><div class="icon">{icon(i, 22)}</div><h3>{t}</h3><p>{p}</p></div>' for i, t, p in teams)
    stack = ["Zoho One", "Zoho CRM", "Zoho Books", "Zoho Creator", "Zoho Desk", "Zoho Flow", "Figma", "OpenAI", "Claude",
             "Gemini", "n8n", "Make", "Zapier", "HubSpot", "WhatsApp Cloud API", "Supabase", "Next.js", "WordPress",
             "Shopify", "Cloudflare", "Google Workspace"]
    body = hero("About us", 'About Webkosh',
                "We are a small technology company in Assam. We build websites, set up Zoho and CRMs, and automate WhatsApp replies for businesses in India and abroad.") + f'''
<section class="tight">
 <div class="wrap">
  <div class="split">
   <div class="article">
    <h2>Why we started Webkosh</h2>
    <p>We kept seeing the same thing. A good business, with real demand, losing customers because the website looked old, the CRM was half set up, and messages that came at night were answered the next afternoon.</p>
    <p>The website, the CRM and WhatsApp are often handled by three different people who never talk to each other. We do all three, so a message from your website reaches your CRM and gets a reply on WhatsApp without anyone copying it across.</p>
    <p>“Kosh” is Hindi for treasury. That is where the name comes from.</p>
   </div>
   <div class="facts">
    <div><b>Assam, India</b><span>Clients in India and abroad</span></div>
    <div><b>Friday to Wednesday</b><span>10 AM to 7 PM IST (Thursday closed)</span></div>
    <div><b>English and Hindi</b><span>Calls, chat and training</span></div>
   </div>
  </div>
 </div>
</section>

<section class="tight">
 <div class="wrap">
  <div class="head"><h2>What we work on</h2></div>
  <div class="grid-2">{team_cards}</div>
 </div>
</section>

<section class="tight">
 <div class="wrap">
  <div class="head"><h2>Who you will speak to</h2></div>
  <div class="member">{founder_photo("photo sm")}<div><h3>Sanjay Kumar Singh</h3><div class="role">Founder, Webkosh Technologies</div><p>Sanjay started Webkosh after years of working with customers and running business relationships. He leads client meetings and partnerships, and makes sure what we promise on a call actually gets delivered. You speak to him directly, not to a sales team.</p>
  <div class="social-ic"><a href="https://www.linkedin.com/company/webkoshtechnologies" target="_blank" rel="noopener" aria-label="LinkedIn">{icon("linkedin", 18)}</a><a href="{g["wa_link"]("Hi Sanjay, I would like to discuss a project.")}" target="_blank" rel="noopener" aria-label="WhatsApp">{icon("whatsapp", 18)}</a></div></div></div>
 </div>
</section>

<section class="tight">
 <div class="wrap">
  <div class="head"><h2>Tools we use</h2><p>We pick what suits your budget. The accounts stay in your name.</p></div>
  <div >{g["tags"](stack)}</div>
 </div>
</section>
''' + g["cta_band"]()
    about = {"@type": "AboutPage", "@id": g["url"]("/about/") + "#webpage", "url": g["url"]("/about/"),
             "name": "About Webkosh Technologies", "isPartOf": {"@id": g["WEBSITE_ID"]}, "about": {"@id": g["ORG_ID"]},
             "mainEntity": {"@id": g["ORG_ID"]}, "breadcrumb": {"@id": g["url"]("/about/") + "#breadcrumb"}}
    g["page"]("/about/", "About Webkosh Technologies, Assam | Founder Sanjay Kumar Singh",
              "Meet Webkosh Technologies: a small technology company in Assam building websites, Zoho and CRM setups and WhatsApp automation. Run by founder Sanjay Kumar Singh.",
              body, crumbs=[("Home", "/"), ("About", "/about/")], active="about", graph=[about], priority="0.7")


# ---------- CONTACT ----------
def build_contact(g):
    faqs = [("How quickly will you reply?", "Within 24 hours on working days, usually much sooner. WhatsApp is the fastest way to reach us."),
            ("Is the first call really free?", "Yes. The 30-minute discovery call is free and there is no obligation to sign up."),
            ("What should I prepare for the call?", "Just tell us where your enquiries come from today, who replies to them and what you would like to fix. Screenshots of your current website or forms help.")]
    body = hero("Contact", 'Contact us',
                "Tell us a little about your business. We reply within 24 hours with practical ideas, free, with no pressure to sign up.") + f'''
<section class="tight" style="padding-top:0">
 <div class="wrap">
  <div class="contact">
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
    g["page"]("/contact/", "Contact Webkosh Technologies | Book a Free Call",
              "Contact Webkosh Technologies on WhatsApp (+91 93959 71997), email or the enquiry form. Free 30-minute call for websites, CRM, WhatsApp API and AI automation.",
              body, crumbs=[("Home", "/"), ("Contact", "/contact/")], active="contact",
              graph=[cp, g["faq_node"]("/contact/", faqs)], priority="0.8")


# ---------- SERVICES ----------
def build_services(g):
    body = hero("Services", 'Services and starting prices',
                "Pick one service or connect several. Every project starts with a free call and a fixed written quote.") + f'''
<section class="tight" style="padding-top:0"><div class="wrap">{rate_card()}</div></section>
{voice_crm(g)}
{plans_html(g)}
{g["cta_band"]()}'''
    items = {"@type": "ItemList", "@id": g["url"]("/services/") + "#list", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": g["url"](f"/services/{s['slug']}/"), "name": s["name"]}
        for i, s in enumerate(SERVICES)]}
    g["page"]("/services/", "Services: Websites, Zoho, CRM, WhatsApp API & AI | Webkosh",
              "UI/UX design, website development, Zoho One & all Zoho apps, AI chatbots, CRM setup, WhatsApp API and global SEO. Fixed quotes in USD, INR, AED, GBP & EUR.",
              body, crumbs=[("Home", "/"), ("Services", "/services/")], active="services", graph=[items], priority="0.9")

    for s in SERVICES:
        path = f"/services/{s['slug']}/"
        inr, usd, plan = s["price"]
        probs = "".join(f"<li>{esc(p)}</li>" for p in s["problems"])
        feats = "".join(f'<div class="card"><div class="icon">{icon(i, 22)}</div><h3>{esc(t)}</h3><p>{esc(p)}</p></div>' for i, t, p in s["features"])
        proc = "".join(f'<div class="step"><h3>{esc(t)}</h3><p>{esc(p)}</p></div>' for t, p in s["process"])
        inds = "".join(f'<a href="/industries/{x}/" class="ind-t">{icon(IND[x]["icon"], 22)}<b>{esc(IND[x]["name"])}</b><span>{esc(IND[x]["short"])}</span></a>' for x in s["industries"])
        cases = [c for c in CASES if s["slug"] in c["services"]][:2]
        case_html = ""
        if cases:
            case_html = f'''<section class="tight"><div class="wrap"><div class="head"><h2>See it in a real workflow.</h2></div>
<div class="grid-2">{"".join(g["case_card"](c) for c in cases)}</div></div></section>'''
        ctas = f'''<div class="cta-row">
 <a href="/contact/?service={s['slug']}" class="btn btn-p">Get a fixed quote</a>
 <a href="{g["wa_link"]("Hi Webkosh, I am interested in " + s["name"] + ".")}" target="_blank" rel="noopener" class="btn btn-g">{icon("whatsapp", 18)} Ask on WhatsApp</a>
</div>
<p class="from">Starting from <b>{inr}</b> / {usd}, {esc(plan)}</p>'''
        body = hero(esc(s["eyebrow"]), s["h1"], esc(s["lead"]), ctas) + f'''
<section class="tight" style="padding-top:10px">
 <div class="wrap">
  <div class="pain"><div><h2 class="h-sm">Problems we fix</h2></div><ul class="x-list">{probs}</ul></div>
 </div>
</section>
{samples_grid() if s["slug"] in ("website-development", "ui-ux-design") else ""}
<section class="tight">
 <div class="wrap">
  <div class="head"><h2>What you get with {esc(s["name"])}.</h2></div>
  <div class="grid-3">{feats}</div>
 </div>
</section>
<section class="tight">
 <div class="wrap">
  <div class="head"><h2>How the project runs.</h2></div>
  <div class="steps">{proc}</div>
  <div  style="margin-top:34px"><p class="muted small">Tools we commonly use:</p>{g["tags"](s["stack"])}</div>
 </div>
</section>
{case_html}
<section class="tight">
 <div class="wrap">
  <div class="head"><h2>Built for businesses like yours.</h2></div>
  <div class="ind ind-4">{inds}</div>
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
    body = hero("Industries", 'Automation built around how your industry works.',
                "Clinics, coaching institutes, real estate and CA firms each lose enquiries in different places. We build around those exact moments.") + f'''
<section class="tight" style="padding-top:0"><div class="wrap">{ind_tiles()}</div></section>
{g["cta_band"]("Don't see your industry?", "We also work with restaurants, D2C brands, schools, manufacturers and traders. Tell us how your enquiries come in.")}'''
    items = {"@type": "ItemList", "@id": g["url"]("/industries/") + "#list", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": g["url"](f"/industries/{s['slug']}/"), "name": s["name"]}
        for i, s in enumerate(INDUSTRIES)]}
    g["page"]("/industries/", "Automation for Clinics, Coaching, Real Estate & CA Firms | Webkosh",
              "WhatsApp automation, CRM and websites tailored for clinics, coaching institutes, real estate developers, CA firms, D2C brands and schools across India.",
              body, crumbs=[("Home", "/"), ("Industries", "/industries/")], active="industries", graph=[items], priority="0.8")

    for s in INDUSTRIES:
        path = f"/industries/{s['slug']}/"
        bt, bl = s["before"]
        at, al = s["after"]
        stack = "".join(f'<div class="card"><div class="icon">{icon(i, 22)}</div><h3>{esc(t)}</h3><p>{esc(p)}</p></div>' for i, t, p in s["stack"])
        svcs = "".join(f'<a href="/services/{x}/" class="svc-link">{icon(SVC[x]["icon"], 20)}<span><b>{esc(SVC[x]["name"])}</b><small>{esc(SVC[x]["short"])}</small></span>{icon("arrow", 16)}</a>' for x in s["services"])
        case_html = ""
        if s["case"]:
            c = CASE[s["case"]]
            case_html = f'''<section class="tight"><div class="wrap"><div class="feature-case">
 <div><h2 class="h-sm">{esc(c["title"])}</h2><p class="muted">{esc(c["summary"])}</p>
 <a href="/case-studies/{c["slug"]}/" class="btn btn-g">See the sample project</a></div>
 {g["chat_mock"](c["chat"], "WhatsApp chat, " + c["industry"].lower())}
</div></div></section>'''
        ctas = f'''<div class="cta-row">
 <a href="{g["wa_link"](s["wa"])}" target="_blank" rel="noopener" class="btn btn-p">{icon("whatsapp", 18)} Discuss on WhatsApp</a>
 <a href="/#demo" class="btn btn-g">{icon("bot", 18)} Try the live AI demo</a>
</div>'''
        body = hero(esc(s["eyebrow"]), s["h1"], esc(s["lead"]), ctas) + f'''
<section class="tight" style="padding-top:10px">
 <div class="wrap">
  <div class="grid-2">
   <div class="card ba-card before"><p class="ba-l">Before</p><h3>{esc(bt)}</h3><ul class="x-list">{"".join(f"<li>{esc(x)}</li>" for x in bl)}</ul></div>
   <div class="card ba-card after"><p class="ba-l">After</p><h3>{esc(at)}</h3><ul class="checklist">{"".join(f"<li>{esc(x)}</li>" for x in al)}</ul></div>
  </div>
 </div>
</section>
<section class="tight">
 <div class="wrap">
  <div class="head"><h2>{esc(s["stack_head"])}</h2></div>
  <div class="grid-3">{stack}</div>
 </div>
</section>
{case_html}
<section class="tight">
 <div class="wrap">
  <div class="head"><h2>Services used in this setup.</h2></div>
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
               "Business names and figures are illustrative, and the numbers shown are what the build is designed to achieve, "
               "not a guarantee. Ask us for references from live projects.")


def build_cases(g):
    body = hero("Case studies", 'Sample projects',
                "Worked examples of the systems we build, with the problem, the steps and the time each one takes.") + f'''
<section class="tight" style="padding-top:0">
 <div class="wrap">
  <p class="disclaimer">{icon("info", 16)} {SAMPLE_NOTE}</p>
  <div class="grid-2">{"".join(g["case_card"](c) for c in CASES)}</div>
 </div>
</section>
{g["cta_band"]("Need something like this?", "Tell us where your enquiries get stuck. We will map the workflow on a free call.")}'''
    items = {"@type": "ItemList", "@id": g["url"]("/case-studies/") + "#list", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": g["url"](f"/case-studies/{c['slug']}/"), "name": c["title"]}
        for i, c in enumerate(CASES)]}
    cp = {"@type": "CollectionPage", "@id": g["url"]("/case-studies/") + "#webpage", "url": g["url"]("/case-studies/"),
          "name": "Sample projects by Webkosh Technologies", "isPartOf": {"@id": g["WEBSITE_ID"]},
          "breadcrumb": {"@id": g["url"]("/case-studies/") + "#breadcrumb"}, "mainEntity": {"@id": g["url"]("/case-studies/") + "#list"}}
    g["page"]("/case-studies/", "Sample Projects: WhatsApp, CRM & AI Automation | Webkosh",
              "Sample projects showing how we build WhatsApp booking, admission CRMs, real estate lead qualification and COD order confirmation, step by step.",
              body, crumbs=[("Home", "/"), ("Sample projects", "/case-studies/")], active="cases", graph=[cp, items], priority="0.9")

    for c in CASES:
        path = f"/case-studies/{c['slug']}/"
        chal = "".join(f"<p>{esc(p)}</p>" for p in c["challenge"])
        goals = "".join(f"<li>{esc(x)}</li>" for x in c["goals"])
        sol = "".join(f'<li><b>{esc(t)}</b><span>{esc(p)}</span></li>' for t, p in c["solution"])
        tg = "".join(f'<div ><b>{esc(v)}</b><span>{esc(l)}</span></div>' for v, l in c["targets"])
        svcs = "".join(f'<a href="/services/{x}/" class="svc-link">{icon(SVC[x]["icon"], 20)}<span><b>{esc(SVC[x]["name"])}</b><small>{esc(SVC[x]["short"])}</small></span>{icon("arrow", 16)}</a>' for x in c["services"])
        ind_link = f'<a href="/industries/{c["industry_slug"]}/">{esc(c["industry"])}</a>' if c["industry_slug"] else esc(c["industry"])
        others = [x for x in CASES if x["slug"] != c["slug"]][:2]
        body = f'''<section class="page-hero case-hero">
 <div class="wrap">
  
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
  <p class="disclaimer">{icon("info", 16)} {SAMPLE_NOTE}</p>
  <div class="case-grid">
   <article class="article">
    <h2>The challenge</h2>{chal}
    <h2>Goals</h2><ul class="checklist">{goals}</ul>
    <h2>What we build</h2><ol class="sol-list">{sol}</ol>
    <h2>Key takeaway</h2><div class="callout">{esc(c["lesson"])}</div>
   </article>
   <aside class="case-side">{g["chat_mock"](c["chat"], "WhatsApp chat, " + c["industry"].lower())}</aside>
  </div>
 </div>
</section>
<section class="tight">
 <div class="wrap">
  <div class="head"><h2>What the system is designed to do.</h2></div>
  <div class="targets">{tg}</div>
 </div>
</section>
<section class="tight">
 <div class="wrap">
  <div class="head"><h2>The services behind this build.</h2></div>
  <div class="svc-links">{svcs}</div>
 </div>
</section>
<section class="tight">
 <div class="wrap">
  <div class="head"><h2>Other sample projects</h2></div>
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
                  crumbs=[("Home", "/"), ("Sample projects", "/case-studies/"), (c["title"].split(" for ")[0], path)],
                  active="cases", graph=[art], og_type="article", priority="0.8")


# ---------- BLOG ----------
def build_blog(g):
    cats = sorted({p["category"] for p in POSTS})
    chips = '<button type="button" class="chip act" data-filter="all">All</button>' + "".join(
        f'<button type="button" class="chip" data-filter="{esc(c)}">{esc(c)}</button>' for c in cats)
    feat = POSTS[0]
    cards = "".join(g["post_card"](p).replace('class="post-card"', f'class="post-card" data-cat="{esc(p["category"])}"', 1) for p in POSTS[1:])
    body = hero("Blog", 'Practical guides for business owners',
                "Straight answers on website cost, WhatsApp rules, CRMs, AI chatbots and getting found on Google.") + f'''
<section class="tight" style="padding-top:0">
 <div class="wrap">
  <a href="/blog/{feat["slug"]}/" class="featured">
   <div><span class="post-meta">{esc(feat["category"])}, {feat["read"]} min read</span><h2>{esc(feat["title"])}</h2><p class="muted">{esc(feat["excerpt"])}</p><span class="read-more">Read the guide</span></div>
  </a>
  <div class="filters" role="group" aria-label="Filter articles by topic">{chips}</div>
  <div class="grid-3" data-post-grid>{cards}</div>
 </div>
</section>
{g["cta_band"]("Prefer to talk it through?", "Send us your question on WhatsApp. We answer in plain language, usually the same day.")}'''
    blog = {"@type": "Blog", "@id": g["url"]("/blog/") + "#blog", "name": "Webkosh Technologies Blog", "url": g["url"]("/blog/"),
            "publisher": {"@id": g["ORG_ID"]}, "inLanguage": "en",
            "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": g["url"](f"/blog/{p['slug']}/"),
                          "datePublished": g["PUBLISHED_DATE"]} for p in POSTS]}
    g["page"]("/blog/", "Guides on WhatsApp, CRM, Websites & Local SEO | Webkosh",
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
  
  <h1>{esc(p["title"])}</h1>
  <p class="lead">{esc(p["lead"])}</p>
  <div class="byline"><div><b>Sanjay Kumar Singh</b><span>Founder, Webkosh. <time datetime="{g["PUBLISHED_DATE"]}">9 December 2026</time>, {p["read"]} min read</span></div></div>
 </div>
</section>
<section class="tight" style="padding-top:0">
 <div class="wrap post-grid">
  <aside class="toc"><p>On this page</p><ol>{toc}{'<li><a href="#faq">FAQ</a></li>' if faqs else ''}</ol><div class="share"><span>Share</span>{share}</div></aside>
  <article class="article">
   {p["body"]}
   {faq_block}
   <div class="author-box"><div><b>Written by Sanjay Kumar Singh</b><p>Founder of Webkosh Technologies. Works with clinics, coaching institutes, real estate and service businesses on websites, CRMs and WhatsApp automation. <a href="/about/">About Webkosh</a></p></div></div>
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
    body = f'''<section class="page-hero ">
 <div class="wrap">
  
  <h1>This page went cold.</h1>
  <p class="lead">The page you are looking for has moved or does not exist. Try one of these instead, or ask our assistant.</p>
  <div class="cta-row"><a href="/" class="btn btn-p">Go to homepage</a><a href="/blog/" class="btn btn-g">Read the blog</a><a href="/contact/" class="btn btn-g">Contact us</a></div>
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
    write("/.htaccess", f'''# Webkosh Technologies, clean URLs and permanent redirects (Apache / LiteSpeed)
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

> {ORG_DESC}

- Website: {site}/
- Headquarters: Assam, India
- Global Service Regions: Worldwide, India, United States, United Kingdom, United Arab Emirates, Saudi Arabia, Qatar, Singapore, Australia, Canada, Germany & Europe
- Zoho Suite Expertise: Zoho One, Zoho CRM, Zoho Bigin, Zoho Books, Zoho Inventory, Zoho Desk, Zoho SalesIQ, Zoho Creator, Zoho Flow, Zoho Projects, Zoho People, Zoho Campaigns, Zoho Mail & Deluge scripting
- Founder: Sanjay Kumar Singh
- Email: {EMAIL}
- WhatsApp / Phone: +91 93959 71997
- Hours: Mon–Sat, 10:00 AM – 7:00 PM IST (overlaps UAE/Gulf, UK/Europe & APAC business hours)
- Currencies Accepted: USD, INR, AED, GBP, EUR
- Pricing: Launch website from $199 / ₹5,000; UI/UX Design from $249 / ₹11,999; Growth (Website + Zoho/CRM + WhatsApp automation) from $499 / ₹24,999; AI Custom from $999 / ₹44,999

## Services
{svc}

## In development (not yet available)
- AI Voice CRM: a CRM by Webkosh that is used by speaking. Not on sale yet.

## Industries
{ind}

## Sample projects
{cs}

## Blog
{bl}

## Company
- [About]({site}/about/)
- [Contact]({site}/contact/)
- [Pricing]({site}/pricing/)
- [Website development in Assam]({site}/website-development-assam/)
- [Live English + Hindi AI demo]({site}/#demo)
- [Full profile (llms-full.txt)]({site}/llms-full.txt)
- [Privacy Policy]({site}/privacy-policy/)
- [Terms of Service]({site}/terms/)
''')
    full = [f"# Webkosh Technologies, Complete Business & Service Profile\n\n## Overview\n{ORG_DESC} Founded by Sanjay Kumar Singh. Website: {site}/\n",
            f"## What we do\n- UI/UX & Brand Design: Figma UI/UX, landing pages, SaaS dashboards, brand identity.\n- Website & Full-Stack Engineering: Next.js, React, WordPress, Shopify, high-PageSpeed static & web apps.\n- Zoho All-Apps & CRM: Full Zoho One ecosystem (Zoho CRM, Bigin, Books, Inventory, Desk, SalesIQ, Creator, Flow, Projects, People, Campaigns, Mail, Deluge scripting), HubSpot & custom CRMs.\n- AI & WhatsApp Automation: Custom AI agents, RAG chatbots (English & Hindi), official WhatsApp Business API, n8n/Make workflows.\n- SEO & Growth: Technical SEO, International SEO, schema markup, Google Business Profile & AI search (GEO) readiness.\n",
            f"## Contact & Global Coverage\n- Email: {EMAIL}\n- Phone / WhatsApp: +91 93959 71997\n- Hours: Mon–Sat, 10:00 AM – 7:00 PM IST\n- Headquarters: Assam, India\n- Regions Served: Worldwide, India, United States, United Kingdom, United Arab Emirates, Saudi Arabia, Qatar, Singapore, Australia, Canada, Germany and Europe\n- Currencies: USD, INR, AED, GBP, EUR\n",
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
        "background_color": "#ffffff", "theme_color": "#123d2f",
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
