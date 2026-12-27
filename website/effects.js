// Shared, optional motion. Content is visible and links work before this file runs.
(() => {
  "use strict";
  const root = document.documentElement;
  const allowed = () => root.classList.contains("motion-running");
  const active = new Set();
  function animate(element, frames, options) {
    if (!allowed() || !element?.animate) return;
    const animation = element.animate(frames, options);
    active.add(animation);
    animation.finished.catch(() => {}).finally(() => active.delete(animation));
  }
  document.addEventListener("hanami:motionchange", () => {
    if (allowed()) return;
    active.forEach(animation => animation.finish());
  });

  if ("IntersectionObserver" in window) {
    const selectors = ".support-copy,.support-card,.section-heading,.workspace-gallery,.feature-card,.lifecycle-grid>li,.ownership-copy,.ownership-diagram,.os-card,.resource-list>a,.faq-intro,.faq-list>details,.closing,.search-panel,.library-heading,.library-card,.library-reference,.prose>h2,.faq-group>h2";
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        observer.unobserve(entry.target);
        entry.target.classList.add("is-visible");
        const siblings = [...entry.target.parentElement.children];
        const stagger = entry.target.matches(".feature-card,.os-card,.library-card,.lifecycle-grid>li,.resource-list>a") ? Math.min(siblings.indexOf(entry.target), 3) * 75 : 0;
        animate(entry.target,
          [{ transform: "translateY(28px)" }, { transform: "translateY(0)" }],
          { duration: 900, delay: stagger, easing: "cubic-bezier(.22,1,.36,1)" }
        );
      });
    }, { threshold: .12, rootMargin: "0px 0px -35px 0px" });
    document.querySelectorAll(selectors).forEach(element => observer.observe(element));
  }

  // Pointer effects stay local to the hovered surface, with no permanent frame loop.
  const pointer = matchMedia("(hover: hover) and (pointer: fine)");
  document.querySelectorAll(".support-card,.feature-card,.os-card,.library-card,.ownership-diagram,.workspace-gallery").forEach(element => {
    let frame = 0;
    const reset = () => {
      cancelAnimationFrame(frame);
      element.style.removeProperty("--pointer-x");
      element.style.removeProperty("--pointer-y");
      element.style.removeProperty("--tilt-x");
      element.style.removeProperty("--tilt-y");
    };
    element.addEventListener("pointermove", event => {
      if (!allowed() || !pointer.matches) return;
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => {
        const box = element.getBoundingClientRect();
        const x = Math.max(0, Math.min(1, (event.clientX - box.left) / box.width));
        const y = Math.max(0, Math.min(1, (event.clientY - box.top) / box.height));
        element.style.setProperty("--pointer-x", `${x * 100}%`);
        element.style.setProperty("--pointer-y", `${y * 100}%`);
        if (element.classList.contains("workspace-gallery")) {
          element.style.setProperty("--tilt-x", `${(0.5 - y) * 3}deg`);
          element.style.setProperty("--tilt-y", `${(x - 0.5) * 4}deg`);
        }
      });
    });
    element.addEventListener("pointerleave", reset);
    pointer.addEventListener("change", reset);
    document.addEventListener("hanami:motionchange", () => { if (!allowed()) reset(); });
  });
  document.addEventListener("hanami:previewchange", () => {
    animate(document.querySelector("#workspace-image"),
      [{ opacity: .6, transform: "scale(1.015)" }, { opacity: 1, transform: "scale(1)" }],
      { duration: 420, easing: "cubic-bezier(.22,1,.36,1)" }
    );
  });
})();
