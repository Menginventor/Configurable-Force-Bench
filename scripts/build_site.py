#!/usr/bin/env python3
"""
Build script for the Configurable Force Bench (CFB) Documentation GitHub Pages site.
1. Invokes generate_specs.py to regenerate docs/BRS.md, StRS.md, SyRS.md, RTM.md
   from the master System_Process_Design_Worksheet.md.
2. Compiles the Markdown specifications into static HTML pages (brs.html, strs.html,
   syrs.html, rtm.html) plus the portal landing page (index.html) matching the
   BRAIN Robotics Lab documentation portal design (interactive TOC, instant search,
   dark mode, Mermaid diagrams, and publication-grade A4 PDF export).
3. Renders A4 PDFs into pdf/ using headless Chrome/Edge when available.
"""

from __future__ import annotations

import html
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote
import markdown

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
PDF_DIR = ROOT / "pdf"
WORKSHEET_PATH = ROOT / "System_Process_Design_Worksheet.md"

ASSET_VER = "0.4.0"
SYSTEM_NAME = "Configurable Force Bench (CFB)"
ORGANIZATION = "BRAIN Robotics Laboratory, School of Information Science and Technology (IST), VISTEC"

# Map generated Markdown filenames to their compiled HTML pages
MD_TO_HTML = {
    "BRS.md": "brs.html",
    "StRS.md": "strs.html",
    "SyRS.md": "syrs.html",
    "SAD.md": "sad.html",
    "ADR.md": "adr.html",
    "RTM.md": "rtm.html",
}

ID_TOKEN_RE = re.compile(
    r"^(?:BMA-[A-Z]+-\d+|STK-\d+|SC-\d+|CON-\d+|STN-\d+|STR-\d+|"
    r"MOE-\d+|MOS-\d+|SYS-[A-Z]+-\d+|TPM-\d+|ARCH-[A-Z]+-\d+|DES-[A-Z]+-\d+|"
    r"VP-\d+|VIEW-\d+|ADR-\d+|CM-\d+|CONC-\d+|PERSP-\d+|ASP-\d+|MK-\d+|CDR-DEC-\d+)$"
)


def read_worksheet_meta() -> tuple[str, str, str, int]:
    """Read Revision, Baseline Status, Date, and open [INFO NEEDED] count from master worksheet."""
    raw = WORKSHEET_PATH.read_text(encoding="utf-8")
    meta: dict[str, str] = {}
    for m in re.finditer(r"^\|\s*\*\*(.+?)\*\*\s*\|\s*(.+?)\s*\|$", raw, re.MULTILINE):
        meta[m.group(1).strip()] = m.group(2).strip()

    rev_raw = meta.get("Revision", "Rev 0.1")
    m_rev = re.search(r"Rev\s*([0-9.]+)", rev_raw)
    rev = m_rev.group(1) if m_rev else "0.1"
    status = meta.get("Baseline Status", "Working Draft")
    updated = meta.get("Date", "2026-12-03")
    open_items = sum(
        1
        for m in re.finditer(r"\[INFO NEEDED:\s*([^\]]+)\]", raw)
        if m.group(1).strip() != "..."
    )
    return rev, status, updated, open_items


