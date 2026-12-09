# Webkosh Technologies

Official marketing website for **Webkosh Technologies** — a tech studio in Assam, India building business websites, CRM systems, WhatsApp Business API workflows, and AI automations for growing businesses.

**Website:** [webkoshtechnologies.com](https://webkoshtechnologies.com/)

---

## Overview

This repository contains the production static website for Webkosh Technologies. Built with zero build tools or runtime frameworks for fast mobile loading, clear service positioning, interactive product demos, and industry-specific landing pages.

### Key Features

- **Zero-Build Architecture:** Pure HTML5, CSS3, and vanilla JavaScript with deferred script loading (`defer`) and zero blocking third-party bundles.
- **Interactive AI & WhatsApp Bot Demo:** Built-in English and Hindi (`हिंदी`) interactive assistant both inline on the homepage and as a floating chat widget.
- **Sample Builds (Before vs. After):** Visual workflow previews for healthcare clinics, coaching institutes, and real estate lead qualification.
- **Dedicated Industry Landing Pages:** Tailored pages for Clinics & Hospitals, Coaching Institutes, Real Estate, and CA & Tax Firms.
- **Resources & SEO Guides:** Playbooks on 60-second WhatsApp lead response, Indian SMB CRM comparisons, and official WhatsApp Business API setup.
- **INR / USD Pricing Toggle:** Instant currency switcher across Launch, Growth, and AI Custom plans.
- **SEO, GEO & Legal Readiness:** `sitemap.xml`, `robots.txt` (Googlebot, Bingbot & AI crawlers), `llms.txt`, `llms-full.txt`, rich JSON-LD (`Organization`, `WebSite`, `FAQPage`, `Service`, `Article`, `BreadcrumbList`), Open Graph/X image cards, Privacy Policy, and Terms of Service.
- **Optional Analytics Hooks:** Clean slot in `assets/app.js` for GA4, Meta Pixel, and LinkedIn Insight Tag IDs.

---

## Tech Stack

- **Markup & Styling:** HTML5, CSS3 (Custom Properties, Grid, Flexbox, CSS Animations)
- **Interactivity:** Vanilla JavaScript (ES6+, IntersectionObserver, Fetch API)
- **Typography:** [Syne](https://fonts.google.com/specimen/Syne) & [Manrope](https://fonts.google.com/specimen/Manrope) via Google Fonts
- **Form Handling:** [FormSubmit](https://formsubmit.co/)

---

## Repository Structure

Pages are generated as `folder/index.html`, so every URL is clean (no `.html`):

```text
/                         Homepage (services, case studies, live AI bot, pricing, blog, contact)
/services/<slug>/         5 service pages
/industries/<slug>/       4 industry pages
/case-studies/<slug>/     4 case studies
/blog/<slug>/             8 blog articles
/about/  /contact/  /privacy-policy/  /terms/  /404.html
```

Old `.html` URLs (e.g. `/resources/whatsapp-60-second-reply.html`) redirect to the new clean URLs via
`.htaccess` (Apache/Hostinger/cPanel), `_redirects` (Netlify/Cloudflare Pages) and small redirect files
that work on any static host.

## Editing content

All pages are generated from `_build/`:

- `_build/data_services.py` — services and industries
- `_build/data_cases.py` — case studies
- `_build/data_posts.py` — blog posts
- `_build/content.py` — page layouts, homepage, sitemap, robots, llms.txt
- `_build/icons.py` — SVG icon set (no emojis)

After editing, run `python3 _build/build.py` from the repository root and upload the whole folder
(the `_build/` folder does not need to be uploaded).

## Configuration

Contact details, FormSubmit endpoints, and analytics IDs are centralized in `assets/app.js`:

```javascript
const CONFIG = {
  whatsapp: "919395971997",
  email: "info@webkoshtechnologies.com",
  formEndpoint: "https://formsubmit.co/ajax/info@webkoshtechnologies.com", // confirm FormSubmit activation email once
  ccEmail: "sunnysinghauli@gmail.com",
  analytics: {
    ga4Id: "",            // e.g. "G-XXXXXXXXXX"
    metaPixelId: "",      // e.g. "123456789012345"
    linkedinPartnerId: "" // e.g. "1234567"
  }
};
```

---

## Deployment

### Vercel (recommended)

`vercel.json` already sets trailing-slash URLs, 301 redirects for old `.html` links and cache headers.
`.vercelignore` keeps `_build/`, `.htaccess` and `_redirects` out of the deployment.

1. Push this folder to GitHub.
2. In Vercel: **Add New → Project → Import** the repository.
3. Framework Preset: **Other**. Build Command: *empty*. Output Directory: `.` (root). Deploy.
4. **Settings → Domains:** add `www.webkoshtechnologies.com` and `webkoshtechnologies.com`,
   and set the apex domain to **redirect to www** (the site's canonical host).
5. Add the DNS records Vercel shows for each domain at your domain registrar.

### Other hosts

- **Apache / Hostinger / cPanel** — upload the folder; `.htaccess` handles redirects.
- **Netlify / Cloudflare Pages** — no build command, publish directory `.`; `_redirects` handles redirects.

## Contact

- **Website:** [https://webkoshtechnologies.com/](https://webkoshtechnologies.com/)
- **Email:** [info@webkoshtechnologies.com](mailto:info@webkoshtechnologies.com)
- **WhatsApp / Phone:** +91 93959 71997
- **Location:** Assam, India (Serving Northeast India, Pan-India, UAE, UK, US & Europe)
- **Hours:** Mon – Sat, 10:00 AM – 7:00 PM IST
- **Social:** [LinkedIn](https://www.linkedin.com/company/webkoshtechnologies) · [Instagram (@webkoshtech)](https://www.instagram.com/webkoshtech/) · [X (@webkoshtech)](https://x.com/webkoshtech) · [Facebook (@webkoshtech)](https://www.facebook.com/webkoshtech)

---

© Webkosh Technologies. All rights reserved.
