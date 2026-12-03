/* ==========================================================================
   Configurable Force Bench Documentation Suite — Interactive Viewer & PDF Export
   ========================================================================== */

(function () {
  "use strict";

  // 1. Theme Toggle
  const root = document.documentElement;
  const savedTheme = localStorage.getItem("cfb-docs-theme");
  if (savedTheme === "dark" || savedTheme === "light") {
    root.setAttribute("data-theme", savedTheme);
  }

  const themeBtn = document.getElementById("theme-toggle");
  function updateThemeButton() {
    if (!themeBtn) return;
    const isDark = root.getAttribute("data-theme") === "dark";
    themeBtn.textContent = isDark ? "☀ Light" : "☾ Dark";
    themeBtn.setAttribute("aria-label", isDark ? "Switch to light mode" : "Switch to dark mode");
  }
  updateThemeButton();

  if (themeBtn) {
    themeBtn.addEventListener("click", () => {
      const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      localStorage.setItem("cfb-docs-theme", next);
      updateThemeButton();
    });
  }

  // 2. Mobile TOC Drawer Toggle
  const tocToggle = document.getElementById("toc-toggle");
  const sidebar = document.getElementById("sidebar");
  if (tocToggle && sidebar) {
    tocToggle.addEventListener("click", () => {
      sidebar.classList.toggle("open");
    });
    sidebar.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => {
        if (window.innerWidth <= 1024) {
          sidebar.classList.remove("open");
        }
      });
    });
  }

  // 3. Scroll-Spy for Sidebar TOC
  const tocLinks = Array.from(document.querySelectorAll(".toc-list a"));
  const headings = tocLinks
    .map((a) => document.getElementById(a.getAttribute("href").slice(1)))
    .filter(Boolean);

  if (headings.length > 0 && "IntersectionObserver" in window) {
    const linkById = new Map(tocLinks.map((a) => [a.getAttribute("href").slice(1), a]));
    let activeId = headings[0].id;

    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) {
            activeId = entry.target.id;
          }
        }
        tocLinks.forEach((a) => a.classList.remove("active"));
        const activeLink = linkById.get(activeId);
        if (activeLink) {
          activeLink.classList.add("active");
        }
      },
      { rootMargin: "-70px 0px -75% 0px", threshold: 0 }
    );

    headings.forEach((h) => observer.observe(h));
  }

  // 4. Instant Search & Table Row Filter
  const searchInput = document.getElementById("doc-search");
  const searchCount = document.getElementById("search-count");
  const docContent = document.getElementById("doc-content");

  function clearSearch() {
    if (!docContent) return;
    docContent.querySelectorAll("mark.search-hit").forEach((mark) => {
      const parent = mark.parentNode;
      parent.replaceChild(document.createTextNode(mark.textContent), mark);
      parent.normalize();
    });
    docContent.querySelectorAll("tr.search-dimmed").forEach((tr) => {
      tr.classList.remove("search-dimmed");
    });
    if (searchCount) searchCount.textContent = "";
  }

  function applySearch(rawQuery) {
    clearSearch();
    const query = rawQuery.trim();
    if (!query || query.length < 2 || !docContent) return;

    const escaped = query.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    const regex = new RegExp(escaped, "gi");
    let hits = 0;

    // Filter table rows where tbody has rows
    docContent.querySelectorAll("tbody").forEach((tbody) => {
      const rows = Array.from(tbody.querySelectorAll("tr"));
      let tableHasMatch = false;
      rows.forEach((tr) => {
        const match = regex.test(tr.textContent);
        regex.lastIndex = 0;
        if (match) {
          tableHasMatch = true;
        } else {
          tr.classList.add("search-dimmed");
        }
      });
      if (!tableHasMatch) {
        // Keep rows dimmed so user sees non-matching tables collapsed
      }
    });

    // Highlight text nodes
    const walker = document.createTreeWalker(docContent, NodeFilter.SHOW_TEXT, {
      acceptNode(node) {
        if (!node.nodeValue || !node.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
        const parent = node.parentNode;
        if (!parent || parent.tagName === "SCRIPT" || parent.tagName === "STYLE") {
          return NodeFilter.FILTER_REJECT;
        }
        return NodeFilter.FILTER_ACCEPT;
      },
    });

    const textNodes = [];
    while (walker.nextNode()) textNodes.push(walker.currentNode);

    let firstMark = null;
    textNodes.forEach((node) => {
      const text = node.nodeValue;
      if (!regex.test(text)) {
        regex.lastIndex = 0;
        return;
      }
      regex.lastIndex = 0;
      const frag = document.createDocumentFragment();
      let lastIndex = 0;
      let m;
      while ((m = regex.exec(text)) !== null) {
        if (m.index > lastIndex) {
          frag.appendChild(document.createTextNode(text.slice(lastIndex, m.index)));
        }
        const mark = document.createElement("mark");
        mark.className = "search-hit";
        mark.textContent = m[0];
        if (!firstMark) firstMark = mark;
        frag.appendChild(mark);
        hits++;
        lastIndex = m.index + m[0].length;
      }
      if (lastIndex < text.length) {
        frag.appendChild(document.createTextNode(text.slice(lastIndex)));
      }
      node.parentNode.replaceChild(frag, node);
    });

    if (searchCount) {
      searchCount.textContent = hits > 0 ? `${hits}` : "0";
    }
    if (firstMark) {
      firstMark.scrollIntoView({ behavior: "smooth", block: "center" });
    }
  }

  if (searchInput) {
    let debounceTimer = null;
    searchInput.addEventListener("input", () => {
      clearTimeout(debounceTimer);
      debounceTimer = setTimeout(() => applySearch(searchInput.value), 180);
    });
    searchInput.addEventListener("keydown", (e) => {
      if (e.key === "Escape") {
        searchInput.value = "";
        clearSearch();
      }
    });
  }

  // 5. Render / Print to PDF Button
  const printBtn = document.getElementById("print-pdf-btn");
  function triggerPdfPrint() {
    clearSearch();
    if (searchInput) searchInput.value = "";
    window.print();
  }

  if (printBtn) {
    printBtn.addEventListener("click", triggerPdfPrint);
  }

  window.addEventListener("beforeprint", () => {
    clearSearch();
  });

  // Auto-trigger print if navigated with ?print=1
  const params = new URLSearchParams(window.location.search);
  if (params.get("print") === "1") {
    window.addEventListener("load", () => {
      setTimeout(triggerPdfPrint, 350);
    });
  }

  // 6. Back to Top Button
  const backToTop = document.getElementById("back-to-top");
  if (backToTop) {
    window.addEventListener(
      "scroll",
      () => {
        if (window.scrollY > 360) {
          backToTop.classList.add("visible");
        } else {
          backToTop.classList.remove("visible");
        }
      },
      { passive: true }
    );
    backToTop.addEventListener("click", () => {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }
})();