def get_documents(revision: str) -> list[dict]:
    return [
        {
            "slug": "brs",
            "code": "DOC-01 / BRS",
            "short_nav": "01 Business Req. (BRS)",
            "title": "Business Requirements Specification (BRS)",
            "md_file": "BRS.md",
            "html_file": "brs.html",
            "pdf_file": f"pdf/01-brs-rev{revision}.pdf",
            "summary": (
                "Defines strategic capability gaps, SWOT & trade-space factors, business problem "
                "(BMA-PROB-01) and opportunity (BMA-OPP-01), preliminary life-cycle concepts, "
                "and selection of the Targeted Prototype Hardening solution class (BMA-SOL-03)."
            ),
            "highlights": ["ISO 15288 §6.4.1", "BMA-PROB-01", "BMA-SOL-01–04 (SOL-03 Preferred)"],
        },
        {
            "slug": "strs",
            "code": "DOC-02 / StRS",
            "short_nav": "02 Stakeholder Req. (StRS)",
            "title": "Stakeholder Requirements Specification (StRS)",
            "md_file": "StRS.md",
            "html_file": "strs.html",
            "pdf_file": f"pdf/02-strs-rev{revision}.pdf",
            "summary": (
                "Identifies stakeholders (STK-01–STK-07), context of use, operational and failure "
                "scenarios (SC-01–SC-07), constraints (CON-01–CON-07), prioritized needs (STN-01–08), "
                "stakeholder requirements (STR-01–10), and MOEs/MOSs."
            ),
            "highlights": ["ISO 15288 §6.4.2", "STK-01–07", "STN-01–08", "STR-01–10"],
        },
        {
            "slug": "syrs",
            "code": "DOC-03 / SyRS",
            "short_nav": "03 System Req. (SyRS)",
            "title": "System Requirements Specification (SyRS)",
            "md_file": "SyRS.md",
            "html_file": "syrs.html",
            "pdf_file": f"pdf/03-syrs-rev{revision}.pdf",
            "summary": (
                "Transforms stakeholder requirements into system boundaries, core functions (F1–F6), "
                "18 verifiable technical requirements (SYS-*), TPMs (TPM-01–05), Mermaid system "
                "architecture block diagram, design elements (DES-ELM-01–06), and 9 ICDs."
            ),
            "highlights": ["ISO 15288 §6.4.3–6.4.5", "18 SYS Req.", "TPM-01–05", "9 ICDs"],
        },
        {
            "slug": "sad",
            "code": "DOC-04 / SAD",
            "short_nav": "04 System Arch. (SAD)",
            "title": "System Architecture Description (SAD)",
            "revision": "0.1",
            "status": "PDR Baseline Candidate",
            "md_file": "SAD.md",
            "html_file": "sad.html",
            "pdf_file": "pdf/04-sad-rev0.1.pdf",
            "summary": (
                "ISO/IEC/IEEE 42010:2022 & 15288:2023 (§6.4.4–6.4.5) System Architecture Description "
                "for Hybrid ARCH-HYB-01: 6 stakeholder perspectives, 6 concerns, 7 aspects, 6 viewpoints "
                "& views (VP-01–06 / VIEW-01–06), 5 correspondence methods (CM-01–05), and 6 full ADRs (ADR-01–06)."
            ),
            "highlights": ["ISO 42010:2022", "ARCH-HYB-01", "6 Views (VP-01–06)", "ADR-01–06"],
        },
        {
            "slug": "adr",
            "code": "DOC-05 / ADR",
            "short_nav": "05 Arch. Decisions (ADR)",
            "title": "Architecture Decision Records (ADR) Log",
            "revision": "0.1",
            "status": "PDR Baseline Candidate",
            "md_file": "ADR.md",
            "html_file": "adr.html",
            "pdf_file": "pdf/05-adr-rev0.1.pdf",
            "summary": (
                "Standalone ISO/IEC/IEEE 42010:2022 §6.10 Architecture Decision Log (ADR-01–ADR-08): "
                "records decision authority, rejected alternatives, rationale, consequences, "
                "inter-decision dependency graph, non-decision rationales, and pending Week-2 CDR choices."
            ),
            "highlights": ["ISO 42010 §6.10", "ADR-01–08", "Dependency Graph", "3 CDR Decisions"],
        },
        {
            "slug": "rtm",
            "code": "DOC-06 / RTM",
            "short_nav": "06 Traceability (RTM)",
            "title": "Requirements Traceability Matrix & Open Items",
            "md_file": "RTM.md",
            "html_file": "rtm.html",
            "pdf_file": f"pdf/06-rtm-rev{revision}.pdf",
            "summary": (
                "Provides end-to-end bi-directional traceability from business problems through "
                "stakeholder needs/requirements, system requirements, architectural entities, and "
                "design elements, plus an automated tracker of all remaining [INFO NEEDED] parameters."
            ),
            "highlights": ["Bi-Directional Trace", "BMA ↔ STR ↔ SYS ↔ SAD/ADR ↔ DES", "Open Items Tracker"],
        },
    ]


def apply_strikethrough(text: str) -> str:
    return re.sub(r"~~(.+?)~~", r"<del>\1</del>", text)


