(() => {
  "use strict";
  const root = document.documentElement;
  root.classList.add("js");

  const themeButton = document.querySelector(".theme-toggle");
  function updateTheme() {
    const dark = root.dataset.theme === "dark";
    themeButton?.setAttribute("aria-label", `Switch to ${dark ? "light" : "dark"} mode`);
    document.querySelector('meta[name="theme-color"]')?.setAttribute("content", dark ? "#071323" : "#f4f7fb");
  }
  if (themeButton) {
    themeButton.hidden = false;
    themeButton.addEventListener("click", () => {
      root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
      try { localStorage.setItem("hanami-site-theme", root.dataset.theme); } catch { /* Optional. */ }
      updateTheme();
    });
    updateTheme();
  }

  const menu = document.querySelector(".menu-toggle");
  const nav = document.querySelector("#main-nav");
  function closeMenu(focusMenu = false) {
    nav?.classList.remove("is-open");
    menu?.setAttribute("aria-expanded", "false");
    menu?.setAttribute("aria-label", "Open navigation");
    if (focusMenu) menu?.focus();
  }
  if (menu && nav) {
    menu.hidden = false;
    menu.addEventListener("click", () => {
      const open = menu.getAttribute("aria-expanded") !== "true";
      menu.setAttribute("aria-expanded", String(open));
      menu.setAttribute("aria-label", open ? "Close navigation" : "Open navigation");
      nav.classList.toggle("is-open", open);
      if (open) nav.querySelector("a")?.focus();
    });
    nav.addEventListener("click", (event) => {
      const link = event.target.closest("a[href]");
      if (!link) return;
      closeMenu();
      if (!link.getAttribute("href").startsWith("#")) return;
      const target = document.getElementById(link.hash.slice(1));
      target?.setAttribute("tabindex", "-1");
      target?.focus({ preventScroll: true });
    });
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && menu.getAttribute("aria-expanded") === "true") closeMenu(true);
    });
    document.addEventListener("click", (event) => {
      if (!event.target.closest(".site-header")) closeMenu();
    });
    document.querySelector(".site-header").addEventListener("focusout", (event) => {
      if (!event.currentTarget.contains(event.relatedTarget)) closeMenu();
    });
    matchMedia("(min-width: 761px)").addEventListener("change", () => {
      // Keep keyboard focus reachable when desktop navigation becomes a collapsed menu.
      const focusMenu = getComputedStyle(menu).display !== "none" && nav.contains(document.activeElement);
      closeMenu(focusMenu);
    });
  }

  const motionButtons = [...document.querySelectorAll(".motion-toggle")];
  const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)");
  let paused = false;
  try { paused = localStorage.getItem("hanami-site-motion") === "paused"; } catch { /* Optional. */ }
  function updateMotion() {
    const reduced = reducedMotion.matches;
    root.classList.toggle("motion-running", !paused && !reduced && !document.hidden);
    motionButtons.forEach((motionButton) => {
      motionButton.hidden = false;
      motionButton.disabled = reduced;
      motionButton.setAttribute("aria-label", reduced ? "Reduced motion enabled" : paused ? "Play motion" : "Pause motion");
      motionButton.title = motionButton.getAttribute("aria-label");
      motionButton.setAttribute("aria-pressed", String(paused || reduced));
      motionButton.querySelector(".motion-label").textContent = reduced ? "Reduced motion" : paused ? "Play motion" : "Pause motion";
      // Draw this decorative icon in CSS so Roman-numeral text is not treated as a label.
      motionButton.querySelector(".motion-symbol").textContent = "";
    });
    document.dispatchEvent(new CustomEvent("hanami:motionchange"));
  }
  motionButtons.forEach((motionButton) => motionButton.addEventListener("click", () => {
    paused = !paused;
    try { localStorage.setItem("hanami-site-motion", paused ? "paused" : "running"); } catch { /* Optional. */ }
    updateMotion();
  }));
  document.addEventListener("hanami:requestpause", () => {
    paused = true;
    try { localStorage.setItem("hanami-site-motion", "paused"); } catch { /* Optional. */ }
    updateMotion();
  });
  reducedMotion.addEventListener("change", updateMotion);
  document.addEventListener("visibilitychange", updateMotion);
  updateMotion();

  const previews = {
    dashboard: { alt: "Hanami dashboard with active projects, upcoming tasks, and outstanding invoices in a fictional demonstration workspace.", caption: "The dashboard, with everything in context.", label: "dashboard" },
    clients: { alt: "Hanami client records showing fictional demonstration businesses and their contact details.", caption: "Client relationships, with the details close at hand.", label: "clients" },
    "task-board": { alt: "Hanami project task board showing fictional demonstration tasks organized by their status.", caption: "The project board, with a place for every next step.", label: "project board" },
    invoices: { alt: "Hanami invoice list showing fictional demonstration invoices and their payment status.", caption: "Invoices, connected to the business behind the work.", label: "invoices" },
  };
  const controls = document.querySelector(".preview-controls");
  const screenshot = document.querySelector("#workspace-image");
  const screenshotLink = document.querySelector(".screenshot-link");
  let request = 0;
  if (controls && screenshot && screenshotLink) {
    controls.hidden = false;
    controls.addEventListener("click", async (event) => {
      const button = event.target.closest("button[data-preview]");
      if (!button) return;
      if (button.getAttribute("aria-pressed") === "true") {
        request += 1;
        controls.removeAttribute("aria-busy");
        return;
      }
      const entry = previews[button.dataset.preview];
      if (!entry) return;
      const currentRequest = ++request;
      const src = `assets/screenshots/${button.dataset.preview}.png`;
      controls.setAttribute("aria-busy", "true");
      try {
        const image = new Image();
        image.src = src;
        await image.decode();
        if (currentRequest !== request) return;
        screenshot.src = src;
        screenshot.alt = entry.alt;
        screenshotLink.href = src;
        screenshotLink.setAttribute("aria-label", `Open the ${entry.label} screenshot at full size`);
        controls.querySelectorAll("button").forEach((item) => item.setAttribute("aria-pressed", String(item === button)));
        document.querySelector("#preview-status").textContent = entry.caption;
        document.dispatchEvent(new CustomEvent("hanami:previewchange"));
      } catch {
        if (currentRequest === request) document.querySelector("#preview-status").textContent = "This preview could not load. Please try again.";
      } finally {
        if (currentRequest === request) controls.removeAttribute("aria-busy");
      }
    });
  }

  const copyButton = document.querySelector(".copy-button");
  let resetCopy;
  if (copyButton && navigator.clipboard && window.isSecureContext) {
    copyButton.hidden = false;
    copyButton.addEventListener("click", async () => {
      const status = document.querySelector("#copy-status");
      try {
        await navigator.clipboard.writeText(document.querySelector("#clone-commands").textContent);
        copyButton.textContent = "Copied!";
        status.textContent = "Repository commands copied to clipboard.";
      } catch {
        copyButton.textContent = "Select to copy";
        status.textContent = "Copy unavailable. Select and copy the commands below.";
        const range = document.createRange();
        range.selectNodeContents(document.querySelector("#clone-commands"));
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
      }
      clearTimeout(resetCopy);
      resetCopy = setTimeout(() => { copyButton.textContent = "Copy commands"; }, 3000);
    });
  }
})();
