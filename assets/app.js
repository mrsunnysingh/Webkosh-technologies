/* Webkosh Interactive AI/WhatsApp Assistant & Site Behavior */
(function () {
  const CONFIG = {
    whatsapp: "919395971997",
    email: "info@webkoshtechnologies.com",
    formEndpoint: "https://formsubmit.co/ajax/info@webkoshtechnologies.com",
    ccEmail: "sunnysinghauli@gmail.com",
    // Add your live tracking IDs here when ready (leave empty to keep zero external script overhead)
    analytics: {
      ga4Id: "",          // e.g. "G-XXXXXXXXXX"
      metaPixelId: "",    // e.g. "123456789012345"
      linkedinPartnerId: "" // e.g. "1234567"
    }
  };

  window.WEBKOSH_CONFIG = CONFIG;

  // Optional tracking tags (only loaded when real IDs are configured)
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

  // Dynamic year & email links
  document.querySelectorAll("[data-year]").forEach(el => { el.textContent = new Date().getFullYear(); });
  document.querySelectorAll("[data-mail-link]").forEach(el => { el.href = `mailto:${CONFIG.email}`; });
  document.querySelectorAll("[data-mail-text]").forEach(el => { el.textContent = CONFIG.email; });

  // Mobile menu
  const burger = document.getElementById("burger");
  const mobile = document.getElementById("mobile");
  if (burger && mobile) {
    burger.addEventListener("click", () => mobile.classList.toggle("open"));
    mobile.querySelectorAll("a").forEach(a => a.addEventListener("click", () => mobile.classList.remove("open")));
  }

  // Hero rotating text
  const rot = document.getElementById("rot");
  if (rot) {
    const words = ["AI Automations", "CRM Systems", "Business Websites", "WhatsApp Bots", "Lead Systems"];
    let wi = 0;
    setInterval(() => {
      rot.classList.add("out");
      setTimeout(() => {
        wi = (wi + 1) % words.length;
        rot.textContent = words[wi];
        rot.classList.remove("out");
      }, 350);
    }, 2600);
  }

  // Flow nodes
  const nodes = document.querySelectorAll("#flow .node");
  if (nodes.length) {
    let ni = 0;
    setInterval(() => {
      nodes.forEach((n, i) => n.classList.toggle("on", i <= ni));
      ni = ni >= nodes.length ? 0 : ni + 1;
    }, 1100);
  }

  // Scroll reveal
  const rvEls = document.querySelectorAll(".rv");
  if (rvEls.length) {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
    }), { threshold: 0.1 });
    rvEls.forEach((el, i) => {
      el.style.transitionDelay = (i % 4) * 60 + "ms";
      io.observe(el);
    });
  }

  // Card spotlight
  document.querySelectorAll(".card").forEach(c => c.addEventListener("mousemove", e => {
    const r = c.getBoundingClientRect();
    c.style.setProperty("--x", (e.clientX - r.left) + "px");
    c.style.setProperty("--y", (e.clientY - r.top) + "px");
  }));

  // Currency toggle
  const toggleBtns = document.querySelectorAll(".toggle button");
  if (toggleBtns.length) {
    toggleBtns.forEach(b => b.addEventListener("click", () => {
      toggleBtns.forEach(x => x.classList.remove("act"));
      b.classList.add("act");
      document.querySelectorAll(".price").forEach(p => {
        p.innerHTML = p.dataset[b.dataset.cur] + "<small> onwards</small>";
      });
    }));
  }

  // Enquiry Form
  const form = document.getElementById("form");
  if (form) {
    form.addEventListener("submit", async e => {
      e.preventDefault();
      const f = e.target;
      const msg = document.getElementById("fmsg");
      const btn = f.querySelector("button[type=submit]");
      const get = n => (f.elements[n] && f.elements[n].value || "").trim();
      const show = (text, isErr) => { msg.classList.toggle("err", !!isErr); msg.innerHTML = text; };

      if (get("_honey")) return;
      if (!get("name") || !get("email")) { show("Please add your name and email.", true); return; }
      if (!/^\S+@\S+\.\S+$/.test(get("email"))) { show("Please check your email address.", true); return; }

      btn.disabled = true;
      btn.textContent = "Sending…";
      show("");
      try {
        const res = await fetch(CONFIG.formEndpoint, {
          method: "POST",
          headers: { "Content-Type": "application/json", "Accept": "application/json" },
          body: JSON.stringify({
            Name: get("name"),
            Business: get("company"),
            email: get("email"),
            Phone: get("phone"),
            Service: get("service"),
            Message: get("msg"),
            _subject: `New enquiry from ${get("name")} | Webkosh website`,
            _cc: CONFIG.ccEmail,
            _template: "table",
            _captcha: "false"
          })
        });
        const data = await res.json();
        if (!res.ok || String(data.success) !== "true") throw new Error(data.message || "Failed");
        show("Thank you! Your enquiry has been sent. We'll reply within 24 hours.");
        f.reset();
      } catch (err) {
        show(`Sorry, that didn't go through. Please <a href="https://wa.me/${CONFIG.whatsapp}" target="_blank" rel="noopener">message us on WhatsApp</a> instead.`, true);
      } finally {
        btn.disabled = false;
        btn.textContent = "Send enquiry →";
      }
    });
  }

  // Interactive AI / WhatsApp Demo Bot Engine (used by both inline playground & floating drawer)
  const BOT_DATA = {
    en: {
      greeting: "Hi! I'm Webkosh's demo AI assistant. Ask me about websites, CRM, WhatsApp bots, pricing, or try a clinic/real-estate flow.",
      chips: [
        { label: "Pricing & packages", q: "What are your prices?" },
        { label: "Clinic bot demo", q: "Show me how a clinic bot works" },
        { label: "CRM + WhatsApp", q: "How does CRM + WhatsApp automation work?" },
        { label: "Book a free call", q: "How do I book a call?" }
      ],
      replies: [
        {
          match: /price|cost|plan|quote|charge|inr|usd|rupee/i,
          text: "Our fixed starting packages:\n• Launch Website: ₹14,999 ($349) — 5–7 pages, mobile-first, WhatsApp & SEO\n• Growth (Website + CRM + Bot): ₹39,999 ($899)\n• AI Custom Agent: ₹74,999 ($1,799)\n\nWant a custom quote on WhatsApp?"
        },
        {
          match: /clinic|doctor|hospital|appointment|patient/i,
          text: "Sample Clinic Flow:\n1) Patient messages 'Need dental checkup tomorrow'\n2) Bot replies in 15 sec with doctor slots\n3) Picks 5:30 PM -> saved to CRM + reminder sent 2 hrs before visit.\n\nNo missed calls after 8 PM."
        },
        {
          match: /coaching|student|admission|course|institute|school/i,
          text: "Sample Coaching Flow:\n1) Student fills form -> WhatsApp sends brochure PDF + fee structure in 30 sec\n2) Bot asks target exam & city\n3) Hot leads get assigned to a counsellor with auto follow-up reminders."
        },
        {
          match: /real\s?estate|property|flat|plot|visit/i,
          text: "Sample Real Estate Flow:\n1) Buyer clicks ad -> WhatsApp bot shares floor plan & budget options\n2) Qualifies budget + timeline\n3) Books weekend site visit directly on your sales team's calendar."
        },
        {
          match: /ca|tax|gst|audit|accounting|firm/i,
          text: "Sample CA Firm Flow:\n1) Client sends GST/ITR query -> Bot shares checklist of documents\n2) Auto-reminds clients before filing due dates\n3) Tracks pending documents inside a simple CRM."
        },
        {
          match: /crm|whatsapp|autom|lead|flow|how/i,
          text: "Whenever someone submits your website form or ad, our automation:\n1) Saves them to Zoho/HubSpot\n2) Sends a personalized WhatsApp reply in <60 seconds\n3) Alerts your team if they don't reply.\n\nEverything stays in one dashboard."
        },
        {
          match: /time|long|days|week|launch/i,
          text: "A standard 5–7 page website goes live in 7–14 working days once we have your text and photos. CRM + WhatsApp setups typically take 2–3 weeks."
        },
        {
          match: /call|book|contact|meet|demo|whatsapp/i,
          text: "You can book a free 30-min call directly with founder Sanjay Kumar Singh:\n• WhatsApp: +91 93959 71997\n• Email: info@webkoshtechnologies.com\n• Based in: Assam, India (Mon–Sat, 10 AM – 7 PM IST)"
        }
      ],
      fallback: "Great question! In a live setup, I'd pull this straight from your business FAQs & pricing sheet. For a tailored answer, message us on WhatsApp (+91 93959 71997) or try clicking one of the quick topics below."
    },
    hi: {
      greeting: "नमस्ते! मैं Webkosh का डेमो AI असिस्टेंट हूँ। आप वेबसाइट, CRM, WhatsApp बॉट या प्राइसिंग के बारे में कुछ भी पूछ सकते हैं।",
      chips: [
        { label: "प्राइसिंग जानें", q: "प्राइस और पैकेज क्या हैं?" },
        { label: "क्लिनिक डेमो", q: "क्लिनिक के लिए बॉट कैसे काम करता है?" },
        { label: "CRM + WhatsApp", q: "CRM और WhatsApp ऑटोमेशन कैसे काम करता है?" },
        { label: "फ्री कॉल बुक करें", q: "कॉल कैसे बुक करें?" }
      ],
      replies: [
        {
          match: /प्राइस|price|cost|कितन|पैकेज|रुप|rupee|fee/i,
          text: "हमारे शुरुआती फिक्स्ड पैकेज:\n• Launch वेबसाइट: ₹14,999 से\n• Growth (वेबसाइट + CRM + बॉट): ₹39,999 से\n• AI Custom एजेंट: ₹74,999 से\n\nफ्री कॉल पर हम आपके काम के हिसाब से सही कोट देते हैं।"
        },
        {
          match: /क्लिनिक|clinic|डॉक्टर|doctor|अपॉइंटमेंट/i,
          text: "क्लिनिक डेमो फ्लो:\n1) मरीज़ रात 11 बजे भी WhatsApp करता है\n2) बॉट 15 सेकंड में डॉक्टर के खाली स्लॉट भेजता है\n3) बुकिंग कन्फर्म होते ही CRM में सेव और विज़िट से पहले रिमाइंडर!"
        },
        {
          match: /crm|whatsapp|ऑटो|lead|कैसे/i,
          text: "जैसे ही कोई वेबसाइट फॉर्म भरता है:\n1) लीड अपने-आप HubSpot/Zoho CRM में सेव होती है\n2) कस्टमर को 60 सेकंड में WhatsApp रिप्लाई जाता है\n3) आपकी टीम को फॉलो-अप रिमाइंडर मिलता है।"
        },
        {
          match: /कॉल|call|book|बुक|contact|बात/i,
          text: "आप संस्थापक संजय कुमार सिंह से फ्री 30-मिनट कॉल बुक कर सकते हैं:\n• WhatsApp: +91 93959 71997\n• Email: info@webkoshtechnologies.com\n• स्थान: असम, भारत (सोम–शनि, सुबह 10 से शाम 7 बजे IST)"
        }
      ],
      fallback: "बहुत अच्छा सवाल! लाइव सिस्टम में मैं आपके बिज़नेस के डॉक्यूमेंट्स और प्राइस लिस्ट से तुरंत जवाब दूँगा। अपने बिज़नेस के लिए डेमो देखने के लिए WhatsApp (+91 93959 71997) पर मैसेज करें।"
    }
  };

  function setupChatShell(shell) {
    const log = shell.querySelector(".chat-log");
    const chipsBox = shell.querySelector(".chat-chips");
    const input = shell.querySelector(".chat-in input");
    const sendBtn = shell.querySelector(".chat-in button");
    const langBtns = shell.querySelectorAll(".lang-sw button");
    let lang = "en";

    function addMsg(text, who) {
      const div = document.createElement("div");
      div.className = `msg ${who}`;
      div.textContent = text;
      log.appendChild(div);
      log.scrollTop = log.scrollHeight;
    }

    function renderChips() {
      chipsBox.innerHTML = "";
      BOT_DATA[lang].chips.forEach(c => {
        const b = document.createElement("button");
        b.type = "button";
        b.className = "chip";
        b.textContent = c.label;
        b.addEventListener("click", () => handleQuery(c.q));
        chipsBox.appendChild(b);
      });
    }

    function replyFor(q) {
      const rule = BOT_DATA[lang].replies.find(r => r.match.test(q));
      return rule ? rule.text : BOT_DATA[lang].fallback;
    }

    function handleQuery(q) {
      const text = (q || "").trim();
      if (!text) return;
      addMsg(text, "usr");
      if (input) input.value = "";
      setTimeout(() => addMsg(replyFor(text), "bot"), 320);
    }

    function resetLang(newLang) {
      lang = newLang;
      langBtns.forEach(b => b.classList.toggle("act", b.dataset.lang === lang));
      log.innerHTML = "";
      addMsg(BOT_DATA[lang].greeting, "bot");
      renderChips();
    }

    langBtns.forEach(b => b.addEventListener("click", () => resetLang(b.dataset.lang)));
    if (sendBtn && input) {
      sendBtn.addEventListener("click", () => handleQuery(input.value));
      input.addEventListener("keydown", e => {
        if (e.key === "Enter") { e.preventDefault(); handleQuery(input.value); }
      });
    }
    resetLang("en");
  }

  document.querySelectorAll("[data-chat-shell]").forEach(setupChatShell);

  // Floating drawer launcher
  const fab = document.getElementById("chatFab");
  const drawer = document.getElementById("chatDrawer");
  const closeDrawer = document.getElementById("chatClose");
  if (fab && drawer) {
    fab.addEventListener("click", () => {
      const open = drawer.classList.toggle("open");
      fab.setAttribute("aria-expanded", String(open));
    });
    if (closeDrawer) {
      closeDrawer.addEventListener("click", () => {
        drawer.classList.remove("open");
        fab.setAttribute("aria-expanded", "false");
      });
    }
  }
})();