def slugify(value: str) -> str:
    value = re.sub(r"<[^>]+>", "", value)
    value = value.lower().strip()
    value = re.sub(r"[^\w\s-]", "", value)
    value = re.sub(r"[\s_]+", "-", value)
    return value.strip("-") or "section"


def strip_cover_header(md_text: str) -> str:
    """Remove top H1, generated notice, and metadata table up to the first '---' so styled cover replaces it."""
    lines = md_text.splitlines()
    for idx, ln in enumerate(lines):
        if ln.strip() == "---":
            return "\n".join(lines[idx + 1 :]).lstrip("\n")
    return md_text


def rewrite_md_links_to_html(html_text: str) -> str:
    """Rewrite href='BRS.md#...' etc. into href='brs.html#...' for the web portal."""
    for md_name, html_name in MD_TO_HTML.items():
        html_text = html_text.replace(f'href="{md_name}', f'href="{html_name}')
    return html_text


def convert_mermaid_blocks(html_text: str) -> str:
    """Convert fenced ```mermaid code blocks into <div class="mermaid">...</div>."""
    def repl(m: re.Match) -> str:
        code = html.unescape(m.group(1))
        return f'<div class="mermaid">\n{code}\n</div>'

    return re.sub(
        r'<pre><code class="language-mermaid">(.*?)</code></pre>',
        repl,
        html_text,
        flags=re.DOTALL,
    )


def highlight_info_needed(html_text: str) -> str:
    """Style `[INFO NEEDED: ...]` tokens as distinct amber badges."""
    html_text = re.sub(
        r"<code>\[INFO NEEDED:\s*([^\]]+)\]</code>",
        r'<span class="info-needed-badge">INFO NEEDED: \1</span>',
        html_text,
    )
    html_text = re.sub(
        r"\[INFO NEEDED:\s*([^\]]+)\]",
        r'<span class="info-needed-badge">INFO NEEDED: \1</span>',
        html_text,
    )
    return html_text


def enhance_html(raw_html: str) -> tuple[str, list[tuple[int, str, str]], dict[str, int]]:
    """
    Post-process generated HTML:
    - Assign unique IDs to h2..h5 and extract TOC entries
    - Convert Mermaid fenced blocks to <div class="mermaid">
    - Rewrite .md cross-links to .html
    - Wrap tables in .table-wrap
    - Style ID badges, priority badges, and [INFO NEEDED] badges
    """
    toc_entries: list[tuple[int, str, str]] = []
    used_ids: dict[str, int] = {}

    def heading_repl(match: re.Match) -> str:
        level = int(match.group(1))
        inner = match.group(2).strip()
        plain = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        base_id = slugify(plain)
        count = used_ids.get(base_id, 0)
        used_ids[base_id] = count + 1
        hid = base_id if count == 0 else f"{base_id}-{count}"
        if level in (2, 3, 4):
            toc_entries.append((level, hid, plain))
        return f'<h{level} id="{hid}">{inner}</h{level}>'

    processed = re.sub(r"<h([2-5])>(.*?)</h\1>", heading_repl, raw_html, flags=re.DOTALL)
    processed = convert_mermaid_blocks(processed)
    processed = rewrite_md_links_to_html(processed)

    # Wrap tables in scrollable container
    table_count = len(re.findall(r"<table>", processed))
    processed = processed.replace("<table>", '<div class="table-wrap"><table>')
    processed = processed.replace("</table>", "</table></div>")

    # Style first column IDs & priority cells inside tbody rows
    def row_repl(match: re.Match) -> str:
        row_html = match.group(0)
        cells = list(re.finditer(r"<td([^>]*)>(.*?)</td>", row_html, flags=re.DOTALL))
        if not cells:
            return row_html

        new_parts = []
        last_end = 0
        for idx, cm in enumerate(cells):
            new_parts.append(row_html[last_end : cm.start()])
            attrs = cm.group(1)
            content = cm.group(2).strip()
            plain = html.unescape(re.sub(r"<[^>]+>", "", content)).strip()

            if idx == 0:
                if ID_TOKEN_RE.match(plain):
                    # Preserve any <a id="..."></a> anchor if present
                    m_anc = re.search(r'(<a id="[^"]+"></a>)', content)
                    anc = m_anc.group(1) if m_anc else ""
                    m_lnk = re.search(r'<a href="([^"]+)">', content)
                    if m_lnk:
                        content = f'{anc}<a href="{m_lnk.group(1)}"><span class="id-badge">{html.escape(plain)}</span></a>'
                    else:
                        content = f'{anc}<span class="id-badge">{html.escape(plain)}</span>'
                elif len(plain) > 18:
                    attrs = f'{attrs} class="wrap-col"'
            elif plain in ("P1", "P2", "P3", "Must", "Should", "Could"):
                cls = f"priority-{plain.lower()}"
                content = f'<span class="priority-badge {cls}">{plain}</span>'

            new_parts.append(f"<td{attrs}>{content}</td>")
            last_end = cm.end()
        new_parts.append(row_html[last_end:])
        return "".join(new_parts)

    processed = re.sub(r"<tr>\s*<td.*?</tr>", row_repl, processed, flags=re.DOTALL)
    processed = highlight_info_needed(processed)

    stats = {
        "sections": sum(1 for lvl, _, _ in toc_entries if lvl in (2, 3)),
        "tables": table_count,
    }
    return processed, toc_entries, stats


