/* Webkosh Technologies, site behaviour, lead forms and WhatsApp AI demo assistant */
(function () {
  "use strict";

  const CONFIG = {
    whatsapp: "919395971997",
    email: "info@webkoshtechnologies.com",
    // FormSubmit AJAX endpoint. After the first submission, confirm the activation email sent to this inbox.
    formEndpoint: "https://formsubmit.co/ajax/info@webkoshtechnologies.com",
    ccEmail: "sunnysinghauli@gmail.com",
    formTimeoutMs: 15000,
    analytics: {
      ga4Id: "",            // e.g. "G-XXXXXXXXXX"
      metaPixelId: "",      // e.g. "123456789012345"
      linkedinPartnerId: "" // e.g. "1234567"
    }
  };
  window.WEBKOSH_CONFIG = CONFIG;

  /* ---------- helpers ---------- */
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const waUrl = text => `https://wa.me/${CONFIG.whatsapp}?text=${encodeURIComponent(text)}`;
  const track = (name, params) => {
    try {
      if (window.gtag) window.gtag("event", name, params || {});
      if (window.fbq && name === "generate_lead") window.fbq("track", "Lead");
    } catch (e) { /* analytics is optional */ }
  };

  /* ---------- optional analytics ---------- */
  function initAnalytics() {
    const { ga4Id, metaPixelId, linkedinPartnerId } = CONFIG.analytics;
    if (ga4Id && /^G-[A-Z0-9]+$/i.test(ga4Id)) {
      const s = document.createElement("script");
      s.async = true;
      s.src = `https://www.googletagmanager.com/gtag/js?id=${encodeURIComponent(ga4Id)}`;
      document.head.appendChild(s);
      window.dataLayer = window.dataLayer || [];
      window.gtag = function () { window.dataLayer.push(arguments); };
      window.gtag("js", new Date());
      window.gtag("config", ga4Id);
    }
    if (metaPixelId && /^\d+$/.test(metaPixelId)) {
      !(function (f, b, e, v, n, t, s) {
        if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
        if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = "2.0"; n.queue = [];
        t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s);
      })(window, document, "script", "https://connect.facebook.net/en_US/fbevents.js");
      window.fbq("init", metaPixelId);
      window.fbq("track", "PageView");
    }
    if (linkedinPartnerId && /^\d+$/.test(linkedinPartnerId)) {
      window._linkedin_partner_id = linkedinPartnerId;
      window._linkedin_data_partner_ids = window._linkedin_data_partner_ids || [];
      window._linkedin_data_partner_ids.push(linkedinPartnerId);
      const s = document.createElement("script");
      s.async = true;
      s.src = "https://snap.licdn.com/li.lms-analytics/insight.min.js";
      document.head.appendChild(s);
    }
  }
  if (document.readyState === "complete") initAnalytics();
  else window.addEventListener("load", initAnalytics, { once: true });

  /* ---------- basics ---------- */
  $$("[data-year]").forEach(el => { el.textContent = new Date().getFullYear(); });
  $$("[data-mail-link]").forEach(el => { el.href = `mailto:${CONFIG.email}`; });
  $$("[data-mail-text]").forEach(el => { el.textContent = CONFIG.email; });

  // Mobile menu
  const burger = $("#burger"), mobile = $("#mobile");
  if (burger && mobile) {
    burger.addEventListener("click", () => {
      const open = mobile.classList.toggle("open");
      burger.setAttribute("aria-expanded", String(open));
    });
    $$("a", mobile).forEach(a => a.addEventListener("click", () => {
      mobile.classList.remove("open");
      burger.setAttribute("aria-expanded", "false");
    }));
  }

  // Count contact clicks as events in analytics
  document.addEventListener("click", e => {
    const a = e.target.closest && e.target.closest("a[href]");
    if (!a) return;
    if (a.href.startsWith("https://wa.me/" + CONFIG.whatsapp)) track("whatsapp_click", { page: location.pathname });
    else if (a.href.startsWith("tel:")) track("call_click", { page: location.pathname });
  });

  // Homepage sample designs
  const show = $("[data-showcase]");
  if (show) {
    const hero = $("[data-hero]"), desk = $(".sc-desk", show), phone = $(".sc-phone", show);
    const tabs = $$("[data-sample]", show);
    const src = (n, m) => `/assets/samples/${n}${m ? "-m" : ""}.webp`;
    tabs.forEach(b => b.addEventListener("click", () => {
      const n = b.dataset.sample;
      tabs.forEach(x => x.setAttribute("aria-pressed", String(x === b)));
      hero.className = `hero s-${n}`;
      desk.src = src(n); phone.src = src(n, true);
      desk.alt = `Sample website design for ${b.dataset.name}, on a computer`;
      phone.alt = `Sample website design for ${b.dataset.name}, on a phone`;
      track("sample_view", { sample: n });
    }));
    // Fetch the other designs once the page is idle so switching is instant
    window.addEventListener("load", () => setTimeout(() => tabs.forEach(b => {
      new Image().src = src(b.dataset.sample); new Image().src = src(b.dataset.sample, true);
    }), 1500));
  }

  // Currency toggle
  const toggleBtns = $$(".toggle button");
  toggleBtns.forEach(b => b.addEventListener("click", () => {
    toggleBtns.forEach(x => { x.classList.remove("act"); x.setAttribute("aria-pressed", "false"); });
    b.classList.add("act");
    b.setAttribute("aria-pressed", "true");
    $$(".price").forEach(p => { p.innerHTML = esc(p.dataset[b.dataset.cur]) + "<small> onwards</small>"; });
  }));

  // Blog filter
  const filterBtns = $$(".filters [data-filter]");
  const postGrid = $("[data-post-grid]");
  if (filterBtns.length && postGrid) {
    filterBtns.forEach(b => b.addEventListener("click", () => {
      filterBtns.forEach(x => x.classList.toggle("act", x === b));
      $$("[data-cat]", postGrid).forEach(card => {
        card.hidden = b.dataset.filter !== "all" && card.dataset.cat !== b.dataset.filter;
      });
    }));
  }

  /* ---------- lead submission (shared by forms and the bot) ---------- */
  async function submitLead(data) {
    const fd = new FormData();
    fd.append("Name", data.name || "");
    fd.append("Business", data.company || "");
    fd.append("email", data.email || "");
    fd.append("Phone", data.phone || "");
    fd.append("Service", data.service || "");
    fd.append("Message", data.message || "");
    fd.append("Source", data.source || "Website");
    fd.append("Page", location.href);
    fd.append("_subject", `New enquiry from ${data.name || "website visitor"} | Webkosh website`);
    fd.append("_template", "table");
    fd.append("_captcha", "false");
    if (CONFIG.ccEmail) fd.append("_cc", CONFIG.ccEmail);

    const ctrl = "AbortController" in window ? new AbortController() : null;
    const timer = ctrl ? setTimeout(() => ctrl.abort(), CONFIG.formTimeoutMs) : null;
    try {
      const res = await fetch(CONFIG.formEndpoint, {
        method: "POST",
        headers: { Accept: "application/json" },
        body: fd,
        signal: ctrl ? ctrl.signal : undefined
      });
      const raw = await res.text();
      let json = {};
      try { json = JSON.parse(raw); } catch (e) { /* non-JSON reply */ }
      const ok = res.ok && (json.success === true || json.success === "true");
      if (!ok) {
        console.warn("[Webkosh form] Submission not accepted:", res.status, json.message || raw.slice(0, 200));
        return { ok: false, reason: json.message || `HTTP ${res.status}` };
      }
      track("generate_lead", { method: data.source || "form" });
      return { ok: true };
    } catch (err) {
      console.warn("[Webkosh form] Network error:", err && err.message);
      return { ok: false, reason: err && err.name === "AbortError" ? "timeout" : "network" };
    } finally {
      if (timer) clearTimeout(timer);
    }
  }

  function leadSummary(d) {
    return [
      "Hi Webkosh, I'd like to discuss a project.",
      d.name && `Name: ${d.name}`,
      d.company && `Business: ${d.company}`,
      d.phone && `Phone: ${d.phone}`,
      d.email && `Email: ${d.email}`,
      d.service && `Need: ${d.service}`,
      d.message && `Details: ${d.message}`
    ].filter(Boolean).join("\n");
  }

  const phoneOk = v => v.replace(/\D/g, "").length >= 10 && v.replace(/\D/g, "").length <= 15;
  const emailOk = v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);

  /* ---------- enquiry forms ---------- */
  const params = new URLSearchParams(location.search);
  const SERVICE_FROM_PARAM = {
    "website-development": "Website Development",
    "ui-ux-design": "UI/UX & Brand Design",
    "zoho-all-apps": "Zoho One / All Zoho Apps",
    "ai-automation": "AI Automation / AI Chatbot",
    "whatsapp-business-api": "WhatsApp Business API",
    "crm-setup": "CRM Setup (HubSpot / Custom)",
    "seo-google-business-profile": "SEO & Global Search Presence",
    "Launch": "Website Development",
    "Growth": "Website + CRM + WhatsApp (Growth)",
    "AI Custom": "AI Automation / AI Chatbot"
  };

  $$("[data-lead-form]").forEach(form => {
    const msg = $(".fmsg", form);
    const btn = $("button[type=submit]", form);
    const btnHTML = btn ? btn.innerHTML : "";
    const field = n => form.elements[n];
    const val = n => (field(n) && field(n).value || "").trim();

    const pre = SERVICE_FROM_PARAM[params.get("service") || params.get("plan") || ""];
    if (pre && field("service")) field("service").value = pre;
    if (params.get("plan") && field("msg") && !field("msg").value) field("msg").value = `Interested in the ${params.get("plan")} plan.`;

    function setErr(name, text) {
      const el = field(name);
      if (!el) return;
      const wrap = el.closest(".fld");
      let t = wrap && $(".err-t", wrap);
      if (text) {
        el.setAttribute("aria-invalid", "true");
        if (wrap && !t) { t = document.createElement("span"); t.className = "err-t"; wrap.appendChild(t); }
        if (t) t.textContent = text;
      } else {
        el.removeAttribute("aria-invalid");
        if (t) t.remove();
      }
    }
    ["name", "phone", "email"].forEach(n => field(n) && field(n).addEventListener("input", () => setErr(n, "")));

    form.addEventListener("submit", async e => {
      e.preventDefault();
      if (val("_honey")) return;
      msg.classList.remove("err");
      msg.innerHTML = "";

      let bad = null;
      if (!val("name")) { setErr("name", "Please add your name."); bad = bad || "name"; }
      if (!val("phone") && !val("email")) { setErr("phone", "Add a phone/WhatsApp number or an email."); bad = bad || "phone"; }
      else if (val("phone") && !phoneOk(val("phone"))) { setErr("phone", "Please check the number (10–15 digits)."); bad = bad || "phone"; }
      if (val("email") && !emailOk(val("email"))) { setErr("email", "Please check the email address."); bad = bad || "email"; }
      if (bad) { field(bad).focus(); return; }

      const data = {
        name: val("name"), company: val("company"), email: val("email"), phone: val("phone"),
        service: val("service"), message: val("msg"), source: form.dataset.source || "Website form"
      };
      btn.disabled = true;
      btn.textContent = "Sending…";
      const result = await submitLead(data);
      btn.disabled = false;
      btn.innerHTML = btnHTML;

      if (result.ok) {
        form.reset();
        if (pre && field("service")) field("service").value = pre;
        msg.innerHTML = `<span class="form-ok"><svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m4 12.5 5 5L20 6.5"/></svg><span>Thank you, ${esc(data.name.split(" ")[0])}! Your enquiry has reached us. We'll reply within 24 hours, or <a href="${waUrl(leadSummary(data))}" target="_blank" rel="noopener">continue on WhatsApp</a> for a faster answer.</span></span>`;
      } else {
        msg.classList.add("err");
        msg.innerHTML = `We couldn't send this right now. Your details are kept here, <a href="${waUrl(leadSummary(data))}" target="_blank" rel="noopener">send them on WhatsApp in one tap</a> or <a href="mailto:${CONFIG.email}?subject=${encodeURIComponent("Website enquiry")}&body=${encodeURIComponent(leadSummary(data))}">email us</a>.`;
      }
    });
  });

  /* ---------- WhatsApp AI demo assistant ---------- */
  const T = (en, hi, hn) => ({ en, hi, hn: hn || en });
  const INTENTS = [
    { id: "greet", kw: ["hi", "hello", "hey", "hii", "namaste", "namaskar", "good morning", "good evening", "नमस्ते", "हेलो", "hlo"],
      reply: T("Hello! How can I help you today? You can ask about **websites, WhatsApp automation, AI chatbots, CRM or pricing**: in English, हिंदी or Hinglish.",
        "नमस्ते! बताइए, मैं आपकी क्या मदद करूँ? आप **वेबसाइट, WhatsApp ऑटोमेशन, AI चैटबॉट, CRM या प्राइसिंग** के बारे में पूछ सकते हैं।",
        "Namaste! Batayiye, main aapki kya madad karun? Aap **website, WhatsApp automation, AI chatbot, CRM ya pricing** ke baare mein pooch sakte hain."),
      qr: ["pricing", "ai", "whatsapp", "quote"] },
    { id: "pricing", kw: ["price", "pricing", "cost", "charges", "charge", "rate", "rates", "package", "packages", "plan", "plans", "budget", "kitna", "kitne", "kitni", "paisa", "paise", "fees", "fee", "quote price", "प्राइस", "कीमत", "कितना", "कितने", "पैकेज", "खर्च", "रेट", "usd", "inr", "rupee", "rupees", "dollar"],
      reply: T("Our starting packages (fixed quote after a short call):\n• **Launch**: ₹5,000 ($199): 5–7 page website, WhatsApp button, Google Business Profile, basic SEO\n• **UI/UX Design**: ₹11,999 ($249): Figma web/app UI sprint\n• **Growth**: ₹24,999 ($499): website + Zoho/CRM + WhatsApp auto follow-ups + simple AI bot\n• **AI Custom**: ₹44,999 ($999): AI agent trained on your documents, EN + HI\nDomain, hosting and WhatsApp message charges are billed at actual cost.",
        "हमारे शुरुआती पैकेज (छोटी कॉल के बाद फिक्स्ड कोट):\n• **Launch**: ₹5,000: 5–7 पेज वेबसाइट, WhatsApp बटन, Google Business Profile, बेसिक SEO\n• **UI/UX Design**: ₹11,999: Figma वेबसाइट/ऐप डिज़ाइन\n• **Growth**: ₹24,999: वेबसाइट + Zoho/CRM + WhatsApp फॉलो-अप + AI बॉट\n• **AI Custom**: ₹44,999: आपके डॉक्यूमेंट्स पर ट्रेन AI एजेंट (हिंदी + English)\nडोमेन, होस्टिंग और WhatsApp मैसेज चार्ज असली लागत पर।",
        "Hamare starting packages (short call ke baad fixed quote):\n• **Launch**: ₹5,000: 5–7 page website, WhatsApp button, Google Business Profile, basic SEO\n• **UI/UX Design**: ₹11,999: Figma website/app design\n• **Growth**: ₹24,999: website + Zoho/CRM + WhatsApp auto follow-up + AI bot\n• **AI Custom**: ₹44,999: aapke documents par trained AI agent\nDomain, hosting aur WhatsApp message charges actual cost par."),
      qr: ["quote", "timeline", "payment", "whatsapp"] },
    { id: "website", kw: ["website", "site", "web", "landing page", "wordpress", "shopify", "ecommerce site", "वेबसाइट", "webpage", "domain", "hosting"],
      reply: T("We build fast, mobile-first business websites that load on budget phones, show up on Google and make it one tap to call or WhatsApp you.\n• 5–7 pages, copy help included\n• Live in **7–14 working days** after content\n• From **₹5,000 ($199)**: you own the site and domain",
        "हम तेज़, मोबाइल-फ्रेंडली बिज़नेस वेबसाइट बनाते हैं जो Google पर दिखे और एक टैप में कॉल/WhatsApp हो।\n• 5–7 पेज, कंटेंट में मदद\n• कंटेंट मिलने के बाद **7–14 वर्किंग डे** में लाइव\n• **₹5,000** से, वेबसाइट और डोमेन आपके नाम",
        "Hum fast, mobile-first business website banate hain jo Google par dikhe aur ek tap mein call/WhatsApp ho.\n• 5–7 pages, content mein help\n• Content milne ke baad **7–14 working days** mein live\n• **₹5,000** se, website aur domain aapke naam"),
      link: ["/services/website-development/", "Website development"], qr: ["seo", "pricing", "quote"] },
    { id: "whatsapp", kw: ["whatsapp", "whats app", "wa", "api", "broadcast", "bulk", "green tick", "blue tick", "template", "auto reply", "autoreply", "auto-reply", "व्हाट्सएप", "व्हाट्सऐप", "ban", "block"],
      reply: T("We set up the **official WhatsApp Business API**: not risky bulk-sender tools, so you can:\n• Auto-reply to every website/ad enquiry in under 60 seconds\n• Let your whole team reply from one verified number\n• Send reminders, catalogues and opt-in broadcasts safely\nMeta charges per template message by category; replies inside the customer-service window are generally free.",
        "हम **ऑफिशियल WhatsApp Business API** सेट करते हैं, ताकि:\n• हर वेबसाइट/ऐड इन्क्वायरी को 60 सेकंड में ऑटो-रिप्लाई जाए\n• पूरी टीम एक वेरिफाइड नंबर से जवाब दे\n• रिमाइंडर, कैटलॉग और ब्रॉडकास्ट सुरक्षित तरीके से जाएँ\nMeta टेम्पलेट मैसेज पर कैटेगरी के हिसाब से चार्ज करता है।",
        "Hum **official WhatsApp Business API** set karte hain, risky bulk sender nahi, taaki:\n• Har website/ad enquiry ko 60 second mein auto-reply jaaye\n• Puri team ek verified number se reply kare\n• Reminders, catalogue aur broadcasts safely jaayein"),
      link: ["/services/whatsapp-business-api/", "WhatsApp Business API"], qr: ["msgcost", "ai", "quote"] },
    { id: "msgcost", kw: ["message cost", "per message", "message charge", "msg charge", "conversation charge", "meta charge", "message ka charge", "मैसेज चार्ज"],
      reply: T("WhatsApp message charges are set by **Meta**, not by us. Template messages are priced per message by category (marketing, utility, authentication) and the customer's country. When a customer messages you first, replies within the service window are generally free. We share Meta's current rate card and an estimate for your volume before you start.",
        "WhatsApp मैसेज चार्ज **Meta** तय करता है। टेम्पलेट मैसेज की कीमत कैटेगरी (मार्केटिंग, यूटिलिटी, ऑथेंटिकेशन) और देश पर निर्भर है। ग्राहक पहले मैसेज करे तो सर्विस विंडो में जवाब आमतौर पर फ्री होते हैं। शुरू करने से पहले हम अनुमान बता देते हैं।"),
      qr: ["whatsapp", "pricing", "quote"] },
    { id: "ai", kw: ["ai", "a.i", "chatbot", "chat bot", "bot", "automation", "automate", "agent", "gpt", "chatgpt", "openai", "एआई", "चैटबॉट", "बॉट", "ऑटोमेशन", "automatic"],
      reply: T("Our AI assistants know your **prices, timings and policies** and reply on WhatsApp or your website, 24/7, in English, Hindi or Hinglish. They:\n• Answer repeated questions\n• Qualify leads (budget, timeline, location)\n• Book slots and send reminders\n• Hand tricky chats to your team with a summary\nThis demo is a small example of that.",
        "हमारे AI असिस्टेंट आपके **प्राइस, टाइमिंग और नियम** जानते हैं और 24/7 WhatsApp या वेबसाइट पर जवाब देते हैं:\n• बार-बार पूछे जाने वाले सवालों के जवाब\n• लीड क्वालिफाई करना (बजट, टाइमलाइन)\n• स्लॉट बुकिंग और रिमाइंडर\n• मुश्किल सवाल आपकी टीम को सौंपना",
        "Hamare AI assistant aapke **prices, timings aur policies** jaante hain aur 24/7 WhatsApp ya website par reply karte hain:\n• Repeat sawalon ke jawab\n• Lead qualify karna (budget, timeline)\n• Slot booking aur reminders\n• Mushkil chats team ko summary ke saath"),
      link: ["/services/ai-automation/", "AI automation"], qr: ["clinic", "realestate", "quote"] },
    { id: "voicecrm", kw: ["voice crm", "ai voice crm", "ai voice", "voice", "वॉइस", "वॉइस crm"],
      reply: T("Our **AI Voice CRM** is still **in development**, so it is not on sale yet. It is a CRM you use by speaking, not typing. Message us on WhatsApp and we will tell you when it can be tried.",
        "हमारा **AI Voice CRM** अभी **बन रहा है**, इसलिए अभी बिक्री में नहीं है। इसे टाइप करके नहीं, बोलकर इस्तेमाल किया जाएगा। WhatsApp पर मैसेज करें, तैयार होने पर हम बता देंगे।",
        "Hamara **AI Voice CRM** abhi **development mein hai**, isliye abhi sale par nahi hai. Ise type karke nahi, bolkar use karenge. WhatsApp par message kijiye, ready hone par hum bata denge."),
      qr: ["crm", "ai", "wa"] },
    { id: "crm", kw: ["crm", "zoho", "hubspot", "salesforce", "pipeline", "lead management", "leads manage", "follow up", "follow-up", "followup", "excel", "spreadsheet", "सीआरएम", "फॉलो"],
      reply: T("We set up **Zoho CRM, HubSpot or a simple custom CRM** around how your team actually sells:\n• Website, ad and WhatsApp leads land automatically\n• Every lead gets an owner and a follow-up task\n• A short daily report you'll actually read\nTypical setup: 2–3 weeks including training.",
        "हम **Zoho, HubSpot या कस्टम CRM** आपकी टीम के काम के हिसाब से सेट करते हैं:\n• वेबसाइट, ऐड और WhatsApp लीड अपने-आप सेव\n• हर लीड का मालिक और फॉलो-अप टास्क\n• रोज़ की छोटी रिपोर्ट\nसेटअप: लगभग 2–3 हफ़्ते।",
        "Hum **Zoho, HubSpot ya custom CRM** aapki team ke kaam ke hisaab se set karte hain:\n• Website, ad aur WhatsApp leads automatic save\n• Har lead ka owner aur follow-up task\n• Roz ki chhoti report"),
      link: ["/services/crm-setup/", "CRM setup"], qr: ["coaching", "pricing", "quote"] },
    { id: "seo", kw: ["seo", "google", "ranking", "rank", "maps", "google maps", "business profile", "gmb", "gbp", "near me", "search", "reviews", "गूगल", "रैंक"],
      reply: T("For local customers, we set up your **Google Business Profile** completely, fix on-page SEO and schema, and switch on a WhatsApp review request after each sale or visit. Ranking usually takes a few months. We never buy fake reviews or links.",
        "लोकल ग्राहकों के लिए हम आपका **Google Business Profile** पूरा सेट करते हैं, वेबसाइट SEO ठीक करते हैं और हर विज़िट के बाद WhatsApp पर रिव्यू रिक्वेस्ट भेजते हैं। रैंकिंग में आमतौर पर कुछ महीने लगते हैं।"),
      link: ["/services/seo-google-business-profile/", "SEO & Google Business Profile"], qr: ["website", "pricing", "quote"] },
    { id: "clinic", ind: "Clinic / Hospital", kw: ["clinic", "doctor", "hospital", "dental", "dentist", "patient", "opd", "appointment", "physio", "diagnostic", "pathology", "skin", "eye", "क्लिनिक", "डॉक्टर", "अस्पताल", "मरीज़", "मरीज", "अपॉइंटमेंट"],
      reply: T("**Clinic flow example:**\n1. Patient messages at 11 PM: “Need dental checkup tomorrow”\n2. Bot replies in seconds with free slots for each doctor\n3. Patient taps a slot → saved in CRM, reminder sent 2 hours before\n4. After the visit: thank-you + Google review link\nNo medical advice. Those questions go to your staff.",
        "**क्लिनिक फ्लो:**\n1. मरीज़ रात 11 बजे WhatsApp करता है\n2. बॉट कुछ सेकंड में डॉक्टर के खाली स्लॉट भेजता है\n3. स्लॉट चुनते ही CRM में सेव, विज़िट से 2 घंटे पहले रिमाइंडर\n4. विज़िट के बाद धन्यवाद + Google रिव्यू लिंक",
        "**Clinic flow example:**\n1. Patient raat 11 baje WhatsApp karta hai\n2. Bot kuch second mein doctor ke free slots bhejta hai\n3. Slot choose karte hi CRM mein save, visit se 2 ghante pehle reminder\n4. Visit ke baad thank-you + Google review link"),
      link: ["/case-studies/dental-clinic-whatsapp-booking/", "Dental clinic sample project"], qr: ["pricing", "timeline", "quote"] },
    { id: "coaching", ind: "Coaching / Education", kw: ["coaching", "institute", "student", "students", "admission", "admissions", "course", "batch", "jee", "neet", "upsc", "school", "college", "academy", "tuition", "कोचिंग", "एडमिशन", "छात्र"],
      reply: T("**Coaching institute flow:**\n1. Student/parent enquires → brochure, fees and batch timings on WhatsApp in seconds\n2. Lead tagged by exam, class and branch in the CRM\n3. Counsellor gets a same-day call-back task\n4. Demo-class reminders and fee-instalment reminders run automatically",
        "**कोचिंग फ्लो:**\n1. इन्क्वायरी आते ही WhatsApp पर ब्रोशर, फीस और बैच टाइमिंग\n2. CRM में परीक्षा, क्लास और ब्रांच के हिसाब से टैग\n3. काउंसलर को उसी दिन कॉल-बैक टास्क\n4. डेमो क्लास और फीस रिमाइंडर ऑटोमैटिक",
        "**Coaching flow:**\n1. Enquiry aate hi WhatsApp par brochure, fees aur batch timings\n2. CRM mein exam, class aur branch ke hisaab se tag\n3. Counsellor ko same-day call-back task\n4. Demo class aur fee reminders automatic"),
      link: ["/case-studies/coaching-admission-crm/", "Coaching admission CRM sample project"], qr: ["crm", "pricing", "quote"] },
    { id: "realestate", ind: "Real estate", kw: ["real estate", "realestate", "property", "properties", "flat", "flats", "plot", "plots", "bhk", "builder", "developer", "broker", "site visit", "apartment", "villa", "प्रॉपर्टी", "फ्लैट", "प्लॉट"],
      reply: T("**Real estate flow:**\n1. Buyer clicks your ad → brochure, floor plan and price range on WhatsApp within a minute\n2. Three quick buttons: configuration, budget, timeline\n3. Qualified buyers book a weekend site visit on your rep's calendar\n4. Location pin + reminder on visit day",
        "**रियल एस्टेट फ्लो:**\n1. ऐड क्लिक करते ही WhatsApp पर ब्रोशर, फ्लोर प्लान और प्राइस\n2. तीन बटन: कॉन्फ़िगरेशन, बजट, टाइमलाइन\n3. सही खरीदार वीकेंड साइट विज़िट बुक करते हैं\n4. विज़िट के दिन लोकेशन पिन + रिमाइंडर",
        "**Real estate flow:**\n1. Ad click karte hi WhatsApp par brochure, floor plan aur price\n2. Teen buttons: configuration, budget, timeline\n3. Serious buyers weekend site visit book karte hain\n4. Visit ke din location pin + reminder"),
      link: ["/case-studies/real-estate-site-visit-bot/", "Real estate sample project"], qr: ["crm", "pricing", "quote"] },
    { id: "ca", ind: "CA / Tax firm", kw: ["ca", "c.a", "chartered", "accountant", "tax", "gst", "itr", "audit", "tds", "roc", "accounting", "bookkeeping", "सीए", "टैक्स", "जीएसटी"],
      reply: T("**CA firm flow:**\n1. Service-wise document checklists (ITR, GST, ROC) sent automatically on WhatsApp\n2. Reminders before each filing cycle\n3. Pending-document tracker in a simple client CRM\n4. Consultation booking form on your website",
        "**CA फर्म फ्लो:**\n1. ITR, GST, ROC के डॉक्यूमेंट चेकलिस्ट WhatsApp पर ऑटोमैटिक\n2. हर फाइलिंग से पहले रिमाइंडर\n3. CRM में पेंडिंग डॉक्यूमेंट ट्रैकर\n4. वेबसाइट पर कंसल्टेशन बुकिंग"),
      link: ["/industries/ca-firms/", "Solutions for CA firms"], qr: ["crm", "pricing", "quote"] },
    { id: "ecom", ind: "E-commerce / D2C", kw: ["ecommerce", "e-commerce", "online store", "shop", "store", "d2c", "cod", "cart", "order", "orders", "products", "dukaan", "दुकान", "ऑनलाइन स्टोर"],
      reply: T("**Online store flow:**\n• COD orders confirmed on WhatsApp with one tap before dispatch\n• Missing address details collected early\n• One polite cart-recovery reminder (opt-in)\n• Customers get order status by typing their order number",
        "**ऑनलाइन स्टोर फ्लो:**\n• COD ऑर्डर डिस्पैच से पहले WhatsApp पर एक टैप में कन्फर्म\n• अधूरा पता पहले ही पूछ लिया जाता है\n• कार्ट रिकवरी रिमाइंडर\n• ऑर्डर नंबर भेजकर स्टेटस"),
      link: ["/case-studies/d2c-store-cod-confirmation/", "D2C store sample project"], qr: ["website", "pricing", "quote"] },
    { id: "restaurant", ind: "Restaurant / Café", kw: ["restaurant", "cafe", "café", "hotel", "food", "menu", "table booking", "रेस्टोरेंट", "होटल", "कैफे"],
      reply: T("For restaurants and cafés we build fast menu websites, WhatsApp table bookings and order confirmations, and an automatic Google review request after each visit.",
        "रेस्टोरेंट और कैफे के लिए: तेज़ मेनू वेबसाइट, WhatsApp टेबल बुकिंग, ऑर्डर कन्फर्मेशन और हर विज़िट के बाद Google रिव्यू रिक्वेस्ट।"),
      qr: ["website", "pricing", "quote"] },
    { id: "timeline", kw: ["how long", "time", "timeline", "days", "weeks", "kitne din", "kab tak", "kitna time", "kitna samay", "deadline", "delivery", "fast", "urgent", "कितने दिन", "समय", "कब तक"],
      reply: T("Typical timelines:\n• Business website: **7–14 working days** after we get your content\n• CRM + WhatsApp automation: **2–3 weeks**\n• Custom AI agent: **3–5 weeks** including testing\nYou see progress every week.",
        "आमतौर पर समय:\n• बिज़नेस वेबसाइट: कंटेंट मिलने के बाद **7–14 वर्किंग डे**\n• CRM + WhatsApp ऑटोमेशन: **2–3 हफ़्ते**\n• कस्टम AI एजेंट: **3–5 हफ़्ते**",
        "Typical time:\n• Business website: content milne ke baad **7–14 working days**\n• CRM + WhatsApp automation: **2–3 weeks**\n• Custom AI agent: **3–5 weeks**"),
      qr: ["pricing", "payment", "quote"] },
    { id: "payment", kw: ["payment", "pay", "advance", "emi", "installment", "instalment", "milestone", "invoice", "gst invoice", "upi", "भुगतान", "पेमेंट", "एडवांस"],
      reply: T("Usually **50% to start, 40% when you approve the work and 10% at launch**. Prices are fixed and written in the proposal before we begin. International clients can pay by bank transfer or an international payment platform.",
        "आमतौर पर **50% शुरुआत में, 40% काम अप्रूव होने पर और 10% लॉन्च पर**। काम शुरू होने से पहले फिक्स्ड प्राइस लिखित में।",
        "Usually **50% shuru mein, 40% approval par aur 10% launch par**. Kaam shuru hone se pehle fixed price likhit mein."),
      qr: ["ownership", "timeline", "quote"] },
    { id: "ownership", kw: ["own", "owner", "ownership", "my data", "source code", "code", "transfer", "malik", "मालिक", "डेटा"],
      reply: T("**You own everything.** After the final payment, the website, code, domain and all your data belong to your business. Domains and accounts are registered in your name.",
        "**सब कुछ आपका।** फाइनल पेमेंट के बाद वेबसाइट, कोड, डोमेन और सारा डेटा आपके बिज़नेस का।"),
      qr: ["payment", "support", "quote"] },
    { id: "support", kw: ["support", "maintenance", "amc", "update", "updates", "backup", "after launch", "help later", "सपोर्ट", "मेंटेनेंस"],
      reply: T("Every plan includes free support after launch (1–2 months). After that, optional **monthly care plans** cover updates, backups, security checks and small edits. You just send us a WhatsApp.",
        "हर प्लान में लॉन्च के बाद 1–2 महीने फ्री सपोर्ट। उसके बाद वैकल्पिक **मंथली केयर प्लान**: अपडेट, बैकअप, सिक्योरिटी और छोटे बदलाव।"),
      qr: ["pricing", "quote"] },
    { id: "zoho", kw: ["zoho", "zoho one", "zoho books", "zoho desk", "zoho creator", "zoho flow", "zoho projects", "zoho people", "zoho mail", "zoho campaigns", "zoho inventory", "deluge", "ज़ोहो", "जोहो"],
      reply: T("Our **Zoho All-Apps Team** implements the complete Zoho One suite:\n• **Zoho CRM & Bigin** (pipelines, blueprints, WhatsApp capture)\n• **Zoho Books & Inventory** (multi-currency & GST/VAT invoicing)\n• **Zoho Desk & SalesIQ** (support tickets & live chat)\n• **Zoho Creator, Flow, Projects, People & Mail** + custom Deluge scripts",
        "हमारी **Zoho All-Apps टीम** पूरा Zoho One सूट सेट करती है:\n• **Zoho CRM व Bigin** (पाइपलाइन व WhatsApp कैप्चर)\n• **Zoho Books व Inventory** (GST/मल्टी-करेंसी बिलिंग)\n• **Zoho Desk, Creator, Flow, Projects, People व Mail**",
        "Hamari **Zoho All-Apps team** poora Zoho One suite set karti hai, **Zoho CRM, Books, Desk, Creator, Flow, Projects, People aur Mail** + Deluge scripts aur WhatsApp sync."),
      link: ["/services/zoho-all-apps/", "Zoho One & All Apps"], qr: ["crm", "pricing", "quote"] },
    { id: "design", kw: ["design", "designer", "ui", "ux", "ui/ux", "figma", "logo", "brand", "branding", "redesign", "team", "teams", "डिज़ाइन", "डिजाइन", "टीम"],
      reply: T("Yes. We have **dedicated specialist teams** under one roof:\n• **UI/UX & Brand Design Team** (Figma interfaces, SaaS dashboards, brand identity)\n• **Web & Full-Stack Team** (Next.js, WordPress, Shopify)\n• **Zoho All-Apps & CRM Team**\n• **AI & WhatsApp Automation Team**",
        "हाँ, हमारे पास अलग-अलग **स्पेशलिस्ट टीमें** हैं:\n• **UI/UX और ब्रांड डिज़ाइन टीम** (Figma, वेबसाइट और डैशबोर्ड)\n• **वेबसाइट और फुल-स्टैक डेवलपमेंट टीम**\n• **Zoho All-Apps व CRM टीम**\n• **AI व WhatsApp ऑटोमेशन टीम**",
        "Haan, hamare paas dedicated specialist teams hain: **UI/UX & Brand Design, Website Development, Zoho All-Apps & CRM, aur AI + WhatsApp Automation**."),
      link: ["/services/ui-ux-design/", "UI/UX & Brand Design"], qr: ["website", "zoho", "quote"] },
    { id: "intl", kw: ["usa", "us client", "uk", "uae", "dubai", "abroad", "international", "outside india", "foreign", "europe", "canada", "australia", "singapore", "qatar", "saudi", "global", "worldwide", "nri", "विदेश"],
      reply: T("Yes. We serve clients **worldwide** across India, UAE, Saudi Arabia, UK, Europe, US, Canada, Singapore and Australia over video calls, email and WhatsApp, with quotes in **USD, INR, AED, GBP or EUR**.",
        "हाँ, हम **भारत, UAE, सऊदी, UK, यूरोप, US, कनाडा, सिंगापुर और ऑस्ट्रेलिया** के क्लाइंट्स के साथ काम करते हैं और USD, INR, AED, GBP व EUR में कोट देते हैं।"),
      qr: ["design", "zoho", "pricing", "quote"] },
    { id: "where", kw: ["where", "location", "located", "address", "office", "kahan", "kaha", "assam", "guwahati", "hours", "timing", "timings", "open", "कहाँ", "पता", "ऑफिस", "असम"],
      reply: T("We're based in **Assam, India**, working with businesses across Northeast India, pan-India and abroad.\nHours: **Fri–Wed, 10 AM – 7 PM IST (Thu closed)**.\nWhatsApp/Call: +91 93959 71997",
        "हम **असम, भारत** में हैं और पूरे नॉर्थईस्ट, भारत और विदेश के बिज़नेस के साथ काम करते हैं।\nसमय: **शुक्र–बुध, सुबह 10 से शाम 7 बजे (गुरुवार बंद)**\nWhatsApp/कॉल: +91 93959 71997"),
      qr: ["human", "quote"] },
    { id: "hindi", kw: ["hindi", "hinglish", "language", "bhasha", "assamese", "bengali", "local language", "हिंदी", "भाषा"],
      reply: T("Yes! Our assistants understand **English, हिंदी and Hinglish** and reply in the customer's style. Other Indian languages like Assamese or Bengali can be added after testing. Try typing “fees kitni hai?” here.",
        "हाँ! हमारे असिस्टेंट **English, हिंदी और Hinglish** समझते हैं और ग्राहक की भाषा में जवाब देते हैं। असमिया या बंगाली भी टेस्टिंग के बाद जोड़ी जा सकती हैं।",
        "Haan! Hamare assistant **English, Hindi aur Hinglish** samajhte hain aur customer ki bhasha mein reply karte hain."),
      qr: ["ai", "quote"] },
    { id: "human", kw: ["call", "talk", "speak", "human", "person", "agent", "contact", "number", "phone", "meeting", "meet", "baat", "baat karni", "call me", "callback", "call back", "कॉल", "बात", "संपर्क", "फोन", "founder", "sanjay"],
      reply: T("Happy to connect you with **Sanjay Kumar Singh** (founder) for a free 30-minute call.\n• WhatsApp/Call: +91 93959 71997\n• Email: info@webkoshtechnologies.com\nOr share a few details here and I'll pass them on with a summary.",
        "आप संस्थापक **संजय कुमार सिंह** से फ्री 30 मिनट की कॉल कर सकते हैं।\n• WhatsApp/कॉल: +91 93959 71997\n• ईमेल: info@webkoshtechnologies.com\nया यहीं कुछ जानकारी दें, मैं समरी के साथ आगे भेज दूँगा।",
        "Aap founder **Sanjay Kumar Singh** se free 30-minute call kar sakte hain.\n• WhatsApp/Call: +91 93959 71997\nYa yahin kuch details dijiye, main summary ke saath aage bhej dunga."),
      qr: ["quote", "wa"] },
    { id: "demo", kw: ["real bot", "is this real", "how does this work", "demo", "are you ai", "are you human", "robot", "test", "kaise kaam", "कैसे काम"],
      reply: T("I'm a **demo assistant** running right in your browser. A live version for your business would be trained on your own prices, FAQs and policies, connected to WhatsApp and your CRM, and would hand over to your team whenever needed.",
        "मैं एक **डेमो असिस्टेंट** हूँ जो आपके ब्राउज़र में चल रहा है। आपके बिज़नेस का लाइव वर्ज़न आपकी प्राइस लिस्ट और FAQ पर ट्रेन होगा और WhatsApp व CRM से जुड़ा होगा।"),
      qr: ["ai", "quote"] },
    { id: "thanks", kw: ["thanks", "thank you", "thank", "ty", "ok thanks", "great", "nice", "awesome", "shukriya", "dhanyawad", "धन्यवाद", "शुक्रिया", "bye", "goodbye"],
      reply: T("You're welcome! If you'd like a proposal, tap **Get a quote** and I'll collect a few details, it takes 30 seconds.",
        "आपका स्वागत है! प्रपोज़ल चाहिए तो **कोट पाएं** पर टैप करें, सिर्फ़ 30 सेकंड लगेंगे।",
        "Welcome! Proposal chahiye to **Get a quote** par tap kijiye, sirf 30 second lagenge."),
      qr: ["quote", "wa"] },
    { id: "quote", lead: true, kw: ["quote", "quotation", "proposal", "get started", "start", "interested", "i want", "need a", "i need", "hire", "book", "sign up", "chahiye", "chaiye", "banwana", "banwani", "karwana", "lena hai", "चाहिए", "बनवाना", "कोटेशन", "शुरू"],
      reply: T("", "") }
  ];
  const QR_LABEL = {
    en: { pricing: "Pricing", ai: "AI chatbot", whatsapp: "WhatsApp API", zoho: "Zoho All Apps", design: "UI/UX Design", quote: "Get a quote", timeline: "Timeline", payment: "Payment terms", website: "Website", seo: "Google / SEO", msgcost: "Message charges", clinic: "Clinic demo", realestate: "Real estate demo", coaching: "Coaching demo", crm: "CRM", ownership: "Who owns it?", support: "Support", human: "Talk to a human", wa: "Open WhatsApp" },
    hi: { pricing: "प्राइसिंग", ai: "AI चैटबॉट", whatsapp: "WhatsApp API", zoho: "Zoho सभी ऐप्स", design: "UI/UX डिज़ाइन", quote: "कोट पाएं", timeline: "कितना समय?", payment: "पेमेंट", website: "वेबसाइट", seo: "Google / SEO", msgcost: "मैसेज चार्ज", clinic: "क्लिनिक डेमो", realestate: "रियल एस्टेट डेमो", coaching: "कोचिंग डेमो", crm: "CRM", ownership: "मालिक कौन?", support: "सपोर्ट", human: "टीम से बात", wa: "WhatsApp खोलें" }
  };
  const QR_QUERY = { pricing: "pricing", ai: "ai chatbot", whatsapp: "whatsapp api", zoho: "zoho one", design: "ui ux design teams", quote: "get a quote", timeline: "how long", payment: "payment", website: "website", seo: "seo", msgcost: "message cost", clinic: "clinic", realestate: "real estate", coaching: "coaching", crm: "crm", ownership: "ownership", support: "support", human: "talk to human" };
  const MAIN_CHIPS = ["pricing", "zoho", "design", "clinic", "whatsapp", "ai", "quote"];

  const FALLBACK = T(
    "I'm not sure I got that. In a live setup I'd answer from your own FAQs and price list. Try one of these, or tap **Get a quote** and our team will reply personally.",
    "माफ़ कीजिए, यह मैं ठीक से नहीं समझ पाया। लाइव सिस्टम में मैं आपके FAQ और प्राइस लिस्ट से जवाब देता। नीचे से कोई विषय चुनें या **कोट पाएं** दबाएँ।",
    "Sorry, yeh main theek se samajh nahi paaya. Live system mein main aapke FAQ aur price list se jawab deta. Neeche se koi topic chuniye ya **Get a quote** dabaiye."
  );
  const LEAD = {
    name: T("Great, let's get you a quote. What's your **name**?", "बढ़िया, आपका कोट तैयार करते हैं। आपका **नाम** क्या है?", "Badhiya, aapka quote ready karte hain. Aapka **naam** kya hai?"),
    biz: T("Thanks, {name}! What kind of **business** do you run?", "धन्यवाद, {name}! आपका **बिज़नेस** किस तरह का है?", "Thanks, {name}! Aapka **business** kis type ka hai?"),
    need: T("What would you like help with?", "आपको किस चीज़ में मदद चाहिए?", "Aapko kis cheez mein help chahiye?"),
    phone: T("Last step: your **WhatsApp number** so our team can send the proposal.", "आख़िरी स्टेप: आपका **WhatsApp नंबर**, ताकि टीम प्रपोज़ल भेज सके।", "Last step: aapka **WhatsApp number**, taaki team proposal bhej sake."),
    badPhone: T("That number doesn't look right. Please enter 10 digits (or with country code).", "यह नंबर सही नहीं लग रहा। कृपया 10 अंकों का नंबर लिखें।", "Yeh number sahi nahi lag raha. Please 10 digit ka number likhiye."),
    done: T("Here's your summary. Tap **Send on WhatsApp** to reach our team instantly. A copy is also sent to our inbox.", "यह रही आपकी समरी। टीम तक तुरंत पहुँचने के लिए **WhatsApp पर भेजें** दबाएँ।", "Yeh rahi aapki summary. Team tak turant pahunchne ke liye **Send on WhatsApp** dabaiye."),
    cancel: T("No problem, I've cancelled that. Ask me anything else!", "ठीक है, रद्द कर दिया। कुछ और पूछिए!", "Koi baat nahi, cancel kar diya. Kuch aur poochiye!")
  };
  const BIZ_OPTS = ["Clinic / Hospital", "Coaching / Education", "Real estate", "CA / Tax firm", "E-commerce / D2C", "Restaurant / Café", "Other"];
  const NEED_OPTS = ["Website", "UI/UX Design", "Zoho One / All Apps", "WhatsApp automation", "AI chatbot", "CRM setup", "SEO / Google", "Full package"];

  const HINGLISH = /\b(kya|hai|hain|kitna|kitni|kitne|kaise|kaisa|chahiye|chaiye|mujhe|aap|apka|aapka|karna|karni|krna|kr|nahi|nhi|haan|ji|bhai|sir ji|kab|kahan|kaha|mera|meri|hum|humko|banwana|batao|bataiye|wala|wali|ke liye|ka|ki)\b/i;
  const DEVANAGARI = /[ऀ-ॿ]/;

  function detectStyle(text, mode) {
    if (DEVANAGARI.test(text)) return "hi";
    if (HINGLISH.test(text) && (text.match(new RegExp(HINGLISH.source, "gi")) || []).length >= 1) return mode === "hi" ? "hi" : "hn";
    return mode;
  }

  function scoreIntent(text) {
    const t = " " + text.toLowerCase().replace(/[^\p{L}\p{M}\p{N}\s.+-]/gu, " ").replace(/\s+/g, " ") + " ";
    let best = null, bestScore = 0;
    INTENTS.forEach(it => {
      let s = 0;
      it.kw.forEach(k => {
        const kk = k.toLowerCase();
        if (DEVANAGARI.test(kk) ? t.includes(kk) : t.includes(" " + kk + " ") || (kk.length > 4 && t.includes(kk))) s += (kk.includes(" ") ? 2 : 1) * (it.lead ? 0.45 : 1);
      });
      if (it.id === "greet" && s && t.trim().split(" ").length > 3) s -= 0.5;
      if (s > bestScore) { best = it; bestScore = s; }
    });
    return best;
  }

  function fmt(text) {
    const lines = esc(text).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").split("\n");
    let html = "", inList = false;
    lines.forEach(l => {
      const m = l.match(/^(?:•|\d+\.)\s+(.*)$/);
      if (m) { if (!inList) { html += "<ul>"; inList = true; } html += `<li>${m[1]}</li>`; }
      else { if (inList) { html += "</ul>"; inList = false; } if (l.trim()) html += `<p>${l}</p>`; }
    });
    if (inList) html += "</ul>";
    return html;
  }
  const now = () => new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
  const CHECKS = '<svg class="i" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m2 12.5 4 4 8-9"/><path d="m10.5 15.5 1 1 8-9"/></svg>';
  const WA_ICON = '<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.5 11.6a8.5 8.5 0 0 1-12.6 7.5L3 20.5l1.4-4.8a8.5 8.5 0 1 1 16.1-4.1z"/></svg>';

  function setupChat(shell) {
    const log = $(".chat-log", shell);
    const chipsBox = $(".chat-chips", shell);
    const form = $("[data-chat-form]", shell);
    const input = $("input", form);
    const status = $("[data-status]", shell);
    const langBtns = $$(".lang-sw button", shell);
    let mode = "en", lead = null, ctx = { industry: null }, busy = false;

    function scroll() { log.scrollTop = log.scrollHeight; }
    function addUser(text) {
      const d = document.createElement("div");
      d.className = "msg usr";
      d.innerHTML = `<p>${esc(text)}</p><span class="meta">${now()} ${CHECKS}</span>`;
      log.appendChild(d); scroll();
    }
    function addBot(html) {
      const d = document.createElement("div");
      d.className = "msg bot";
      d.innerHTML = `${html}<span class="meta">${now()}</span>`;
      log.appendChild(d); scroll();
      return d;
    }
    function addQR(keys, style) {
      const labels = QR_LABEL[style === "hi" ? "hi" : "en"];
      const row = document.createElement("div");
      row.className = "qr";
      keys.forEach(k => {
        const b = document.createElement("button");
        b.type = "button";
        b.textContent = labels[k] || k;
        b.addEventListener("click", () => {
          row.remove();
          if (k === "wa") { window.open(waUrl("Hi Webkosh, I was chatting with your website assistant."), "_blank", "noopener"); return; }
          send(labels[k] || k, QR_QUERY[k] || k);
        });
        row.appendChild(b);
      });
      log.appendChild(row); scroll();
    }
    function addOptions(opts, onPick) {
      const row = document.createElement("div");
      row.className = "qr";
      opts.forEach(o => {
        const b = document.createElement("button");
        b.type = "button"; b.textContent = o;
        b.addEventListener("click", () => { row.remove(); onPick(o); });
        row.appendChild(b);
      });
      log.appendChild(row); scroll();
    }
    function typing(ms) {
      return new Promise(res => {
        const t = document.createElement("div");
        t.className = "typing"; t.setAttribute("aria-label", "typing");
        t.innerHTML = "<span></span><span></span><span></span>";
        log.appendChild(t); scroll();
        if (status) status.textContent = mode === "hi" ? "टाइप कर रहा है…" : "typing…";
        setTimeout(() => { t.remove(); if (status) status.textContent = mode === "hi" ? "ऑनलाइन · तुरंत जवाब" : "Demo, replies instantly"; res(); }, ms);
      });
    }
    async function botSay(text, style, extraHTML) {
      await typing(Math.min(1400, 450 + text.length * 6));
      return addBot(fmt(text) + (extraHTML || ""));
    }
    function pick(tObj, style) { return tObj[style] || tObj.en; }

    function renderChips() {
      chipsBox.innerHTML = "";
      const labels = QR_LABEL[mode];
      MAIN_CHIPS.forEach(k => {
        const b = document.createElement("button");
        b.type = "button"; b.className = "chip"; b.textContent = labels[k];
        b.addEventListener("click", () => send(labels[k], QR_QUERY[k] || k));
        chipsBox.appendChild(b);
      });
    }

    async function startLead(style) {
      lead = { step: "name", style, data: { source: "Website AI assistant" } };
      if (ctx.industry) lead.data.company = "";
      await botSay(pick(LEAD.name, style), style);
    }

    async function leadStep(text) {
      const st = lead.style;
      if (/^(cancel|stop|exit|rehne do|nahi|nhi|रद्द|बंद)$/i.test(text.trim())) {
        lead = null; await botSay(pick(LEAD.cancel, st), st); addQR(["pricing", "human"], st); return;
      }
      if (lead.step === "name") {
        lead.data.name = text.trim().slice(0, 60);
        lead.step = "biz";
        await botSay(pick(LEAD.biz, st).replace("{name}", lead.data.name.split(" ")[0]), st);
        addOptions(ctx.industry ? [ctx.industry].concat(BIZ_OPTS.filter(o => o !== ctx.industry)) : BIZ_OPTS, o => { addUser(o); leadStep(o); });
      } else if (lead.step === "biz") {
        lead.data.company = text.trim().slice(0, 80);
        lead.step = "need";
        await botSay(pick(LEAD.need, st), st);
        addOptions(NEED_OPTS, o => { addUser(o); leadStep(o); });
      } else if (lead.step === "need") {
        lead.data.service = text.trim().slice(0, 80);
        lead.step = "phone";
        await botSay(pick(LEAD.phone, st), st);
        input.setAttribute("inputmode", "tel");
      } else if (lead.step === "phone") {
        if (!phoneOk(text)) { await botSay(pick(LEAD.badPhone, st), st); return; }
        input.removeAttribute("inputmode");
        lead.data.phone = text.trim();
        lead.data.message = "Lead collected by the website AI assistant.";
        const d = lead.data;
        lead = null;
        const card = `<div class="lead-card"><h4>Enquiry summary</h4><dl>
          <dt>Name</dt><dd>${esc(d.name)}</dd><dt>Business</dt><dd>${esc(d.company)}</dd>
          <dt>Need</dt><dd>${esc(d.service)}</dd><dt>WhatsApp</dt><dd>${esc(d.phone)}</dd></dl>
          <a class="btn btn-wa" href="${waUrl(leadSummary(d))}" target="_blank" rel="noopener">${WA_ICON} ${st === "hi" ? "WhatsApp पर भेजें" : "Send on WhatsApp"}</a></div>`;
        await botSay(pick(LEAD.done, st), st);
        const c = document.createElement("div");
        c.innerHTML = card;
        log.appendChild(c.firstElementChild); scroll();
        track("chat_lead", {});
        submitLead(d).then(r => { if (!r.ok) console.warn("[Webkosh bot] Email copy not sent; WhatsApp button still works."); });
      }
    }

    async function respond(text) {
      const style = detectStyle(text, mode);
      if (lead) { await leadStep(text); return; }
      const it = scoreIntent(text);
      if (!it) { await botSay(pick(FALLBACK, style), style); addQR(["pricing", "ai", "quote", "human"], style); return; }
      if (it.ind) ctx.industry = it.ind;
      if (it.lead) { await startLead(style); return; }
      let extra = "";
      if (it.link) extra = `<p><a class="msg-link" href="${it.link[0]}">${style === "hi" ? "और जानें" : "Learn more"}: ${esc(it.link[1])}</a></p>`;
      let text2 = pick(it.reply, style);
      if (it.id === "pricing" && ctx.industry) {
        text2 += style === "hi" ? `\n\n${ctx.industry} के लिए आमतौर पर **Growth** प्लान सही रहता है।` : style === "hn" ? `\n\n${ctx.industry} ke liye **Growth** plan aam taur par sahi rehta hai.` : `\n\nFor ${ctx.industry.toLowerCase()} businesses, most clients start with the **Growth** plan.`;
      }
      await botSay(text2, style, extra);
      if (it.qr) addQR(it.qr, style);
    }

    async function send(display, query) {
      const text = (display || "").trim();
      if (!text || busy) return;
      busy = true;
      $$(".qr", log).forEach(q => q.remove());
      addUser(text);
      input.value = "";
      try { await respond(query || text); } finally { busy = false; }
    }

    function reset(newLang) {
      mode = newLang || mode;
      lead = null; ctx = { industry: null };
      langBtns.forEach(b => b.classList.toggle("act", b.dataset.lang === mode));
      log.innerHTML = `<div class="day-tag">${mode === "hi" ? "आज" : "Today"}</div>`;
      addBot(fmt(mode === "hi"
        ? "नमस्ते! मैं Webkosh का डेमो AI असिस्टेंट हूँ। प्राइसिंग, WhatsApp ऑटोमेशन, AI चैटबॉट या CRM के बारे में पूछें, हिंदी, English या Hinglish में।"
        : "Hi! I'm Webkosh's demo AI assistant. Ask me about **pricing, WhatsApp automation, AI chatbots or CRM** in English, हिंदी or Hinglish. Or pick an industry demo below."));
      renderChips();
    }

    form.addEventListener("submit", e => { e.preventDefault(); send(input.value); });
    langBtns.forEach(b => b.addEventListener("click", () => reset(b.dataset.lang)));
    const resetBtn = $("[data-reset]", shell);
    if (resetBtn) resetBtn.addEventListener("click", () => reset());
    reset("en");
  }

  $$("[data-chat-shell]").forEach(setupChat);

  // Floating chat drawer
  const fab = $("#chatFab"), drawer = $("#chatDrawer");
  if (fab && drawer) {
    const open = () => {
      drawer.classList.add("open");
      fab.setAttribute("aria-expanded", "true");
      const inp = $(".chat-in input", drawer);
      if (inp && matchMedia("(min-width: 700px)").matches) inp.focus();
    };
    const close = () => { drawer.classList.remove("open"); fab.setAttribute("aria-expanded", "false"); fab.focus(); };
    fab.addEventListener("click", () => (drawer.classList.contains("open") ? close() : open()));
    const x = $("[data-close]", drawer);
    if (x) x.addEventListener("click", close);
    document.addEventListener("keydown", e => { if (e.key === "Escape" && drawer.classList.contains("open")) close(); });
  }
})();
