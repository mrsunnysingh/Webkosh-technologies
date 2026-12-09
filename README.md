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

```text
.
├── index.html                                     # Main landing page
├── privacy-policy.html                            # Privacy policy
├── terms.html                                     # Terms of service
├── sitemap.xml                                    # XML sitemap for Search Console
├── robots.txt                                     # Search & AI crawler directives
├── llms.txt                                       # Concise AI assistant index
├── llms-full.txt                                  # Detailed AI search business profile
├── assets/
│   ├── styles.css                                 # Shared responsive stylesheet
│   ├── app.js                                     # Interactive bot, form, and analytics config
│   ├── logo.png                                   # Brand icon for structured data
│   └── og-image.png                               # Open Graph / social preview image
├── industries/
│   ├── clinics.html                               # Clinics & Hospitals landing page
│   ├── coaching-institutes.html                   # Coaching Institutes landing page
│   ├── real-estate.html                           # Real Estate landing page
│   └── ca-firms.html                              # CA & Tax Firms landing page
├── resources/
│   ├── index.html                                 # Resources & guides hub
│   ├── whatsapp-60-second-reply.html              # Guide: 60-second lead response
│   ├── crm-setup-small-business-india.html        # Guide: HubSpot vs Zoho vs Custom
│   └── whatsapp-business-api-guide.html           # Guide: Official WhatsApp Business API
├── .gitignore                                     # Excludes local notes, OS artifacts, and editor configs
├── .gitattributes                                 # Enforces consistent LF line endings
└── README.md                                      # Project documentation
```

---

## Local Development

No build step or package installation is required.

1. Clone the repository:
   ```bash
   git clone https://github.com/mrsunnysingh/Webkosh-technologies.git
   cd Webkosh-technologies
   ```
2. Serve locally (recommended so relative asset paths and scripts behave identically to production):
   ```bash
   python -m http.server 8080
   ```
   Then open `http://localhost:8080`.

---

## Configuration

Contact details, FormSubmit endpoints, and analytics IDs are centralized in `assets/app.js`:

```javascript
const CONFIG = {
  whatsapp: "919395971997",
  email: "info@webkoshtechnologies.com",
  formEndpoint: "https://formsubmit.co/ajax/info@webkoshtechnologies.com",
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

Because the site is completely static, it can be deployed directly to any static hosting provider:

- **GitHub Pages** — Serve directly from the `main` branch root.
- **Cloudflare Pages / Netlify / Vercel** — Deploy with no build command and `.` as the publish directory.

---

## Contact

- **Website:** [https://webkoshtechnologies.com/](https://webkoshtechnologies.com/)
- **Email:** [info@webkoshtechnologies.com](mailto:info@webkoshtechnologies.com)
- **WhatsApp / Phone:** +91 93959 71997
- **Location:** Assam, India (Serving Northeast India, Pan-India, UAE, UK, US & Europe)
- **Hours:** Mon – Sat, 10:00 AM – 7:00 PM IST
- **Social:** [LinkedIn](https://www.linkedin.com/company/webkoshtechnologies) · [Instagram (@webkoshtech)](https://www.instagram.com/webkoshtech/) · [X (@webkoshtech)](https://x.com/webkoshtech) · [Facebook (@webkoshtech)](https://www.facebook.com/webkoshtech)

---

© Webkosh Technologies. All rights reserved.