def build_nav_links(documents: list[dict], active_slug: str | None) -> str:
    links = []
    for doc in documents:
        cls = ' class="active"' if doc["slug"] == active_slug else ""
        links.append(f'<a href="{doc["html_file"]}"{cls}>{html.escape(doc["short_nav"])}</a>')
    return "\n          ".join(links)


def render_document_page(
    doc: dict,
    documents: list[dict],
    revision: str,
    status: str,
    updated: str,
) -> dict[str, int]:
    doc_rev = doc.get("revision", revision)
    doc_status = doc.get("status", status)
    md_path = DOCS_DIR / doc["md_file"]
    md_text = md_path.read_text(encoding="utf-8")
    body_md = apply_strikethrough(strip_cover_header(md_text))

    md_parser = markdown.Markdown(
        extensions=["tables", "fenced_code", "sane_lists"],
        output_format="html5",
    )
    raw_html = md_parser.convert(body_md)
    body_html, toc_entries, stats = enhance_html(raw_html)
    has_mermaid = 'class="mermaid"' in body_html

    sidebar_toc_items = [
        f'<li><a class="toc-level-{lvl}" href="#{hid}">{html.escape(title)}</a></li>'
        for lvl, hid, title in toc_entries
    ]
    sidebar_toc_html = "\n          ".join(sidebar_toc_items)

    print_toc_items = [
        f'<li class="toc-p-{lvl}"><a href="#{hid}">{html.escape(title)}</a></li>'
        for lvl, hid, title in toc_entries
        if lvl in (2, 3)
    ]
    print_toc_html = "\n          ".join(print_toc_items)

    mermaid_script = ""
    if has_mermaid:
        mermaid_script = """  <script type="module">
    import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.esm.min.mjs';
    mermaid.initialize({ startOnLoad: true, theme: 'neutral' });
  </script>"""

    page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(doc["title"])} — Rev {doc_rev} | Configurable Force Bench</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="assets/style.css?v={ASSET_VER}" />
  <style>
    @page {{
      size: A4 portrait;
      margin: 22mm 18mm 20mm 18mm;
      @top-left {{
        content: "{doc['code']} — {doc['title']}";
        font-family: "Inter", "Segoe UI", Arial, sans-serif;
        font-size: 7.5pt;
        font-weight: 600;
        color: #475569;
        border-bottom: 0.5pt solid #cbd5e1;
        padding-bottom: 2.5mm;
        margin-bottom: 4mm;
        vertical-align: bottom;
      }}
      @top-right {{
        content: "Rev {doc_rev} · Configurable Force Bench";
        font-family: "Inter", "Segoe UI", Arial, sans-serif;
        font-size: 7.5pt;
        color: #64748b;
        border-bottom: 0.5pt solid #cbd5e1;
        padding-bottom: 2.5mm;
        margin-bottom: 4mm;
        vertical-align: bottom;
        white-space: nowrap;
      }}
      @bottom-left {{
        content: "BRAIN Robotics Laboratory, IST, VISTEC";
        font-family: "Inter", "Segoe UI", Arial, sans-serif;
        font-size: 7.5pt;
        color: #64748b;
        border-top: 0.5pt solid #cbd5e1;
        padding-top: 2.5mm;
        margin-top: 3mm;
        vertical-align: top;
      }}
      @bottom-right {{
        content: counter(page) "/" counter(pages);
        font-family: "JetBrains Mono", "Inter", monospace;
        font-size: 8pt;
        font-weight: 600;
        color: #334155;
        border-top: 0.5pt solid #cbd5e1;
        padding-top: 2.5mm;
        margin-top: 3mm;
        vertical-align: top;
      }}
    }}
    @page :first {{
      margin: 20mm 18mm 20mm 18mm;
      @top-left {{ content: none; border: none; }}
      @top-right {{ content: none; border: none; }}
      @bottom-left {{ content: none; border: none; }}
      @bottom-right {{ content: none; border: none; }}
    }}
  </style>
