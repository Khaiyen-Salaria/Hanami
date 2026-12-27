/*
 * Hanami's continuous project journey.
 * Adapted from Barty-Bart/motion-graphics, explainer-engaging (MIT).
 * See assets/licenses/motion-graphics.txt and docs/motion-design.md.
 *
 * Timeline / visual contact sheet (seconds). The website animation is silent.
 *  0.0–2.2   Inquiry: the project enters; brief capture settles.
 *  2.2–3.2   One project travels to scope and planning.
 *  3.2–5.4   Scope: a planning track fills; approval evidence appears.
 *  5.4–6.4   The project falls along its route to review.
 *  6.4–8.6   Review: two illustrative QA checks settle in sequence.
 *  8.6–9.6   The same project travels to handover.
 *  9.6–11.8  Handover: the final record settles; hold the result.
 * 11.8–14.4  Pull out to the full course, then reset during the hold.
 * 14.4–16.0  Return to the first station; frame 16 equals frame 0.
 *
 * seek(t) deterministically renders any frame without frame history.
 * Animation runs only while visible, enabled, and in the viewport.
 */
(() => {
  "use strict";
  const viewport = document.getElementById("workflow-motion");
  if (!viewport) return;
  const camera = document.getElementById("motion-camera");
  const token = document.getElementById("project-token");
  const stations = [...document.querySelectorAll(".motion-station")];
  const buttons = [...document.querySelectorAll("[data-story-step]")];
  const checks = stations.map((station) => station.querySelector(".station-check"));
  const plan = document.getElementById("plan-progress");
  const qa1 = document.querySelector("#qa-check-one path");
  const qa2 = document.querySelector("#qa-check-two path");
  const line = document.getElementById("journey-progress");
  const timeLabel = document.getElementById("story-time");
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const duration = 16;
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const lerp = (a, b, k) => a + (b - a) * k;
  const seg = (t, a, b) => clamp((t - a) / (b - a));
  const ease = (x) => (x = clamp(x), x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
  const kf = (keys) => (t) => {
    if (t <= keys[0][0]) return keys[0][1];
    for (let i = 1; i < keys.length; i++) {
      const [a, va] = keys[i - 1];
      const [b, vb] = keys[i];
      if (t <= b) return lerp(va, vb, ease((t - a) / (b - a)));
    }
    return keys[keys.length - 1][1];
  };
  const camX = kf([[0, 295], [2.2, 295], [3.2, 905], [5.4, 905], [8.6, 905], [9.6, 295], [11.8, 295], [13, 550], [14.4, 550], [16, 295]]);
  const camY = kf([[0, 225], [5.4, 225], [6.4, 655], [11.8, 655], [13, 410], [14.4, 410], [16, 225]]);
  const zoom = kf([[0, 1.2], [2.2, 1.2], [2.7, .82], [3.2, 1.2], [5.4, 1.2], [5.9, .86], [6.4, 1.2], [8.6, 1.2], [9.1, .82], [9.6, 1.2], [11.8, 1.2], [13, .52], [14.4, .52], [16, 1.2]]);
  const pos = (t) => {
    if (t < 2.2) return [365, 260];
    if (t < 3.2) { const u = seg(t, 2.2, 3.2); return [lerp(365, 975, ease(u)), 260 - 24 * Math.sin(Math.PI * u)]; }
    if (t < 5.4) return [975, 260];
    if (t < 6.4) { const u = seg(t, 5.4, 6.4); return [975, lerp(260, 690, u * u)]; }
    if (t < 8.6) return [975, 690];
    if (t < 9.6) { const u = seg(t, 8.6, 9.6); return [lerp(975, 365, ease(u)), 690 - 24 * Math.sin(Math.PI * u)]; }
    if (t < 11.8) return [365, 690];
    if (t < 14.4) {
      const u = ease(seg(t, 11.8, 14.4));
      return [365 - 285 * 3 * u * (1 - u), lerp(690, 260, u * u * (3 - 2 * u))];
    }
    return [365, 260];
  };
  let current = 0;
  let frame = 0;
  let lastTime = null;
  let intersecting = true;
  let active = -1;
  function renderState(t, overview = false) {
    const reset = 1 - ease(seg(t, 13.6, 15.6));
    const completed = overview ? [1, 1, 1, 1] : [ease(seg(t, .25, 1.4)), ease(seg(t, 3.4, 4.8)), ease(seg(t, 7.3, 8.3)), ease(seg(t, 9.8, 10.8))].map((value) => value * reset);
    const stage = overview || t >= 11.8 ? -1 : t < 3.2 ? 0 : t < 6.4 ? 1 : t < 9.6 ? 2 : 3;
    const z = overview ? .52 : zoom(t);
    const cx = overview ? 550 : camX(t);
    const cy = overview ? 410 : camY(t);
    camera.setAttribute("transform", `translate(${320 - cx * z} ${260 - cy * z}) scale(${z})`);
    const [x, y] = overview ? [365, 690] : pos(t);
    const reveal = overview ? 1 : ease(seg(t, 11.8, 13)) * (1 - ease(seg(t, 14.4, 16)));
    let impact = 0;
    if (!overview) for (const time of [0, 3.2, 6.4, 9.6]) impact = Math.max(impact, Math.max(0, 1 - (t - time) / .15) * Number(t >= time));
    token.setAttribute("transform", `translate(${x} ${y}) scale(${(1 + reveal * .7) * (1 + impact * .1)} ${(1 + reveal * .7) * (1 - impact * .08)})`);
    checks.forEach((check, i) => { check.style.opacity = String(completed[i]); });
    plan.setAttribute("width", String(220 * completed[1]));
    qa1.style.opacity = String(overview ? 1 : ease(seg(t, 6.8, 7.4)) * reset);
    qa2.style.opacity = String(completed[2]);
    line.style.strokeDashoffset = String(100 * (1 - (overview ? 1 : ease(seg(t, 2.2, 9.6)) * reset)));
    if (stage !== active) {
      active = stage;
      stations.forEach((station, i) => { station.dataset.active = String(i === stage); });
      buttons.forEach((button, i) => button.setAttribute("aria-pressed", String(i === stage)));
    }
    timeLabel.textContent = overview ? "FULL WORKFLOW" : `00:${String(Math.floor(t)).padStart(2, "0")} / 00:16`;
  }
  function seek(t) {
    current = ((Number(t) || 0) % duration + duration) % duration;
    renderState(current);
  }
  const allowed = () => intersecting && !document.hidden && !reduced.matches && document.documentElement.classList.contains("motion-running");
  function tick(now) {
    frame = 0;
    if (!allowed()) { lastTime = null; return; }
    if (lastTime !== null) current = (current + Math.min((now - lastTime) / 1000, .1)) % duration;
    lastTime = now;
    renderState(current);
    frame = requestAnimationFrame(tick);
  }
  function sync() {
    if (frame) cancelAnimationFrame(frame);
    frame = 0;
    lastTime = null;
    if (reduced.matches) renderState(0, true);
    else if (allowed()) frame = requestAnimationFrame(tick);
  }
  buttons.forEach((button, i) => {
    button.disabled = false;
    button.addEventListener("click", () => {
      document.dispatchEvent(new CustomEvent("hanami:requestpause"));
      seek([1.8, 5.1, 8.4, 11.3][i]);
    });
  });
  document.addEventListener("hanami:motionchange", sync);
  document.addEventListener("visibilitychange", sync);
  reduced.addEventListener("change", sync);
  if ("IntersectionObserver" in window) new IntersectionObserver((entries) => {
    intersecting = entries[0].isIntersecting;
    sync();
  }, { threshold: .08 }).observe(viewport);
  const initiallyPaused = !document.documentElement.classList.contains("motion-running");
  renderState(0, initiallyPaused || reduced.matches);
  window.HanamiMotion = Object.freeze({ duration, seek, overview: () => renderState(0, true), get time() { return current; }, get running() { return Boolean(frame); } });
  sync();
})();
