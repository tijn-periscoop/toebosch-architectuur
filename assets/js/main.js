// Toebosch Architectuur — interactions
(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  // Mobile menu
  const nav = $("[data-nav]");
  const toggle = $("[data-menu-toggle]");
  if (nav && toggle) {
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", String(open));
    });
    $$(".nav__links a").forEach((a) => a.addEventListener("click", () => nav.classList.remove("is-open")));
  }

  // Reveal on scroll + counters
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const runCounter = (el) => {
    const to = +el.dataset.to, pad = +el.dataset.pad || 2, dur = reduce ? 0 : 1200;
    const t0 = performance.now();
    const tick = (t) => {
      const p = dur ? Math.min(1, (t - t0) / dur) : 1;
      const v = Math.round(to * (1 - Math.pow(1 - p, 3)));
      el.textContent = String(v).padStart(pad, "0");
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        en.target.classList.add("is-visible");
        if (en.target.matches(".counter")) runCounter(en.target);
        io.unobserve(en.target);
      });
    }, { threshold: 0.15 });
    $$(".reveal, .counter").forEach((el) => io.observe(el));
  } else {
    $$(".reveal").forEach((el) => el.classList.add("is-visible"));
    $$(".counter").forEach(runCounter);
  }

  // FAQ: only one open at a time
  $$(".faq__list").forEach((list) => {
    list.addEventListener("toggle", (ev) => {
      if (!ev.target.open) return;
      $$("details", list).forEach((d) => d !== ev.target && (d.open = false));
    }, true);
  });

  // Inspiration slider
  $$("[data-slider]").forEach((slider) => {
    const track = $("[data-track]", slider);
    const slides = $$(".slide", track);
    const count = $("[data-count]", slider);
    const total = String(slides.length).padStart(2, "0");
    const current = () => {
      const x = track.scrollLeft;
      let idx = 0;
      slides.forEach((s, i) => { if (s.offsetLeft - track.offsetLeft <= x + 4) idx = i; });
      return idx;
    };
    const go = (i) => {
      const s = slides[Math.max(0, Math.min(slides.length - 1, i))];
      track.scrollTo({ left: s.offsetLeft - track.offsetLeft });
    };
    $("[data-prev]", slider).addEventListener("click", () => go(current() - 1));
    $("[data-next]", slider).addEventListener("click", () => go(current() + 1));
    track.addEventListener("scroll", () => {
      count.textContent = `${String(current() + 1).padStart(2, "0")} / ${total}`;
    }, { passive: true });
  });

  // Contact form: opens the visitor's mail app with the message filled in
  const form = $("[data-contact-form]");
  if (form) {
    form.addEventListener("submit", (ev) => {
      ev.preventDefault();
      const d = new FormData(form);
      const subject = `${d.get("onderwerp")} – bericht van ${d.get("naam")}`;
      const body = `${d.get("bericht")}\n\n${d.get("naam")}\n${d.get("email")}`;
      location.href = `mailto:${form.dataset.email}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      const note = $("[data-form-note]", form);
      note.hidden = false;
      note.textContent = "Je e-mailprogramma wordt geopend om het bericht te versturen.";
    });
  }

  // Newsletter (no backend yet)
  $$("[data-subscribe]").forEach((f) => f.addEventListener("submit", (ev) => {
    ev.preventDefault();
    const btn = $("button span", f);
    btn.textContent = "Bedankt!";
    f.reset();
  }));
})();