</head>
<body>
  <header class="topbar no-print">
    <div class="topbar-left">
      <button id="toc-toggle" class="btn btn-icon toc-toggle" type="button" aria-label="Toggle table of contents">☰</button>
      <a class="brand" href="index.html">
        <span class="brand-mark">CFB</span>
        <span>Docs Suite</span>
      </a>
      <nav class="doc-nav" aria-label="Documents">
          {build_nav_links(documents, doc["slug"])}
      </nav>
    </div>
    <div class="topbar-right">
      <div class="search-box">
        <span class="search-icon">⌕</span>
        <input id="doc-search" type="search" placeholder="Search ID or keyword..." aria-label="Search document" />
        <span id="search-count" class="search-count"></span>
      </div>
      <a class="btn" href="docs/{doc["md_file"]}" target="_blank" rel="noopener" title="View source Markdown">.md</a>
      <button id="theme-toggle" class="btn" type="button">☾ Dark</button>
      <button id="print-pdf-btn" class="btn" type="button" title="Print directly from browser">🖨 Print</button>
      <a class="btn btn-primary" href="{doc["pdf_file"]}" target="_blank" rel="noopener" title="Open/Download verified A4 PDF">⬇ Download PDF</a>
    </div>
  </header>

  <div class="doc-layout">
    <aside id="sidebar" class="sidebar no-print" aria-label="Table of Contents">
      <p class="sidebar-title">Contents</p>
      <ul class="toc-list">
          {sidebar_toc_html}
      </ul>
    </aside>

    <main class="doc-main">
      <article class="doc-paper">
        <header class="doc-cover">
          <div class="doc-cover-eyebrow">
            <span class="doc-code">{html.escape(doc["code"])}</span>
            <span class="rev-pill">Revision {doc_rev} · {html.escape(doc_status)}</span>
          </div>
          <h1>{html.escape(doc["title"])}</h1>
          <p class="doc-cover-subtitle">{html.escape(SYSTEM_NAME)}</p>
          <div class="meta-grid">
            <div class="meta-item">
              <span class="meta-label">Organization</span>
              <span class="meta-value">{html.escape(ORGANIZATION)}</span>
            </div>
            <div class="meta-item">
              <span class="meta-label">Document Revision</span>
              <span class="meta-value">Revision {doc_rev} ({html.escape(doc_status)})</span>
            </div>
            <div class="meta-item">
              <span class="meta-label">Updated</span>
              <span class="meta-value">{html.escape(updated)}</span>
            </div>
            <div class="meta-item">
              <span class="meta-label">Source File</span>
              <span class="meta-value">docs/{html.escape(doc["md_file"])}</span>
            </div>
          </div>
        </header>

        <nav class="print-toc" aria-label="Print Table of Contents">
          <h2>Table of Contents</h2>
          <ul>
          {print_toc_html}
          </ul>
        </nav>

        <div id="doc-content" class="doc-content">
{body_html}
        </div>
      </article>
    </main>
  </div>

  <button id="back-to-top" class="back-to-top no-print" type="button" aria-label="Back to top">↑</button>
  <script src="assets/doc-viewer.js?v={ASSET_VER}"></script>
{mermaid_script}
</body>
</html>
"""

    out_path = ROOT / doc["html_file"]
    out_path.write_text(page_html, encoding="utf-8")
    return stats


def render_index_page(
    documents: list[dict],
    all_stats: dict[str, dict[str, int]],
    revision: str,
    status: str,
    updated: str,
    open_items: int,
) -> None:
    cards = []
    for doc in documents:
        st = all_stats[doc["slug"]]
        chips = "".join(
            f'<span class="stat-chip">{html.escape(h)}</span>' for h in doc["highlights"]
        )
        chips += (
            f'<span class="stat-chip">{st["sections"]} sections</span>'
            f'<span class="stat-chip">{st["tables"]} tables</span>'
        )
        cards.append(
            f"""      <article class="doc-card">
        <div>
          <div class="doc-card-top">
            <span class="doc-code">{html.escape(doc["code"])}</span>
            <span class="rev-pill">Rev {doc.get("revision", revision)}</span>
          </div>
          <h2>{html.escape(doc["title"])}</h2>
          <p>{html.escape(doc["summary"])}</p>
          <div class="doc-stats">{chips}</div>
        </div>
        <div class="doc-actions">
          <a class="btn btn-primary" href="{doc["html_file"]}">Open Web View</a>
          <a class="btn" href="{doc["pdf_file"]}" target="_blank" rel="noopener">⬇ Download PDF</a>
          <a class="btn" href="docs/{doc["md_file"]}" target="_blank" rel="noopener">Raw .md</a>
        </div>
      </article>"""
        )

    cards_html = "\n".join(cards)

    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(SYSTEM_NAME)} — Documentation Suite (Rev {revision})</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="assets/style.css?v={ASSET_VER}" />
</head>
<body>
  <header class="topbar">
    <div class="topbar-left">
      <a class="brand" href="index.html">
        <span class="brand-mark">CFB</span>
        <span>Documentation Portal</span>
      </a>
      <nav class="doc-nav" aria-label="Documents">
          {build_nav_links(documents, None)}
      </nav>
    </div>
    <div class="topbar-right">
      <button id="theme-toggle" class="btn" type="button">☾ Dark</button>
    </div>
  </header>

  <main class="portal-wrap">
    <section class="hero">
      <div class="hero-badges">
        <span class="hero-badge">REVISION {revision}</span>
        <span class="hero-badge">ISO/IEC/IEEE 15288 · 29148 · 42010</span>
        <span class="hero-badge">BRAIN ROBOTICS LAB · IST · VISTEC</span>
      </div>
      <h1>{html.escape(SYSTEM_NAME)}</h1>
      <p>
        Unified Systems Engineering documentation suite generated directly from the master ISO 15288
        process worksheet — covering Business Requirements (BRS), Stakeholder Requirements (StRS),
        System Requirements (SyRS), ISO/IEC/IEEE 42010:2022 System Architecture Description (SAD)
        with ADRs, and End-to-End Traceability (RTM). Every document is searchable online and
        formatted for publication-grade A4 PDF export.
      </p>
    </section>

    <section class="kpi-strip" aria-label="Key System Highlights">
      <div class="kpi-card">
        <div class="kpi-val">2L + 1R</div>
        <div class="kpi-lbl">150mm ≤10mm/s + ±180° (STR-01)</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">2+2 AFE</div>
        <div class="kpi-lbl">Uniform ≥HX711→100Hz (ADR-01)</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">DXL+Step</div>
        <div class="kpi-lbl">TTL/485 + 3× A4988 (ADR-04)</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">≤24 Hr</div>
        <div class="kpi-lbl">120°C + microSD (ADR-05)</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">6 Views</div>
        <div class="kpi-lbl">ISO 42010 SAD · ADR-01–08</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">9 ICDs</div>
        <div class="kpi-lbl">XT30 · JST · WebBLE</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">{open_items} Gates</div>
        <div class="kpi-lbl">PDR/CDR Sign-Off Items</div>
      </div>
    </section>

    <h2 class="section-heading">Engineering Documents (Revision {revision})</h2>
    <section class="doc-grid">
{cards_html}
    </section>

    <section class="trace-card">
      <h2 class="section-heading" style="margin-bottom: 0.35rem;">End-to-End Traceability Chain</h2>
      <p style="margin: 0; font-size: 0.86rem; color: var(--text-muted);">
        Generated automatically from <code>System_Process_Design_Worksheet.md</code> following ISO/IEC/IEEE 15288:2023 &amp; 29148:2018:
      </p>
      <div class="trace-flow">
        <span class="trace-node">BMA (Business Analysis)</span>
        <span class="trace-arrow">→</span>
        <span class="trace-node">STK &amp; STN (Stakeholder Needs)</span>
        <span class="trace-arrow">→</span>
        <span class="trace-node">STR &amp; MOE (Stakeholder Req.)</span>
        <span class="trace-arrow">→</span>
        <span class="trace-node">SYS &amp; TPM (System Req.)</span>
        <span class="trace-arrow">→</span>
        <span class="trace-node">VP, VIEW, CM &amp; ADR (ISO 42010 SAD)</span>
        <span class="trace-arrow">→</span>
        <span class="trace-node">DES-ELM &amp; ICD (Design)</span>
      </div>
    </section>

    <footer class="portal-footer">
      <strong>{html.escape(ORGANIZATION)}</strong> · Revision {revision} ({html.escape(status)}) · Updated {html.escape(updated)}<br />
      Click <strong>Download PDF</strong> on any document to open a pre-rendered, print-ready A4 PDF with 20 mm / 18 mm margins and full table borders.
    </footer>
  </main>

  <script src="assets/doc-viewer.js?v={ASSET_VER}"></script>
</body>
</html>
"""
    (ROOT / "index.html").write_text(index_html, encoding="utf-8")


