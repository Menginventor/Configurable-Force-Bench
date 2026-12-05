#!/usr/bin/env python3
"""
Configurable Force Bench — Local Question Sheet & To-Do Web Interface

Zero-dependency Python HTTP server that:
  1. Parses Question_Sheet_Missing_Info.md into an interactive local web form.
  2. Persists answers and a live Project Problems / To-Do list to:
       - question_answers.json (structured data for automated ingestion)
       - Question_Sheet_Missing_Info.md (kept in sync in Markdown)
  3. Lets you filter unanswered questions, track progress per part/owner,
     and copy a ready-to-submit prompt for updating the ISO 15288 worksheet.

Usage:
    python scripts/question_server.py [--port 8080]
"""

from __future__ import annotations

import argparse
import json
import re
from datetime import datetime
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Dict, List
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
QUESTION_MD_PATH = ROOT / "Question_Sheet_Missing_Info.md"
ANSWERS_JSON_PATH = ROOT / "question_answers.json"


# ---------------------------------------------------------------------------
# Markdown Parser & Sync Writer
# ---------------------------------------------------------------------------

def parse_question_sheet(md_text: str) -> List[Dict[str, Any]]:
    """Parse Question_Sheet_Missing_Info.md into Parts -> Questions -> Sub-fields."""
    # Stop before any appended "## Open Problems & To-Do List" section
    main_text = re.split(r"(?m)^## Open Problems & To-Do List\s*$", md_text)[0]

    parts: List[Dict[str, Any]] = []
    part_splits = re.split(r"(?m)^## (Part \d+:.+)$", main_text)
    for i in range(1, len(part_splits), 2):
        part_title = part_splits[i].strip()
        part_body = part_splits[i + 1]

        m_owner = re.search(r"(?m)^\*Suggested Respondent:\s*(.+?)\*$", part_body)
        owner = m_owner.group(1).strip() if m_owner else ""

        questions: List[Dict[str, Any]] = []
        q_splits = re.split(r"(?m)^### (Q-\d+)\s+[—-]\s+(.+)$", part_body)
        for j in range(1, len(q_splits), 3):
            qid = q_splits[j].strip()
            qtitle = q_splits[j + 1].strip()
            qbody = q_splits[j + 2].strip()

            m_unlocks = re.search(r"(?m)^\*Unlocks:\s*(.+?)\*$", qbody)
            unlocks = m_unlocks.group(1).strip() if m_unlocks else ""

            # Split prompt from **Answer:** block
            ans_split = re.split(r"(?m)^\*\*Answer:\*\*\s*", qbody, maxsplit=1)
            prompt_block = ans_split[0]
            ans_block = ans_split[1] if len(ans_split) > 1 else ""

            # Clean prompt lines (remove *Unlocks:...* line and trailing ---)
            prompt_lines = [
                ln for ln in prompt_block.splitlines()
                if not re.match(r"^\*Unlocks:", ln.strip()) and ln.strip() != "---"
            ]
            prompt_md = "\n".join(prompt_lines).strip()

            # Parse sub-fields if answer block has `- Label: value` lines
            ans_clean = re.sub(r"(?m)^---\s*$", "", ans_block).strip()
            subfields: List[Dict[str, str]] = []
            for ln in ans_clean.splitlines():
                m_sub = re.match(r"^-\s+([^:]+):\s*(.*)$", ln.strip())
                if m_sub:
                    subfields.append({
                        "label": m_sub.group(1).strip(),
                        "value": m_sub.group(2).strip(),
                    })

            if subfields:
                questions.append({
                    "id": qid,
                    "title": qtitle,
                    "unlocks": unlocks,
                    "prompt": prompt_md,
                    "type": "multi",
                    "fields": subfields,
                })
            else:
                questions.append({
                    "id": qid,
                    "title": qtitle,
                    "unlocks": unlocks,
                    "prompt": prompt_md,
                    "type": "single",
                    "value": ans_clean,
                })

        parts.append({
            "id": f"part-{(i + 1) // 2}",
            "title": part_title,
            "owner": owner,
            "questions": questions,
        })

    return parts


