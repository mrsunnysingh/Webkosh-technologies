# Webkosh Technologies

Official marketing website for **Webkosh Technologies** — a family-run tech studio in India building business websites, CRM systems, WhatsApp Business API workflows, and AI automations for growing businesses.

**Website:** [webkoshtechnologies.com](https://webkoshtechnologies.com/)

---

## Overview

This repository contains the production static website for Webkosh Technologies. It is built as a fast, zero-dependency, single-page site designed to load quickly on mobile connections while providing clear service details, transparent pricing, and direct enquiry channels.

### Key Features

- **Zero-Build Architecture:** Pure HTML5, CSS3, and vanilla JavaScript in a single `index.html` file with no bundler or runtime dependencies.
- **Interactive UI:** Animated enquiry-to-WhatsApp workflow visual, rotating hero headline, scroll-reveal animations, and card spotlight hover effects.
- **INR / USD Pricing Toggle:** Instant currency switcher across Launch, Growth, and AI Custom plans.
- **Enquiry Form & Direct Channels:** Asynchronous form submission via FormSubmit with honeypot spam protection, validation, and WhatsApp fallback.
- **SEO & Structured Data:** Open Graph tags, Twitter/X cards, canonical URL, inline SVG favicon, and JSON-LD `ProfessionalService` schema markup.
- **Accessibility & Motion Preferences:** Semantic landmarks, ARIA labels, and `prefers-reduced-motion` support.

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
├── index.html        # Complete static website (HTML, CSS, JS, JSON-LD)
├── .gitignore        # Excludes local notes, OS artifacts, and editor configs
├── .gitattributes    # Enforces consistent line endings
└── README.md         # Project documentation
```

---

## Local Development

No build step or package installation is required.

1. Clone the repository:
   ```bash
   git clone https://github.com/mrsunnysingh/Webkosh-technologies.git
   cd Webkosh-technologies
   ```
2. Open `index.html` directly in your browser, or serve it with any local static server:
   ```bash
   python -m http.server 8080
   ```
   Then visit `http://localhost:8080`.

---

## Configuration

Contact details and form routing are centralized in the `CONFIG` object inside `index.html`:

```javascript
const CONFIG = {
  whatsapp: "919395971997",
  email: "webkoshtechnologies@gmail.com",
  formEndpoint: "https://formsubmit.co/ajax/webkoshtechnologies@gmail.com",
  ccEmail: "sunnysinghauli@gmail.com"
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
- **Email:** [webkoshtechnologies@gmail.com](mailto:webkoshtechnologies@gmail.com)
- **WhatsApp / Phone:** +91 93959 71997
- **Social:** [Instagram (@webkosh615)](https://www.instagram.com/webkosh615/) · [X (@webkosh615)](https://x.com/webkosh615) · [Facebook](https://www.facebook.com/people/Webkosh-Ji/pfbid0e6swZLNbRLexovWpdt29cy23n7V7QUBYfj8YLwQiXTy2Xdm6TSYJQPAWkHpVPLgal/)

---

© Webkosh Technologies. All rights reserved.