def find_chromium_binary() -> str | None:
    """Locate a Chromium-based browser for headless A4 PDF rendering."""
    candidates = [
        "google-chrome",
        "google-chrome-stable",
        "chromium",
        "chromium-browser",
        "msedge",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    for candidate in candidates:
        found = shutil.which(candidate)
        if found:
            return found
        if Path(candidate).is_file():
            return candidate
    return None


def build_pdfs(documents: list[dict]) -> None:
    """Render all HTML documents into print-ready A4 PDFs under pdf/."""
    browser = find_chromium_binary()
    if not browser:
        print("Warning: No Chrome/Edge binary found; skipping PDF generation.")
        return

    PDF_DIR.mkdir(parents=True, exist_ok=True)
    for doc in documents:
        html_path = (ROOT / doc["html_file"]).resolve()
        pdf_path = (ROOT / doc["pdf_file"]).resolve()
        file_url = "file:///" + quote(html_path.as_posix().lstrip("/"), safe="/:")
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            file_url,
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if pdf_path.exists() and pdf_path.stat().st_size > 0:
            print(f"Built {doc['pdf_file']} ({pdf_path.stat().st_size:,} bytes)")
        else:
            print(f"Failed to build {doc['pdf_file']}: {result.stderr.strip()}")


def main() -> None:
    # Step 1: Regenerate Markdown specs from master worksheet
    gen_script = ROOT / "scripts" / "generate_specs.py"
    if gen_script.exists():
        subprocess.run([sys.executable, str(gen_script)], check=True)

    revision, status, updated, open_items = read_worksheet_meta()
    documents = get_documents(revision)

    # Step 2: Compile Markdown specs into HTML pages
    all_stats: dict[str, dict[str, int]] = {}
    for doc in documents:
        stats = render_document_page(doc, documents, revision, status, updated)
        all_stats[doc["slug"]] = stats
        print(f"Built {doc['html_file']} ({stats['sections']} sections, {stats['tables']} tables)")

    # Step 3: Build Portal Landing Page (index.html)
    render_index_page(documents, all_stats, revision, status, updated, open_items)
    print("Built index.html")

    # Step 4: Ensure .nojekyll exists at repo root for GitHub Pages
    nojekyll = ROOT / ".nojekyll"
    if not nojekyll.exists():
        nojekyll.write_text("", encoding="utf-8")
        print("Created .nojekyll")

    # Step 5: Render A4 PDFs
    build_pdfs(documents)


if __name__ == "__main__":
    main()
