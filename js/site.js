/* mamidevs.github.io — motion layer. No dependencies.
   Everything here is enhancement: the page reads without it. */
(() => {
  "use strict";
  const root = document.documentElement;
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* 1. Reveal on scroll. Each kind of block has its own entrance in the stylesheet. */
  const targets = document.querySelectorAll("[data-r]");
  if (still || !("IntersectionObserver" in window)) {
    targets.forEach((el) => el.classList.add("in"));
  } else {
    const seen = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (!entry.isIntersecting) continue;
          entry.target.classList.add("in");
          seen.unobserve(entry.target);
        }
      },
      { rootMargin: "0px 0px -6% 0px", threshold: 0.06 }
    );
    targets.forEach((el) => seen.observe(el));
  }

  /* 2. Scroll drives the camera over the terrain, the veil, and the pulse on the systems spine. */
  const spine = document.querySelector(".layers");
  const shot = document.querySelector(".scene img");
  const veil = document.querySelector(".veil");
  let ticking = false;
  const onScroll = () => {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      const max = Math.max(1, root.scrollHeight - innerHeight);
      // Written on the two elements that read them, so the rest of the page is not restyled.
      if (shot) shot.style.setProperty("--p", (scrollY / max).toFixed(4));
      if (veil) veil.style.setProperty("--h", Math.min(1, scrollY / (innerHeight * 0.85)).toFixed(3));
      if (spine) {
        const box = spine.getBoundingClientRect();
        const at = (innerHeight * 0.5 - box.top) / Math.max(1, box.height);
        spine.style.setProperty("--sp", Math.min(1, Math.max(0, at)).toFixed(4));
      }
      ticking = false;
    });
  };
  addEventListener("scroll", onScroll, { passive: true });
  addEventListener("resize", onScroll, { passive: true });
  onScroll();

  /* 3. The dock marks the section in view. */
  const links = new Map();
  document.querySelectorAll(".bar ul a").forEach((a) => links.set(a.getAttribute("href").slice(1), a));
  if ("IntersectionObserver" in window) {
    const spy = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (!entry.isIntersecting) continue;
          links.forEach((a) => a.classList.remove("on"));
          const a = links.get(entry.target.id);
          if (a) a.classList.add("on");
        }
      },
      { rootMargin: "-40% 0px -55% 0px" }
    );
    links.forEach((_, id) => {
      const el = document.getElementById(id);
      if (el) spy.observe(el);
    });
  }

  /* 4. The pointer is a light source for every glass surface: each one gets the
        pointer's position in its own coordinates, lights up when the pointer is near,
        and slides its streak the opposite way, like a reflection. */
  const panes = [...document.querySelectorAll(".glass")];
  const touchOnly = matchMedia("(hover: none)").matches; // no pointer to reflect, and scrolling stays cheap
  if (!still && !touchOnly && panes.length) {
    const REACH = 150; // px around a pane in which it starts to catch the light
    let px = -9999, py = -9999, queued = false;
    const shine = () => {
      queued = false;
      for (const pane of panes) {
        const box = pane.getBoundingClientRect();
        if (box.bottom < -REACH || box.top > innerHeight + REACH) { pane.style.setProperty("--lit", "0"); continue; }
        const near = px > box.left - REACH && px < box.right + REACH && py > box.top - REACH && py < box.bottom + REACH;
        pane.style.setProperty("--lit", near ? "1" : "0");
        if (!near) continue;
        const x = px - box.left, y = py - box.top;
        pane.style.setProperty("--mx", `${x.toFixed(1)}px`);
        pane.style.setProperty("--my", `${y.toFixed(1)}px`);
        pane.style.setProperty("--sx", `${(100 - (x / Math.max(1, box.width)) * 100).toFixed(1)}%`);
      }
    };
    const ask = () => { if (!queued) { queued = true; requestAnimationFrame(shine); } };
    addEventListener("pointermove", (ev) => { px = ev.clientX; py = ev.clientY; ask(); }, { passive: true });
    addEventListener("scroll", ask, { passive: true });
    document.addEventListener("pointerleave", () => { px = py = -9999; ask(); });
  }

  /* 5. Cards open and close at reading speed, in place. The card never changes column or
        width; only its own height moves, and it is brought into view if it ends up cut off. */
  const cards = [...document.querySelectorAll("details.card")];
  const settle = (card) => {
    const box = card.getBoundingClientRect();
    if (box.top < 96 || box.bottom > innerHeight - 16) card.scrollIntoView({ block: "nearest", behavior: still ? "auto" : "smooth" });
  };
  const toggle = (card, open) => {
    const more = card.querySelector(".more");
    if (card._anim) { card._anim.cancel(); card._anim = null; }
    if (still || !more || !more.animate) { card.open = open; if (open) settle(card); return; }
    if (open) card.open = true;
    const full = more.scrollHeight;
    const frames = [{ height: "0px", opacity: 0 }, { height: `${full}px`, opacity: 1 }];
    card._anim = more.animate(open ? frames : frames.reverse(), { duration: open ? 640 : 460, easing: "cubic-bezier(0.22, 1, 0.36, 1)" });
    card._anim.onfinish = () => { card._anim = null; if (!open) card.open = false; else settle(card); };
  };
  cards.forEach((card) => {
    card.querySelector("summary").addEventListener("click", (ev) => {
      ev.preventDefault();
      const closing = card.open && !(card._anim && card._closing);
      card._closing = closing;
      toggle(card, !closing);
    });
  });
  /* A hash that names a system opens its card. */
  const openFromHash = () => {
    const el = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (el && el.tagName === "DETAILS" && !el.open) { el._closing = false; toggle(el, true); }
  };
  addEventListener("hashchange", openFromHash);
  openFromHash();

  /* 6. Flow field over the whole terrain: streaks drifting like traffic across the land. */
  const canvas = document.querySelector(".flow");
  if (!canvas || still) return;
  const ctx = canvas.getContext("2d");
  const small = matchMedia("(max-width: 760px)").matches;
  const gap = small ? 42 : 33; // ms between frames: about 24 and 30 fps
  let w = 0, h = 0, dpr = 1, running = false, raf = 0, last = 0;
  const pointer = { x: -9999, y: -9999 };
  let parts = [];

  const field = (x, y, t) => {
    // Layered sines stand in for noise: cheap, smooth, and it never visibly repeats.
    const a = Math.sin(x * 0.0021 + t * 0.00011) + Math.cos(y * 0.0027 - t * 0.00008);
    const b = Math.sin((x + y) * 0.0013 + t * 0.00006);
    return (a + b) * 1.1 - 0.6; // bias up and to the right, along the route
  };
  const spawn = (p, anywhere) => {
    const fromLeft = Math.random() < 0.5;
    p.x = anywhere ? Math.random() * w : fromLeft ? -10 : Math.random() * w;
    p.y = anywhere ? Math.random() * h : fromLeft ? Math.random() * h : h + 10;
    p.life = 0;
    p.span = 240 + Math.random() * 460;
    p.speed = 0.5 + Math.random() * 0.9;
    p.moss = Math.random() < 0.38;
    p.wide = Math.random() < 0.2;
    return p;
  };
  const size = () => {
    // The canvas box, not the window: a phone's toolbar sliding away must not reset the field.
    const cw = canvas.clientWidth, ch = canvas.clientHeight;
    if (cw === w && ch === h) return;
    dpr = Math.min(devicePixelRatio || 1, small ? 1.25 : 1.5);
    w = cw;
    h = ch;
    canvas.width = Math.round(w * dpr);
    canvas.height = Math.round(h * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const count = Math.round(Math.min(small ? 60 : 150, Math.max(40, (w * h) / 10500)));
    parts = Array.from({ length: count }, () => spawn({}, true));
  };
  const frame = (now) => {
    if (!running) return;
    raf = requestAnimationFrame(frame);
    const dt = now - last;
    if (dt < gap) return;
    last = now;
    const step = Math.min(60, dt) * 0.1;
    // Fade what is already drawn instead of clearing: that is what leaves the trails.
    ctx.globalCompositeOperation = "destination-out";
    ctx.fillStyle = "rgba(0,0,0,0.07)";
    ctx.fillRect(0, 0, w, h);
    ctx.globalCompositeOperation = "lighter";
    ctx.lineCap = "round";
    for (const p of parts) {
      const angle = field(p.x, p.y, now);
      let vx = Math.cos(angle) * p.speed;
      let vy = Math.sin(angle) * p.speed;
      const dx = p.x - pointer.x, dy = p.y - pointer.y;
      const d2 = dx * dx + dy * dy;
      if (d2 < 32400) { // the pointer parts the flow
        const push = ((1 - d2 / 32400) * 2.2) / (Math.sqrt(d2) + 1);
        vx += dx * push;
        vy += dy * push;
      }
      const nx = p.x + vx * step, ny = p.y + vy * step;
      const fade = Math.sin(Math.min(1, p.life / p.span) * Math.PI);
      ctx.lineWidth = p.wide ? 1.8 : 1.1;
      ctx.strokeStyle = p.moss ? `rgba(181,209,149,${0.55 * fade})` : `rgba(236,238,234,${0.36 * fade})`;
      ctx.beginPath();
      ctx.moveTo(p.x, p.y);
      ctx.lineTo(nx, ny);
      ctx.stroke();
      p.x = nx; p.y = ny; p.life += step;
      if (p.life > p.span || nx < -20 || nx > w + 20 || ny < -20 || ny > h + 20) spawn(p, true);
    }
  };
  const start = () => { if (!running) { running = true; last = 0; raf = requestAnimationFrame(frame); } };
  const stop = () => { running = false; cancelAnimationFrame(raf); };

  size();
  let resizeTimer = 0;
  addEventListener("resize", () => { clearTimeout(resizeTimer); resizeTimer = setTimeout(size, 160); }, { passive: true });
  addEventListener("pointermove", (ev) => { pointer.x = ev.clientX; pointer.y = ev.clientY; }, { passive: true });
  document.addEventListener("pointerleave", () => { pointer.x = pointer.y = -9999; });
  // Spend frames only while the tab is visible.
  document.addEventListener("visibilitychange", () => (document.hidden ? stop() : start()));
  if (!document.hidden) start();
  // On a phone the field rests while the page is being scrolled, so the scroll gets every frame.
  if (small) {
    let idle = 0;
    addEventListener("scroll", () => {
      stop();
      clearTimeout(idle);
      idle = setTimeout(() => { if (!document.hidden) start(); }, 180);
    }, { passive: true });
  }
})();
