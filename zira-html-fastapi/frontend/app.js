(() => {
  'use strict';

  const API_BASE = window.ZIRA_API_URL || (
    location.hostname === 'localhost' && location.port === '8080'
      ? 'http://localhost:8000/api'
      : '/api'
  );

  const icons = {
    analysis: '<circle cx="11" cy="11" r="7"/><path d="m20 20-4.2-4.2M8 12l2-2 2 1 3-4"/>',
    monitor: '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4M7 12l3-3 3 2 4-4"/>',
    document: '<path d="M6 2h9l4 4v16H6z"/><path d="M14 2v5h5M9 13h6M9 17h4"/>',
    growth: '<path d="M3 20h18M6 17v-4M11 17V9M16 17V5M4 10l5-4 4 2 6-6"/>',
    video: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m10 9 5 3-5 3z"/>',
    content: '<path d="M5 3h14v18H5zM8 8h8M8 12h5M8 16h7"/><path d="m17 3 4 4"/>',
    banner: '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 15l3-3 2 2 2-2 3 3"/>',
    chart: '<path d="M4 19V9M10 19V5M16 19v-8M22 19V2"/>',
    users: '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c.5-4 2.5-6 6-6s5.5 2 6 6M14 15c3 0 5 1.7 6 5"/>',
    trophy: '<path d="M8 4h8v5a4 4 0 0 1-8 0zM10 15h4M12 13v4M8 21h8"/><path d="M8 6H4v2a4 4 0 0 0 4 4M16 6h4v2a4 4 0 0 1-4 4"/>',
    globe: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    pen: '<path d="m4 20 4-1 11-11-3-3L5 16zM14 6l3 3"/>',
    rocket: '<path d="M14 4c3-2 5-2 7-2 0 2 0 4-2 7l-6 6-5-5zM8 10l-4 1-2 4 5 1M13 15l-1 5-4 2-1-5"/><circle cx="16" cy="7" r="1"/>',
    shield: '<path d="M12 2 4 5v6c0 5 3.2 8.7 8 11 4.8-2.3 8-6 8-11V5z"/><path d="m8 12 3 3 5-6"/>',
    handshake: '<path d="m8 12 3-3c1-1 2-1 3 0l2 2M2 11l4-4 5 5M22 11l-4-4-5 5M6 15l3 3c1 1 2 1 3 0l6-6"/>',
    diamond: '<path d="m3 8 4-5h10l4 5-9 13zM3 8h18M7 3l5 18M17 3l-5 18"/>',
    bulb: '<path d="M9 18h6M10 22h4M8 15c-2-1.5-3-3.5-3-6a7 7 0 0 1 14 0c0 2.5-1 4.5-3 6l-1 2H9z"/>',
    target: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/><path d="m15 9 6-6"/>',
    heart: '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.6l-1-1a5.5 5.5 0 0 0-7.8 7.8l1 1L12 21l7.8-7.6 1-1a5.5 5.5 0 0 0 0-7.8z"/>',
    briefcase: '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V4h8v3M3 12h18M10 12v2h4v-2"/>',
    search: '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
    email: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    person: '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 4-7 8-7s7 2 8 7"/>',
    crown: '<path d="m4 8 4 4 4-7 4 7 4-4-2 10H6z"/><path d="M7 21h10"/>',
    book: '<path d="M4 4c4-1 7 0 8 2v15c-1-2-4-3-8-2zM20 4c-4-1-7 0-8 2v15c1-2 4-3 8-2z"/>',
    spark: '<path d="m12 2 1.8 5.2L19 9l-5.2 1.8L12 16l-1.8-5.2L5 9l5.2-1.8zM19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
    check: '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>'
  };

  function icon(name, size = 26) {
    const body = icons[name] || icons.spark;
    return `<svg class="z-icon" width="${size}" height="${size}" viewBox="0 0 24 24" aria-hidden="true">${body}</svg>`;
  }

  const nav = [
    ['Home', 'index.html', 'home'],
    ['Services', 'services.html', 'services'],
    ['Packages', 'packages.html', 'packages'],
    ['Our Work', 'work.html', 'work'],
    ['About Us', 'about.html', 'about'],
    ['Blog', 'blog.html', 'blog']
  ];

  function buildHeader() {
    const current = document.body.dataset.page || 'home';
    const target = document.querySelector('[data-site-header]');
    if (!target) return;
    target.innerHTML = `
      <header class="site-header">
        <div class="container header-inner">
          <a class="brand" href="index.html" aria-label="Zira home">
            <img src="assets/images/logo-mark.svg" alt=""><span>zira</span>
          </a>
          <nav class="main-nav" id="mainNav" aria-label="Main navigation">
            ${nav.map(([label, href, key]) => `<a href="${href}" class="${current === key ? 'active' : ''}">${label}</a>`).join('')}
          </nav>
          <button class="btn btn-outline header-cta" type="button" data-open-strategy>Book a Free Strategy Call <span class="icon-arrow">→</span></button>
          <button class="menu-toggle" id="menuToggle" type="button" aria-label="Open menu" aria-controls="mainNav" aria-expanded="false"><span></span><span></span><span></span></button>
        </div>
      </header>`
  }

  function buildFooter() {
    const target = document.querySelector('[data-site-footer]');
    if (!target) return;
    target.innerHTML = `
      <footer class="site-footer">
        <div class="container footer-grid">
          <div class="footer-brand">
            <a class="brand" href="index.html"><img src="assets/images/logo-mark.svg" alt=""><span>zira</span></a>
            <p>Strategy, design, content and growth — one premium system built to turn personal brands into industry authorities.</p>
          </div>
          <div class="footer-col"><h4>Pages</h4><a href="services.html">Services</a><a href="packages.html">Packages</a><a href="work.html">Our Work</a></div>
          <div class="footer-col"><h4>Company</h4><a href="about.html">About Us</a><a href="blog.html">Blog</a><a href="#" data-open-strategy>Contact</a></div>
          <div class="footer-col"><h4>Services</h4><a href="services.html">Brand Strategy</a><a href="services.html">Web Design</a><a href="services.html">Content & SEO</a></div>
        </div>
        <div class="container footer-bottom"><span>© <span id="year"></span> Zira Agency. All rights reserved.</span><span>Built for visionaries, founders and personal brands.</span></div>
      </footer>`;
  }

  function buildModal() {
    const target = document.querySelector('[data-strategy-modal]');
    if (!target) return;
    target.innerHTML = `
      <div class="modal" id="strategyModal" role="dialog" aria-modal="true" aria-labelledby="strategyTitle">
        <div class="modal-card glass-panel">
          <button class="modal-close" type="button" data-close-modal aria-label="Close">✕</button>
          <span class="kicker">FREE STRATEGY CALL</span>
          <h2 id="strategyTitle">Let’s Build Your Growth Plan.</h2>
          <p class="muted">Tell us where your brand is today and what you want to achieve. We’ll reply with the next practical step.</p>
          <form id="strategyForm" class="form-grid">
            <div class="field"><label for="leadName">Name</label><input id="leadName" name="name" required minlength="2" autocomplete="name"></div>
            <div class="field"><label for="leadEmail">Email</label><input id="leadEmail" name="email" required type="email" autocomplete="email"></div>
            <div class="field"><label for="leadCompany">Company / Brand</label><input id="leadCompany" name="company" autocomplete="organization"></div>
            <div class="field"><label for="leadBudget">Estimated budget</label><select id="leadBudget" name="budget"><option value="">Select a range</option><option>$1k – $3k</option><option>$3k – $6k</option><option>$6k – $10k</option><option>$10k+</option></select></div>
            <div class="field full"><label for="leadMessage">What do you need help with?</label><textarea id="leadMessage" name="message" required minlength="10" placeholder="Brand strategy, website, content, growth..."></textarea></div>
            <div class="field full"><button class="btn btn-primary" type="submit">Request My Strategy Call <span class="icon-arrow">→</span></button><div class="form-message" id="strategyMessage" aria-live="polite"></div></div>
          </form>
        </div>
      </div>`;
  }

  function replaceIcons() {
    document.querySelectorAll('[data-icon]').forEach((el) => {
      el.innerHTML = icon(el.dataset.icon, Number(el.dataset.size || 26));
    });
  }

  function setupMenu() {
    const toggle = document.getElementById('menuToggle');
    const navEl = document.getElementById('mainNav');
    if (!toggle || !navEl) return;
    toggle.addEventListener('click', () => {
      const open = navEl.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
    });
    navEl.addEventListener('click', () => {
      navEl.classList.remove('open');
      toggle.setAttribute('aria-expanded', 'false');
    });
  }

  function setupModal() {
    const modal = document.getElementById('strategyModal');
    if (!modal) return;
    const close = () => { modal.classList.remove('open'); document.body.style.overflow = ''; };
    const open = () => { modal.classList.add('open'); document.body.style.overflow = 'hidden'; setTimeout(() => document.getElementById('leadName')?.focus(), 50); };
    document.querySelectorAll('[data-open-strategy]').forEach((el) => el.addEventListener('click', (event) => { event.preventDefault(); open(); }));
    modal.querySelector('[data-close-modal]')?.addEventListener('click', close);
    modal.addEventListener('click', (event) => { if (event.target === modal) close(); });
    document.addEventListener('keydown', (event) => { if (event.key === 'Escape') close(); });
  }

  async function postJSON(path, payload) {
    const response = await fetch(`${API_BASE}${path}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    if (!response.ok) {
      let detail = 'Something went wrong. Please try again.';
      try { detail = (await response.json()).detail || detail; } catch (_) {}
      throw new Error(Array.isArray(detail) ? detail[0]?.msg || 'Invalid form data.' : detail);
    }
    return response.json();
  }

  function setupForms() {
    const leadForm = document.getElementById('strategyForm');
    if (leadForm) {
      leadForm.addEventListener('submit', async (event) => {
        event.preventDefault();
        const message = document.getElementById('strategyMessage');
        const submit = leadForm.querySelector('button[type="submit"]');
        const data = Object.fromEntries(new FormData(leadForm).entries());
        message.textContent = 'Sending your request…';
        submit.disabled = true;
        try {
          await postJSON('/leads', data);
          leadForm.reset();
          message.textContent = 'Your request was received. We’ll be in touch shortly.';
        } catch (error) {
          message.textContent = error.message.includes('Failed to fetch')
            ? 'The design is running, but FastAPI is offline. Start the backend and submit again.'
            : error.message;
        } finally {
          submit.disabled = false;
        }
      });
    }

    document.querySelectorAll('.newsletter-form').forEach((form) => {
      form.addEventListener('submit', async (event) => {
        event.preventDefault();
        const input = form.querySelector('input[type="email"]');
        const note = form.querySelector('.form-message');
        const button = form.querySelector('button');
        note.textContent = 'Subscribing…';
        button.disabled = true;
        try {
          await postJSON('/newsletter', { email: input.value });
          form.reset();
          note.textContent = 'You’re on the list.';
        } catch (error) {
          note.textContent = error.message.includes('Failed to fetch') ? 'Start FastAPI to save subscriptions.' : error.message;
        } finally {
          button.disabled = false;
        }
      });
    });
  }

  function setupWorkFilters() {
    const buttons = [...document.querySelectorAll('[data-work-filter]')];
    const cards = [...document.querySelectorAll('[data-project-category]')];
    if (!buttons.length) return;
    buttons.forEach((button) => button.addEventListener('click', () => {
      buttons.forEach((item) => item.classList.remove('active'));
      button.classList.add('active');
      const filter = button.dataset.workFilter;
      cards.forEach((card) => {
        const visible = filter === 'all' || card.dataset.projectCategory.split('|').includes(filter);
        card.classList.toggle('hidden-card', !visible);
      });
    }));
  }

  function setupBlogFilters() {
    const search = document.getElementById('articleSearch');
    const tabs = [...document.querySelectorAll('[data-blog-filter]')];
    const cards = [...document.querySelectorAll('[data-article]')];
    if (!cards.length) return;
    let category = 'all';
    const apply = () => {
      const query = (search?.value || '').trim().toLowerCase();
      cards.forEach((card) => {
        const matchesCategory = category === 'all' || card.dataset.articleCategory === category;
        const matchesSearch = !query || card.textContent.toLowerCase().includes(query);
        card.classList.toggle('hidden-card', !(matchesCategory && matchesSearch));
      });
    };
    tabs.forEach((tab) => tab.addEventListener('click', () => {
      tabs.forEach((item) => item.classList.remove('active'));
      tab.classList.add('active');
      category = tab.dataset.blogFilter;
      apply();
    }));
    search?.addEventListener('input', apply);
  }

  function setupReveal() {
    const items = document.querySelectorAll('.reveal');
    if (!('IntersectionObserver' in window)) {
      items.forEach((item) => item.classList.add('visible'));
      return;
    }
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: .08 });
    items.forEach((item) => observer.observe(item));
  }

  function setupCounters() {
    const counters = document.querySelectorAll('[data-counter]');
    counters.forEach((el) => {
      const value = Number(el.dataset.counter || 0);
      const suffix = el.dataset.suffix || '';
      const prefix = el.dataset.prefix || '';
      let started = false;
      const run = () => {
        if (started) return;
        started = true;
        const start = performance.now();
        const duration = 950;
        const tick = (now) => {
          const progress = Math.min(1, (now - start) / duration);
          const eased = 1 - Math.pow(1 - progress, 3);
          const current = value % 1 ? (value * eased).toFixed(1) : Math.round(value * eased);
          el.textContent = `${prefix}${current}${suffix}`;
          if (progress < 1) requestAnimationFrame(tick);
        };
        requestAnimationFrame(tick);
      };
      if ('IntersectionObserver' in window) {
        const observer = new IntersectionObserver((entries) => {
          if (entries[0].isIntersecting) { run(); observer.disconnect(); }
        });
        observer.observe(el);
      } else run();
    });
  }

  buildHeader();
  buildFooter();
  buildModal();
  replaceIcons();
  setupMenu();
  setupModal();
  setupForms();
  setupWorkFilters();
  setupBlogFilters();
  setupReveal();
  setupCounters();
  const year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();
})();
