(() => {
  "use strict";
  const root = document.body.dataset.siteRoot || "";

  const article = document.getElementById("article");
  const progress = document.querySelector(".reading-progress");
  if (article && progress) {
    let queued = false;
    const headings = [...article.querySelectorAll("h2[id]")];
    const toc = [...document.querySelectorAll('.reader-toc a[href^="#"]')];
    const updateReadingPosition = () => {
      queued = false;
      const box = article.getBoundingClientRect();
      const distance = Math.max(1, box.height - innerHeight + 115);
      progress.style.transform = `scaleX(${Math.max(0, Math.min(1, (115 - box.top) / distance))})`;
      let current = "";
      headings.forEach((heading) => { if (heading.getBoundingClientRect().top <= 150) current = heading.id; });
      toc.forEach((link) => {
        if (link.hash === `#${current}`) link.setAttribute("aria-current", "location");
        else link.removeAttribute("aria-current");
      });
    };
    const queue = () => { if (!queued) { queued = true; requestAnimationFrame(updateReadingPosition); } };
    addEventListener("scroll", queue, { passive: true });
    addEventListener("resize", queue);
    updateReadingPosition();
  } else if (progress) progress.hidden = true;

  // The reader's initial mobile disclosure state is set during HTML parsing,
  // so article content does not jump after the first paint.

  document.querySelectorAll(".prose pre").forEach((pre) => {
    const code = pre.querySelector("code");
    if (!code) return;
    code.tabIndex = 0;
    code.setAttribute("aria-label", "Code example; scroll horizontally if needed");
    const toolbar = document.createElement("div");
    toolbar.className = "code-toolbar";
    const label = document.createElement("span");
    const language = [...code.classList].find((name) => name.startsWith("language-"))?.slice(9);
    label.textContent = ({ bash: "Bash / Terminal", powershell: "PowerShell", ini: "Configuration", text: "Reference" })[language] || language || "Reference";
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = "Copy";
    button.setAttribute("aria-label", "Copy code example");
    let timer;
    button.addEventListener("click", async () => {
      const status = document.getElementById("doc-copy-status");
      try {
        await navigator.clipboard.writeText(code.textContent);
        button.textContent = "Copied";
        status.textContent = "Code copied to clipboard.";
      } catch {
        const range = document.createRange();
        range.selectNodeContents(code);
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        button.textContent = "Selected";
        status.textContent = "Clipboard unavailable. Code selected; use your device's copy command.";
      }
      clearTimeout(timer);
      timer = setTimeout(() => { button.textContent = "Copy"; }, 2500);
    });
    toolbar.append(label, button);
    pre.prepend(toolbar);
  });

  const os = document.getElementById("install-os");
  const distro = document.getElementById("install-distro");
  if (os && distro) {
    const panels = [...document.querySelectorAll("[data-install-platform]")];
    const params = new URLSearchParams(location.search);
    if ([...os.options].some((option) => option.value === params.get("os"))) os.value = params.get("os");
    if ([...distro.options].some((option) => option.value === params.get("distro"))) distro.value = params.get("distro");
    const showPanelForHash = () => {
      const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
      const panel = target?.closest("[data-install-platform]");
      if (panel) {
        os.value = panel.dataset.installPlatform;
        if (panel.dataset.installDistro) distro.value = panel.dataset.installDistro;
      }
      return target;
    };
    const update = (save = false) => {
      panels.forEach((panel) => {
        panel.hidden = panel.dataset.installPlatform !== os.value || (os.value === "linux" && panel.dataset.installDistro !== distro.value);
      });
      document.getElementById("distro-field").hidden = os.value !== "linux";
      const name = os.value === "linux" ? distro.selectedOptions[0].textContent : os.selectedOptions[0].textContent;
      document.getElementById("install-selection-status").textContent = `${name} preparation selected. Steps 2–9 below apply to all platforms.`;
      if (save) {
        const url = new URL(location.href);
        url.searchParams.set("os", os.value);
        if (os.value === "linux") url.searchParams.set("distro", distro.value);
        else url.searchParams.delete("distro");
        // A stale platform fragment must not override the newly selected platform on reload.
        if (panels.some((panel) => panel.querySelector(`[id="${CSS.escape(url.hash.slice(1))}"]`))) url.hash = "prepare";
        history.replaceState(null, "", url);
      }
    };
    const initialTarget = showPanelForHash();
    update();
    document.getElementById("install-selector").hidden = false;
    os.addEventListener("change", () => update(true));
    distro.addEventListener("change", () => update(true));
    window.addEventListener("hashchange", () => { const target = showPanelForHash(); update(); target?.scrollIntoView(); });
    if (initialTarget?.closest("[data-install-platform]")) requestAnimationFrame(() => initialTarget.scrollIntoView());
  }

  const faqQuery = document.getElementById("faq-query");
  if (faqQuery) {
    const questions = [...document.querySelectorAll(".faq-group details")];
    const filter = () => {
      const terms = faqQuery.value.toLocaleLowerCase().trim().split(/\s+/).filter(Boolean);
      let matches = 0;
      questions.forEach((item) => {
        item.hidden = !terms.every((term) => item.textContent.toLocaleLowerCase().includes(term));
        if (!item.hidden) matches++;
      });
      document.querySelectorAll(".faq-group").forEach((group) => { group.hidden = ![...group.querySelectorAll("details")].some((item) => !item.hidden); });
      document.getElementById("faq-empty").hidden = matches !== 0;
      document.getElementById("faq-status").textContent = terms.length ? `${matches} of ${questions.length} questions match.` : `${questions.length} questions, organized by topic.`;
    };
    const revealAnswer = () => {
      const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
      if (target?.matches(".faq-group details")) {
        faqQuery.value = "";
        filter();
        target.open = true;
        requestAnimationFrame(() => target.scrollIntoView());
      }
    };
    document.getElementById("faq-search-ui").hidden = false;
    faqQuery.addEventListener("input", filter);
    document.getElementById("faq-clear").addEventListener("click", () => { faqQuery.value = ""; filter(); faqQuery.focus(); });
    document.querySelectorAll(".faq-categories a").forEach((link) => link.addEventListener("click", () => { faqQuery.value = ""; filter(); }));
    window.addEventListener("hashchange", revealAnswer);
    filter();
    revealAnswer();
  }

  const query = document.getElementById("docs-query");
  if (query) {
    const results = document.getElementById("search-results");
    const status = document.getElementById("search-status");
    let indexPromise;
    let request = 0;
    const index = () => {
      if (!indexPromise) indexPromise = fetch(`${root}assets/search-index.json`).then((response) => {
        if (!response.ok) throw new Error("Search index unavailable");
        return response.json();
      }).catch((error) => { indexPromise = undefined; throw error; });
      return indexPromise;
    };
    const search = async () => {
      const id = ++request;
      const terms = query.value.toLocaleLowerCase().trim().split(/\s+/).filter(Boolean);
      results.replaceChildren();
      if (!terms.length) { status.textContent = ""; return; }
      status.textContent = "Searching the library…";
      try {
        const entries = await index();
        if (id !== request) return;
        const matches = entries.map((entry) => {
          const heading = `${entry.title} ${entry.section}`.toLocaleLowerCase();
          const text = `${heading} ${entry.text}`.toLocaleLowerCase();
          return { entry, score: terms.every((term) => text.includes(term)) ? terms.reduce((score, term) => score + (heading.includes(term) ? 4 : 1), 0) : 0 };
        }).filter((result) => result.score).sort((a, b) => b.score - a.score);
        status.textContent = matches.length ? `${matches.length} matching sections${matches.length > 15 ? "; showing the first 15. Add another word to narrow your search" : ""}.` : "No matching sections. Try fewer words or browse the guides below.";
        matches.slice(0, 15).forEach(({ entry }) => {
          const li = document.createElement("li");
          const a = document.createElement("a");
          a.href = root + entry.url;
          const title = document.createElement("strong");
          title.textContent = entry.section;
          const page = document.createElement("small");
          page.textContent = entry.title;
          const snippet = document.createElement("p");
          const firstMatch = Math.max(0, entry.text.toLocaleLowerCase().indexOf(terms[0]) - 55);
          const excerpt = entry.text.slice(firstMatch, firstMatch + 190);
          snippet.textContent = `${firstMatch ? "…" : ""}${excerpt}${firstMatch + 190 < entry.text.length ? "…" : ""}`;
          a.append(page, title, snippet);
          li.append(a);
          results.append(li);
        });
      } catch {
        if (id === request) status.textContent = "Search could not load. Try again, or browse the guides below.";
      }
    };
    document.getElementById("docs-search-ui").hidden = false;
    query.addEventListener("input", search);
    document.getElementById("search-clear").addEventListener("click", () => { query.value = ""; search(); query.focus(); });
  }
})();