def load_state() -> Dict[str, Any]:
    """Load parsed questions merged with any saved answers and todo items in JSON."""
    md_text = QUESTION_MD_PATH.read_text(encoding="utf-8") if QUESTION_MD_PATH.exists() else ""
    parts = parse_question_sheet(md_text)

    saved: Dict[str, Any] = {}
    if ANSWERS_JSON_PATH.exists():
        try:
            saved = json.loads(ANSWERS_JSON_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            saved = {}

    saved_answers = saved.get("answers", {})
    for part in parts:
        for q in part["questions"]:
            qid = q["id"]
            if qid in saved_answers:
                ans = saved_answers[qid]
                if q["type"] == "multi" and isinstance(ans, dict):
                    for f in q["fields"]:
                        if f["label"] in ans:
                            f["value"] = ans[f["label"]]
                elif q["type"] == "single" and isinstance(ans, str):
                    q["value"] = ans

    todos = saved.get("todos", [
        {
            "id": "TODO-01",
            "title": "Confirm Dynamixel motor model, voltage (12V/24V), and TTL/RS-485 bus type",
            "category": "Hardware",
            "priority": "High",
            "done": False,
            "notes": "Needed before schematic capture (Q-06)",
        },
        {
            "id": "TODO-02",
            "title": "Collect Pizza's thermal range, heater wattage, and test duration requirements",
            "category": "Stakeholder",
            "priority": "High",
            "done": False,
            "notes": "Blocks thermal module power/safety design (Q-12, Q-13)",
        },
        {
            "id": "TODO-03",
            "title": "Decide between Single All-in-One PCB (ARCH-CAND-01) vs. Mainboard + Remote AFE (ARCH-CAND-02)",
            "category": "Architecture",
            "priority": "Medium",
            "done": False,
            "notes": "Key PDR decision (Q-17)",
        },
    ])

    return {
        "parts": parts,
        "todos": todos,
        "updated_at": saved.get("updated_at", ""),
    }


def write_answers_to_disk(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Save answers + todos to question_answers.json and sync Question_Sheet_Missing_Info.md."""
    answers: Dict[str, Any] = payload.get("answers", {})
    todos: List[Dict[str, Any]] = payload.get("todos", [])
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    record = {
        "updated_at": now_str,
        "worksheet": "System_Process_Design_Worksheet.md",
        "answers": answers,
        "todos": todos,
    }
    ANSWERS_JSON_PATH.write_text(
        json.dumps(record, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    # Sync back into Question_Sheet_Missing_Info.md cleanly
    if QUESTION_MD_PATH.exists():
        md_text = QUESTION_MD_PATH.read_text(encoding="utf-8")
        main_text = re.split(r"(?m)^---\s*\n+## Open Problems & To-Do List\s*$", md_text)[0].rstrip()

        # Replace each question's **Answer:** block in main_text
        q_pattern = re.compile(
            r"(### (Q-\d+)\s+[—-]\s+.+?\n\*\*Answer:\*\*)(.*?)(?=\n### Q-\d+|\n---\s*\n## Part |\Z)",
            re.DOTALL,
        )

        def repl_q(m: re.Match) -> str:
            prefix = m.group(1)
            qid = m.group(2)
            orig_ans = m.group(3)
            if qid not in answers:
                return m.group(0)
            ans = answers[qid]
            if isinstance(ans, dict):
                lines = [""]
                for label, val in ans.items():
                    val_str = str(val).strip()
                    lines.append(f"- {label}: {val_str}")
                return prefix + "\n".join(lines) + "\n"
            else:
                val_str = str(ans).strip()
                if "\n" in val_str:
                    return f"{prefix}\n{val_str}\n"
                return f"{prefix} {val_str}\n"

        updated_md = q_pattern.sub(repl_q, main_text)

        # Append Open Problems & To-Do List section
        todo_lines = [
            "",
            "---",
            "",
            "## Open Problems & To-Do List",
            f"*Last updated via Local Web Interface: {now_str}*",
            "",
            "| Status | ID | Priority | Category | Item | Notes |",
            "| :---: | :--- | :---: | :--- | :--- | :--- |",
        ]
        for t in todos:
            chk = "✅ Done" if t.get("done") else "⬜ Open"
            tid = str(t.get("id", "")).replace("|", "/")
            pri = str(t.get("priority", "Medium")).replace("|", "/")
            cat = str(t.get("category", "General")).replace("|", "/")
            title = str(t.get("title", "")).replace("|", "/")
            notes = str(t.get("notes", "")).replace("|", "/")
            todo_lines.append(f"| {chk} | `{tid}` | {pri} | {cat} | {title} | {notes} |")

        QUESTION_MD_PATH.write_text(
            updated_md.rstrip() + "\n" + "\n".join(todo_lines) + "\n",
            encoding="utf-8",
        )

    return record


# ---------------------------------------------------------------------------
# Embedded Frontend HTML (CFB / MARS Theme)
# ---------------------------------------------------------------------------

APP_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>CFB — Question Sheet &amp; To-Do Workspace</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet" />
  <style>
    :root {
      --bg: #f8fafc;
      --surface: #ffffff;
      --surface-alt: #f1f5f9;
      --text: #0f172a;
      --text-muted: #475569;
      --border: #e2e8f0;
      --border-strong: #cbd5e1;
      --primary: #0f2942;
      --accent: #0284c7;
      --accent-soft: #e0f2fe;
      --badge-bg: #eff6ff;
      --badge-text: #1d4ed8;
      --badge-border: #bfdbfe;
      --ok-bg: #dcfce7;
      --ok-text: #166534;
      --warn-bg: #fef3c7;
      --warn-text: #92400e;
      --high-bg: #fee2e2;
      --high-text: #991b1b;
      --shadow: 0 2px 10px rgba(15, 23, 42, 0.06);
      --font-sans: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      --font-mono: "JetBrains Mono", ui-monospace, monospace;
    }
    [data-theme="dark"] {
      --bg: #0b1120;
      --surface: #111827;
      --surface-alt: #1e293b;
      --text: #e2e8f0;
      --text-muted: #94a3b8;
      --border: #1e293b;
      --border-strong: #334155;
      --primary: #38bdf8;
      --accent: #38bdf8;
      --accent-soft: rgba(56, 189, 248, 0.14);
      --badge-bg: rgba(56, 189, 248, 0.12);
      --badge-text: #7dd3fc;
      --badge-border: rgba(56, 189, 248, 0.3);
      --ok-bg: rgba(34, 197, 94, 0.2);
      --ok-text: #86efac;
      --warn-bg: rgba(245, 158, 11, 0.2);
      --warn-text: #fcd34d;
      --high-bg: rgba(239, 68, 68, 0.2);
      --high-text: #fca5a5;
      --shadow: 0 4px 16px rgba(0, 0, 0, 0.4);
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: var(--font-sans);
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
    }
    .topbar {
      position: sticky; top: 0; z-index: 100;
      height: 60px; background: var(--surface);
      border-bottom: 1px solid var(--border);
      display: flex; align-items: center; justify-content: space-between;
      padding: 0 1.25rem; gap: 1rem;
    }
    .topbar-left, .topbar-right { display: flex; align-items: center; gap: 0.65rem; }
    .brand { display: flex; align-items: center; gap: 0.55rem; font-weight: 700; font-size: 0.95rem; color: var(--text); text-decoration: none; }
    .brand-mark {
      display: inline-flex; align-items: center; justify-content: center;
      width: 30px; height: 30px; border-radius: 6px;
      background: #0f2942; color: #fff; font-family: var(--font-mono); font-size: 0.76rem; font-weight: 700;
    }
    .tabs { display: flex; gap: 0.35rem; margin-left: 0.75rem; }
    .tab-btn {
      padding: 0.4rem 0.85rem; border-radius: 6px; border: 1px solid transparent;
      background: transparent; color: var(--text-muted); font-weight: 600; font-size: 0.84rem;
      cursor: pointer; font-family: var(--font-sans);
    }
    .tab-btn.active { background: var(--accent-soft); color: var(--accent); }
    .btn {
      display: inline-flex; align-items: center; gap: 0.4rem;
      padding: 0.42rem 0.85rem; border-radius: 6px; border: 1px solid var(--border-strong);
      background: var(--surface); color: var(--text); font-size: 0.82rem; font-weight: 600;
      cursor: pointer; font-family: var(--font-sans); text-decoration: none;
    }
    .btn:hover { background: var(--surface-alt); }
    .btn-primary { background: #0f2942; border-color: #0f2942; color: #fff; }
    .btn-primary:hover { background: #173c5e; }
    .btn-success { background: #15803d; border-color: #15803d; color: #fff; }
    .btn-success:hover { background: #166534; }
    .save-status { font-size: 0.78rem; font-family: var(--font-mono); color: var(--text-muted); }

    .layout {
      display: grid; grid-template-columns: 270px minmax(0, 1fr);
      max-width: 1360px; margin: 0 auto; min-height: calc(100vh - 60px);
    }
    .sidebar {
      position: sticky; top: 60px; height: calc(100vh - 60px); overflow-y: auto;
      padding: 1.25rem 1rem; border-right: 1px solid var(--border); background: var(--surface);
    }
    .progress-box {
      background: var(--surface-alt); border: 1px solid var(--border);
      border-radius: 8px; padding: 0.9rem; margin-bottom: 1rem;
    }
    .progress-top { display: flex; justify-content: space-between; font-size: 0.8rem; font-weight: 700; margin-bottom: 0.45rem; }
    .progress-bar { height: 8px; background: var(--border-strong); border-radius: 999px; overflow: hidden; }
    .progress-fill { height: 100%; background: var(--accent); transition: width 0.25s ease; }

    .filter-row { display: flex; gap: 0.3rem; margin-bottom: 1rem; }
    .filter-chip {
      flex: 1; padding: 0.3rem 0.4rem; border-radius: 6px; border: 1px solid var(--border-strong);
      background: var(--surface); color: var(--text-muted); font-size: 0.74rem; font-weight: 600;
      cursor: pointer; text-align: center;
    }
    .filter-chip.active { background: var(--accent-soft); color: var(--accent); border-color: var(--accent); }

    .nav-part {
      display: flex; justify-content: space-between; align-items: center;
      padding: 0.45rem 0.6rem; border-radius: 6px; font-size: 0.8rem; color: var(--text);
      text-decoration: none; margin-bottom: 0.2rem;
    }
    .nav-part:hover { background: var(--surface-alt); }
    .nav-count { font-family: var(--font-mono); font-size: 0.72rem; color: var(--text-muted); }

    .main { padding: 1.75rem 2.25rem 4rem; min-width: 0; }
    .part-header {
      margin: 1.5rem 0 0.85rem; padding-bottom: 0.45rem;
      border-bottom: 2px solid var(--border-strong);
      display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap; gap: 0.5rem;
    }
    .part-header:first-child { margin-top: 0; }
    .part-header h2 { margin: 0; font-size: 1.25rem; color: var(--primary); }
    .part-owner { font-size: 0.8rem; color: var(--text-muted); font-weight: 500; }

    .q-card {
      background: var(--surface); border: 1px solid var(--border);
      border-radius: 10px; padding: 1.2rem 1.35rem; margin-bottom: 1rem;
      box-shadow: var(--shadow); transition: border-color 0.15s;
    }
    .q-card.answered { border-left: 4px solid #16a34a; }
    .q-card.unanswered { border-left: 4px solid #f59e0b; }
    .q-top { display: flex; justify-content: space-between; align-items: center; gap: 0.5rem; margin-bottom: 0.45rem; flex-wrap: wrap; }
    .q-id {
      font-family: var(--font-mono); font-size: 0.78rem; font-weight: 700;
      padding: 0.15rem 0.5rem; border-radius: 5px;
      background: var(--badge-bg); color: var(--badge-text); border: 1px solid var(--badge-border);
    }
    .q-title { font-weight: 700; font-size: 1rem; margin-left: 0.4rem; }
    .q-status {
      font-family: var(--font-mono); font-size: 0.72rem; font-weight: 700;
      padding: 0.15rem 0.5rem; border-radius: 999px;
    }
    .q-status.ok { background: var(--ok-bg); color: var(--ok-text); }
    .q-status.pending { background: var(--warn-bg); color: var(--warn-text); }
    .q-unlocks { font-size: 0.77rem; font-family: var(--font-mono); color: var(--text-muted); margin-bottom: 0.55rem; }
    .q-prompt { font-size: 0.88rem; color: var(--text-muted); margin-bottom: 0.85rem; white-space: pre-line; }

    .field-grid { display: grid; gap: 0.65rem; }
    .field-row label { display: block; font-size: 0.8rem; font-weight: 600; margin-bottom: 0.22rem; color: var(--text); }
    input[type="text"], textarea, select {
      width: 100%; padding: 0.55rem 0.75rem; border-radius: 7px;
      border: 1px solid var(--border-strong); background: var(--surface-alt);
      color: var(--text); font-family: var(--font-sans); font-size: 0.88rem;
      outline: none; transition: border-color 0.15s, background 0.15s;
    }
    input[type="text"]:focus, textarea:focus, select:focus {
      border-color: var(--accent); background: var(--surface);
    }
    textarea { min-height: 70px; resize: vertical; }

    /* To-Do Panel */
    .todo-add {
      background: var(--surface); border: 1px solid var(--border);
      border-radius: 10px; padding: 1.15rem; margin-bottom: 1.25rem; box-shadow: var(--shadow);
      display: grid; grid-template-columns: 1fr 140px 120px auto; gap: 0.6rem; align-items: end;
    }
    .todo-item {
      background: var(--surface); border: 1px solid var(--border);
      border-radius: 9px; padding: 0.9rem 1.1rem; margin-bottom: 0.7rem;
      display: flex; align-items: flex-start; gap: 0.8rem; box-shadow: var(--shadow);
    }
    .todo-item.done { opacity: 0.65; }
    .todo-item.done .todo-title { text-decoration: line-through; }
    .todo-body { flex: 1; min-width: 0; }
    .todo-title { font-weight: 600; font-size: 0.94rem; }
    .todo-meta { display: flex; gap: 0.45rem; margin-top: 0.3rem; flex-wrap: wrap; align-items: center; }
    .chip { font-family: var(--font-mono); font-size: 0.72rem; padding: 0.1rem 0.45rem; border-radius: 4px; background: var(--surface-alt); border: 1px solid var(--border); }
    .chip-high { background: var(--high-bg); color: var(--high-text); border-color: transparent; font-weight: 700; }
    .chip-medium { background: var(--warn-bg); color: var(--warn-text); border-color: transparent; font-weight: 700; }
    .chip-low { background: var(--ok-bg); color: var(--ok-text); border-color: transparent; font-weight: 700; }
    .todo-notes { font-size: 0.82rem; color: var(--text-muted); margin-top: 0.35rem; }

    .hidden { display: none !important; }

    .toast {
      position: fixed; right: 1.5rem; bottom: 1.5rem; z-index: 200;
      background: #0f2942; color: #fff; padding: 0.7rem 1.1rem; border-radius: 8px;
      font-size: 0.85rem; font-weight: 600; box-shadow: var(--shadow);
      opacity: 0; transform: translateY(8px); pointer-events: none; transition: all 0.2s;
    }
    .toast.show { opacity: 1; transform: translateY(0); }

    @media (max-width: 900px) {
      .layout { grid-template-columns: 1fr; }
      .sidebar { position: static; height: auto; border-right: none; border-bottom: 1px solid var(--border); }
      .todo-add { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-left">
      <a class="brand" href="/">
        <span class="brand-mark">CFB</span>
        <span>Question Sheet &amp; To-Do</span>
      </a>
      <div class="tabs">
        <button class="tab-btn active" id="tab-questions" type="button">Questions (<span id="tab-q-count">0/27</span>)</button>
        <button class="tab-btn" id="tab-todos" type="button">Problems &amp; To-Do (<span id="tab-t-count">0</span>)</button>
      </div>
    </div>
    <div class="topbar-right">
      <span id="save-status" class="save-status">Loaded</span>
      <a class="btn" href="/portal/index.html" target="_blank" rel="noopener">Docs Portal ↗</a>
      <button id="theme-toggle" class="btn" type="button">☾ Dark</button>
      <button id="copy-submit-btn" class="btn btn-success" type="button">Copy Submit Prompt</button>
      <button id="save-btn" class="btn btn-primary" type="button">Save Now</button>
    </div>
  </header>

  <div class="layout">
    <aside class="sidebar">
      <div class="progress-box">
        <div class="progress-top">
          <span>Completion</span>
          <span id="progress-text">0 / 27 (0%)</span>
        </div>
        <div class="progress-bar"><div id="progress-fill" class="progress-fill" style="width:0%"></div></div>
      </div>

      <div class="filter-row">
        <button class="filter-chip active" data-filter="all" type="button">All</button>
        <button class="filter-chip" data-filter="unanswered" type="button">To-Do</button>
        <button class="filter-chip" data-filter="answered" type="button">Done</button>
      </div>

      <div id="part-nav"></div>
    </aside>

    <main class="main">
      <section id="view-questions"></section>

      <section id="view-todos" class="hidden">
        <div class="part-header" style="margin-top:0">
          <h2>Open Problems &amp; Project To-Do List</h2>
          <span class="part-owner">Synced automatically to <code>question_answers.json</code> &amp; <code>Question_Sheet_Missing_Info.md</code></span>
        </div>

        <form id="todo-form" class="todo-add">
          <div>
            <label style="font-size:0.78rem;font-weight:600;display:block;margin-bottom:0.2rem;">Problem / To-Do Description</label>
            <input id="todo-title" type="text" placeholder="e.g., Measure current load cell noise floor on prototype..." required />
            <input id="todo-notes" type="text" placeholder="Optional notes or related ID (e.g., TPM-01, STR-03)" style="margin-top:0.4rem;" />
          </div>
          <div>
            <label style="font-size:0.78rem;font-weight:600;display:block;margin-bottom:0.2rem;">Category</label>
            <select id="todo-cat">
              <option>Hardware</option>
              <option>Firmware</option>
              <option>Software</option>
              <option>Mechanical</option>
              <option>Stakeholder</option>
              <option>Architecture</option>
              <option>Safety</option>
              <option>General</option>
            </select>
          </div>
          <div>
            <label style="font-size:0.78rem;font-weight:600;display:block;margin-bottom:0.2rem;">Priority</label>
            <select id="todo-pri">
              <option>High</option>
              <option selected>Medium</option>
              <option>Low</option>
            </select>
          </div>
          <button class="btn btn-primary" type="submit" style="height:38px;">+ Add Item</button>
        </form>

        <div id="todo-list"></div>
      </section>
    </main>
  </div>

  <div id="toast" class="toast">Saved!</div>

  <script>
    let state = { parts: [], todos: [], updated_at: "" };
    let currentFilter = "all";
    let saveTimer = null;

    // Theme
    const root = document.documentElement;
    const savedTheme = localStorage.getItem("cfb-docs-theme");
    if (savedTheme === "dark" || savedTheme === "light") root.setAttribute("data-theme", savedTheme);
    const themeBtn = document.getElementById("theme-toggle");
    function updateThemeBtn() {
      const dark = root.getAttribute("data-theme") === "dark";
      themeBtn.textContent = dark ? "☀ Light" : "☾ Dark";
    }
    updateThemeBtn();
    themeBtn.addEventListener("click", () => {
      const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      localStorage.setItem("cfb-docs-theme", next);
      updateThemeBtn();
    });

    function showToast(msg) {
      const t = document.getElementById("toast");
      t.textContent = msg;
      t.classList.add("show");
      setTimeout(() => t.classList.remove("show"), 2200);
    }

    function isQuestionAnswered(q) {
      if (q.type === "multi") {
        return q.fields.some(f => (f.value || "").trim().length > 0);
      }
      return (q.value || "").trim().length > 0;
    }

    function collectAnswersPayload() {
      const answers = {};
      for (const part of state.parts) {
        for (const q of part.questions) {
          if (q.type === "multi") {
            const obj = {};
            for (const f of q.fields) obj[f.label] = f.value || "";
            answers[q.id] = obj;
          } else {
            answers[q.id] = q.value || "";
          }
        }
      }
      return { answers, todos: state.todos };
    }

    async function saveToDisk(silent = false) {
      const statusEl = document.getElementById("save-status");
      statusEl.textContent = "Saving...";
      try {
        const res = await fetch("/api/save", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(collectAnswersPayload()),
        });
        const data = await res.json();
        state.updated_at = data.updated_at || "";
        statusEl.textContent = "Saved " + (state.updated_at.split(" ")[1] || "");
        if (!silent) showToast("Saved to question_answers.json & Markdown!");
      } catch (err) {
        statusEl.textContent = "Save failed";
        showToast("Error saving: " + err.message);
      }
    }

    function scheduleAutoSave() {
      document.getElementById("save-status").textContent = "Unsaved changes...";
      clearTimeout(saveTimer);
      saveTimer = setTimeout(() => saveToDisk(true), 800);
    }

    function updateProgress() {
      let total = 0, done = 0;
      const navEl = document.getElementById("part-nav");
      navEl.innerHTML = "";
      for (const part of state.parts) {
        let pDone = 0;
        for (const q of part.questions) {
          total++;
          if (isQuestionAnswered(q)) { done++; pDone++; }
        }
        const a = document.createElement("a");
        a.className = "nav-part";
        a.href = "#" + part.id;
        a.innerHTML = `<span>${part.title.split(":")[0]}</span><span class="nav-count">${pDone}/${part.questions.length}</span>`;
        a.addEventListener("click", () => switchTab("questions"));
        navEl.appendChild(a);
      }
      const pct = total ? Math.round((done / total) * 100) : 0;
      const pending = total - done;
      document.getElementById("progress-text").textContent = `${done} / ${total} (${pct}%)`;
      document.getElementById("progress-fill").style.width = `${pct}%`;
      document.getElementById("tab-q-count").textContent = `${done}/${total}`;
      const chipAll = document.querySelector('.filter-chip[data-filter="all"]');
      const chipTodo = document.querySelector('.filter-chip[data-filter="unanswered"]');
      const chipDone = document.querySelector('.filter-chip[data-filter="answered"]');
      if (chipAll) chipAll.textContent = `All (${total})`;
      if (chipTodo) chipTodo.textContent = `To-Do (${pending})`;
      if (chipDone) chipDone.textContent = `Done (${done})`;
      const openTodos = state.todos.filter(t => !t.done).length;
      document.getElementById("tab-t-count").textContent = `${openTodos} open`;
    }

    function renderQuestions() {
      const container = document.getElementById("view-questions");
      container.innerHTML = "";

      for (const part of state.parts) {
        const visibleQs = part.questions.filter(q => {
          const ans = isQuestionAnswered(q);
          if (currentFilter === "answered") return ans;
          if (currentFilter === "unanswered") return !ans;
          return true;
        });
        if (visibleQs.length === 0) continue;

        const header = document.createElement("div");
        header.className = "part-header";
        header.id = part.id;
        header.innerHTML = `<h2>${part.title}</h2><span class="part-owner">${part.owner}</span>`;
        container.appendChild(header);

        for (const q of visibleQs) {
          const answered = isQuestionAnswered(q);
          const card = document.createElement("div");
          card.className = "q-card " + (answered ? "answered" : "unanswered");
          card.innerHTML = `
            <div class="q-top">
              <div><span class="q-id">${q.id}</span><span class="q-title">${q.title}</span></div>
              <span class="q-status ${answered ? "ok" : "pending"}">${answered ? "Answered" : "Pending"}</span>
            </div>
            <div class="q-unlocks">Unlocks: ${q.unlocks}</div>
            <div class="q-prompt">${q.prompt}</div>
          `;

          const grid = document.createElement("div");
          grid.className = "field-grid";

          if (q.type === "multi") {
            q.fields.forEach(f => {
              const row = document.createElement("div");
              row.className = "field-row";
              const lbl = document.createElement("label");
              lbl.textContent = f.label;
              const inp = document.createElement("input");
              inp.type = "text";
              inp.value = f.value || "";
              inp.placeholder = "Enter " + f.label.toLowerCase() + "...";
              inp.addEventListener("input", () => {
                f.value = inp.value;
                const nowAns = isQuestionAnswered(q);
                card.className = "q-card " + (nowAns ? "answered" : "unanswered");
                const badge = card.querySelector(".q-status");
                badge.className = "q-status " + (nowAns ? "ok" : "pending");
                badge.textContent = nowAns ? "Answered" : "Pending";
                updateProgress();
                scheduleAutoSave();
              });
              row.appendChild(lbl);
              row.appendChild(inp);
              grid.appendChild(row);
            });
          } else {
            const ta = document.createElement("textarea");
            ta.value = q.value || "";
            ta.placeholder = "Type your answer here...";
            ta.addEventListener("input", () => {
              q.value = ta.value;
              const nowAns = isQuestionAnswered(q);
              card.className = "q-card " + (nowAns ? "answered" : "unanswered");
              const badge = card.querySelector(".q-status");
              badge.className = "q-status " + (nowAns ? "ok" : "pending");
              badge.textContent = nowAns ? "Answered" : "Pending";
              updateProgress();
              scheduleAutoSave();
            });
            grid.appendChild(ta);
          }

          card.appendChild(grid);
          container.appendChild(card);
        }
      }

      if (!container.children.length) {
        container.innerHTML = `<div class="q-card"><p style="margin:0;color:var(--text-muted);">No questions match the current filter.</p></div>`;
      }
    }

    function renderTodos() {
      const list = document.getElementById("todo-list");
      list.innerHTML = "";
      state.todos.forEach((t, idx) => {
        const div = document.createElement("div");
        div.className = "todo-item" + (t.done ? " done" : "");
        const priCls = "chip-" + (t.priority || "medium").toLowerCase();
        div.innerHTML = `
          <input type="checkbox" ${t.done ? "checked" : ""} style="width:18px;height:18px;margin-top:3px;cursor:pointer;" />
          <div class="todo-body">
            <div class="todo-title">${t.title}</div>
            <div class="todo-meta">
              <span class="chip">${t.id}</span>
              <span class="chip ${priCls}">${t.priority}</span>
              <span class="chip">${t.category}</span>
            </div>
            ${t.notes ? `<div class="todo-notes">${t.notes}</div>` : ""}
          </div>
          <button class="btn" type="button" title="Delete item">✕</button>
        `;
        div.querySelector('input[type="checkbox"]').addEventListener("change", (e) => {
          t.done = e.target.checked;
          renderTodos();
          updateProgress();
          scheduleAutoSave();
        });
        div.querySelector("button").addEventListener("click", () => {
          state.todos.splice(idx, 1);
          renderTodos();
          updateProgress();
          scheduleAutoSave();
        });
        list.appendChild(div);
      });
    }

    function switchTab(name) {
      const qView = document.getElementById("view-questions");
      const tView = document.getElementById("view-todos");
      const qTab = document.getElementById("tab-questions");
      const tTab = document.getElementById("tab-todos");
      if (name === "todos") {
        qView.classList.add("hidden"); tView.classList.remove("hidden");
        qTab.classList.remove("active"); tTab.classList.add("active");
      } else {
        tView.classList.add("hidden"); qView.classList.remove("hidden");
        tTab.classList.remove("active"); qTab.classList.add("active");
      }
    }

    document.getElementById("tab-questions").addEventListener("click", () => switchTab("questions"));
    document.getElementById("tab-todos").addEventListener("click", () => switchTab("todos"));

    document.querySelectorAll(".filter-chip").forEach(btn => {
      btn.addEventListener("click", () => {
        document.querySelectorAll(".filter-chip").forEach(b => b.classList.remove("active"));
        btn.classList.add("active");
        currentFilter = btn.dataset.filter;
        switchTab("questions");
        renderQuestions();
      });
    });

    document.getElementById("todo-form").addEventListener("submit", (e) => {
      e.preventDefault();
      const titleEl = document.getElementById("todo-title");
      const notesEl = document.getElementById("todo-notes");
      const nextNum = state.todos.length + 1;
      state.todos.unshift({
        id: "TODO-" + String(nextNum).padStart(2, "0"),
        title: titleEl.value.trim(),
        category: document.getElementById("todo-cat").value,
        priority: document.getElementById("todo-pri").value,
        done: false,
        notes: notesEl.value.trim(),
      });
      titleEl.value = "";
      notesEl.value = "";
      renderTodos();
      updateProgress();
      saveToDisk(false);
    });

    document.getElementById("save-btn").addEventListener("click", () => saveToDisk(false));

    document.getElementById("copy-submit-btn").addEventListener("click", async () => {
      await saveToDisk(true);
      let answered = 0, total = 0;
      for (const p of state.parts) for (const q of p.questions) { total++; if (isQuestionAnswered(q)) answered++; }
      const openTodos = state.todos.filter(t => !t.done).length;
      const prompt = `I have saved ${answered}/${total} answers and ${openTodos} open problem/to-do items in question_answers.json (and Question_Sheet_Missing_Info.md). Please apply my answers to System_Process_Design_Worksheet.md, bump the revision, and rebuild the BRS, StRS, SyRS, RTM, GitHub Pages site, and PDFs.`;
      await navigator.clipboard.writeText(prompt);
      showToast("Submit prompt copied! Paste it in chat.");
    });

    async function init() {
      const res = await fetch("/api/data");
      state = await res.json();
      updateProgress();
      renderQuestions();
      renderTodos();
      if (state.updated_at) {
        document.getElementById("save-status").textContent = "Last saved " + state.updated_at;
      }
    }
    init();
  </script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# HTTP Request Handler
# ---------------------------------------------------------------------------

MIME_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".md": "text/markdown; charset=utf-8",
    ".pdf": "application/pdf",
    ".json": "application/json; charset=utf-8",
}


class QuestionSheetHandler(BaseHTTPRequestHandler):
    def _send_json(self, data: Any, status: int = 200) -> None:
        raw = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        if path in ("/", "/index.html"):
            raw = APP_HTML.encode("utf-8")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
            return

        if path == "/api/data":
            self._send_json(load_state())
            return

        # Serve the documentation portal under /portal/...
        if path.startswith("/portal/"):
            rel = path[len("/portal/"):]
            target = (ROOT / rel).resolve()
            if ROOT in target.parents and target.is_file():
                raw = target.read_bytes()
                ctype = MIME_TYPES.get(target.suffix.lower(), "application/octet-stream")
                self.send_response(HTTPStatus.OK)
                self.send_header("Content-Type", ctype)
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)
                return

        self.send_error(HTTPStatus.NOT_FOUND, "Not Found")

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/api/save":
            length = int(self.headers.get("Content-Length", "0"))
            body = self.rfile.read(length).decode("utf-8")
            try:
                payload = json.loads(body)
                record = write_answers_to_disk(payload)
                self._send_json({"ok": True, "updated_at": record["updated_at"]})
            except Exception as exc:
                self._send_json({"ok": False, "error": str(exc)}, status=400)
            return

        self.send_error(HTTPStatus.NOT_FOUND, "Not Found")

    def log_message(self, format: str, *args: Any) -> None:
        # Keep console output concise
        pass


def main() -> None:
    parser = argparse.ArgumentParser(description="Run local CFB Question Sheet & To-Do web app.")
    parser.add_argument("--host", default="127.0.0.1", help="Bind host (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8080, help="Bind port (default: 8080)")
    args = parser.parse_args()

    server = ThreadingHTTPServer((args.host, args.port), QuestionSheetHandler)
    print(f"CFB Question Sheet & To-Do Web App running at http://{args.host}:{args.port}/")
    print(f"Docs Portal preview available at http://{args.host}:{args.port}/portal/index.html")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down.")
        server.server_close()


if __name__ == "__main__":
    main()
