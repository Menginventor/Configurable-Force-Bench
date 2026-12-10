#!/usr/bin/env python3
"""
Configurable Force Bench — ISO/IEC/IEEE 15288 & 29148 Specification Generator

Reads the master System_Process_Design_Worksheet.md (Single Source of Truth)
and generates clean, cross-linked, publication-safe specifications in docs/:
  - docs/index.md  (Documentation Hub & Dashboard)
  - docs/BRS.md    (Business Requirements Specification — ISO 29148 §9.2 / 15288 §6.4.1)
  - docs/StRS.md   (Stakeholder Requirements Specification — ISO 29148 §9.3 / 15288 §6.4.2)
  - docs/SyRS.md   (System Requirements Specification — ISO 29148 §9.4 / 15288 §6.4.3)
  - docs/RTM.md    (Bi-Directional Requirements Traceability Matrix & Open Items)

Note: Verbatim ISO/IEC/IEEE 15288:2023 standard text in the worksheet is
intentionally excluded from generated docs/ outputs so the GitHub Pages site
contains only original project engineering content.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parent.parent
WORKSHEET_PATH = ROOT / "System_Process_Design_Worksheet.md"
DOCS_DIR = ROOT / "docs"


# ---------------------------------------------------------------------------
# Parsing helpers
# ---------------------------------------------------------------------------

def parse_metadata(text: str) -> Dict[str, str]:
    """Extract key-value pairs from the top document control table."""
    meta: Dict[str, str] = {}
    for match in re.finditer(r"^\|\s*\*\*(.+?)\*\*\s*\|\s*(.+?)\s*\|$", text, re.MULTILINE):
        key = match.group(1).strip()
        val = match.group(2).strip()
        meta[key] = val
    return meta


def parse_revision_history(text: str) -> str:
    """Extract the Revision History markdown table."""
    m = re.search(
        r"### Revision History\s*\n\n(\|.+?\n(?:\|.+?\n)+)",
        text,
        re.DOTALL,
    )
    return m.group(1).strip() if m else ""


def parse_system_introduction(text: str) -> str:
    """Extract the System Introduction section."""
    m = re.search(r"## System Introduction\s*\n\n(.+?)\n---\n", text, re.DOTALL)
    return m.group(1).strip() if m else ""


def extract_draft_blocks(section_text: str) -> Dict[str, str]:
    """
    Extract draft content keyed by task heading (e.g., '1) Review changes...')
    within a clause section. Strips verbatim ISO Notes/Purpose/Outcomes.
    """
    blocks: Dict[str, str] = {}
    # Split by activity headings (## a), ## b), ...) and task headings (### 1), ...)
    current_act = ""
    act_parts = re.split(r"(?m)^## ([a-f]\) .+)$", section_text)
    # act_parts: [preamble, act1_title, act1_body, act2_title, act2_body, ...]
    for i in range(1, len(act_parts), 2):
        current_act = act_parts[i].strip()
        act_code = current_act.split(")")[0].strip()  # 'a', 'b', ...
        act_body = act_parts[i + 1]

        task_parts = re.split(r"(?m)^### (\d+\) .+)$", act_body)
        for j in range(1, len(task_parts), 2):
            task_title = task_parts[j].strip()
            task_num = task_title.split(")")[0].strip()
            task_body = task_parts[j + 1]

            # Find first '* **Draft Entry' or '* **' draft bullet or table after notes
            draft_match = re.search(r"(?m)^(\* \*\*Draft Entry.*)$", task_body)
            if draft_match:
                draft_content = task_body[draft_match.start():].strip()
                # Remove trailing horizontal rules
                draft_content = re.sub(r"\n---\s*$", "", draft_content).strip()
                blocks[f"{act_code}.{task_num}"] = draft_content
    return blocks


def split_clauses(text: str) -> Dict[str, str]:
    """Split worksheet into major ISO clauses (6.4.1 through 6.4.5)."""
    clauses: Dict[str, str] = {}
    parts = re.split(r"(?m)^# (6\.4\.\d .+?)Process\s*$", text)
    # Also handle Checklist at end
    for i in range(1, len(parts), 2):
        clause_id = parts[i].split()[0].strip()
        body = parts[i + 1]
        # Strip trailing Information Needed Checklist if present
        body = re.split(r"(?m)^# Information Needed Checklist", body)[0]
        clauses[clause_id] = body.strip()
    return clauses


def strip_draft_wrapper(draft_md: str) -> str:
    """
    Clean up '* **Draft Entry...:**' wrapper so content reads natively inside
    BRS / StRS / SyRS specifications.
    """
    lines = draft_md.splitlines()
    if not lines:
        return ""
    first = lines[0]
    # Single-line draft entry: * **Draft Entry:** Some text
    m_inline = re.match(r"^\* \*\*Draft Entry(?:\s*\([^)]*\))?:\*\*\s+(.+)$", first)
    if m_inline and len(lines) == 1:
        return m_inline.group(1).strip()

    # Multi-line draft entry starting with header bullet
    m_head = re.match(r"^\* \*\*Draft Entry(?:\s*\(([^)]*)\))?:\*\*\s*(.*)$", first)
    if m_head:
        rest = lines[1:]
        # Dedent two leading spaces if every non-empty line is indented by 2 spaces
        cleaned: List[str] = []
        if m_head.group(2).strip():
            cleaned.append(m_head.group(2).strip())
        for ln in rest:
            if ln.startswith("  "):
                cleaned.append(ln[2:])
            else:
                cleaned.append(ln)
        return "\n".join(cleaned).strip()
    return draft_md.strip()


def parse_markdown_table(text: str) -> List[Dict[str, str]]:
    """Parse the first markdown pipe table found in text into a list of dicts."""
    lines = [ln.strip() for ln in text.splitlines() if ln.strip().startswith("|")]
    if len(lines) < 3:
        return []
    headers = [h.strip() for h in lines[0].strip("|").split("|")]
    rows: List[Dict[str, str]] = []
    for ln in lines[2:]:
        cols = [c.strip() for c in ln.strip("|").split("|")]
        if len(cols) == len(headers):
            rows.append(dict(zip(headers, cols)))
    return rows


def extract_info_needed(text: str) -> List[Tuple[str, str]]:
    """Return list of (context_hint, info_needed_text) across a markdown string."""
    results: List[Tuple[str, str]] = []
    current_heading = "Document Control"
    for line in text.splitlines():
        h = re.match(r"^#{1,4}\s+(.+)$", line)
        if h:
            current_heading = h.group(1).strip()
        for m in re.finditer(r"\[INFO NEEDED:\s*([^\]]+)\]", line):
            desc = m.group(1).strip()
            if desc == "...":
                continue
            results.append((current_heading, desc))
    return results


# ---------------------------------------------------------------------------
# Cross-linking helpers
# ---------------------------------------------------------------------------

ID_TARGET_DOC = {
    "BMA-": "BRS.md",
    "STK-": "StRS.md",
    "SC-": "StRS.md",
    "CON-": "StRS.md",
    "STN-": "StRS.md",
    "STR-": "StRS.md",
    "MOE-": "StRS.md",
    "MOS-": "StRS.md",
    "SYS-": "SyRS.md",
    "TPM-": "SyRS.md",
    "ARCH-": "SyRS.md",
    "DES-": "SyRS.md",
    "VP-": "SAD.md",
    "VIEW-": "SAD.md",
    "ADR-": "ADR.md",
    "CM-": "SAD.md",
    "CONC-": "SAD.md",
    "PERSP-": "SAD.md",
    "ASP-": "SAD.md",
}


def target_doc_for_id(item_id: str) -> str | None:
    for prefix, doc in ID_TARGET_DOC.items():
        if item_id.startswith(prefix):
            return doc
    return None


def anchor_id(item_id: str) -> str:
    return item_id.lower()


def linkify_ids(text: str, current_doc: str) -> str:
    """
    Convert backtick-wrapped IDs (e.g., `STR-01`) into clickable cross-document
    markdown links when referencing another document (or local anchor).
    Skips IDs that are already inside markdown links or HTML tags.
    """
    pattern = re.compile(r"`((?:BMA|STK|SC|CON|STN|STR|MOE|MOS|SYS|TPM|ARCH|DES|VP|VIEW|ADR|CM|CONC|PERSP|ASP)-(?:[A-Z]+-)?\d+)`")

    def repl(match: re.Match) -> str:
        item_id = match.group(1)
        doc = target_doc_for_id(item_id)
        if not doc:
            return match.group(0)
        if doc == current_doc:
            return f"[`{item_id}`](#{anchor_id(item_id)})"
        return f"[`{item_id}`]({doc}#{anchor_id(item_id)})"

    # Process line-by-line so we don't break code fences or HTML anchors
    out_lines: List[str] = []
    in_fence = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            out_lines.append(line)
            continue
        if in_fence:
            out_lines.append(line)
            continue
        # If this is a table row whose first cell defines an ID, inject an HTML anchor
        # in the first cell and linkify the remaining cells.
        m_row = re.match(r"^(\|\s*)`((?:BMA|STK|SC|CON|STN|STR|MOE|MOS|SYS|TPM|ARCH|DES)-[A-Z0-9-]+)`(\s*\|)(.*)$", line)
        if m_row:
            def_id = m_row.group(2)
            rest = pattern.sub(repl, m_row.group(4))
            if target_doc_for_id(def_id) == current_doc:
                out_lines.append(
                    f'{m_row.group(1)}<a id="{anchor_id(def_id)}"></a>`{def_id}`{m_row.group(3)}{rest}'
                )
            else:
                out_lines.append(
                    f"{m_row.group(1)}{repl(re.match(pattern, f'`{def_id}`'))}{m_row.group(3)}{rest}"
                )
            continue

        # If a bullet defines an ID (e.g., `* **`BMA-PROB-01` (...):**` or `* `CON-01`:` or `* **SC-01 (...):**`)
        m_bul = re.match(
            r"^(\s*[-*]\s+(?:\*\*)?)`((?:BMA|STK|SC|CON|STN|STR|MOE|MOS|SYS|TPM|ARCH|DES)-(?:[A-Z]+-)?\d+)`(.*)$",
            line,
        )
        if m_bul and target_doc_for_id(m_bul.group(2)) == current_doc:
            def_id = m_bul.group(2)
            rest = pattern.sub(repl, m_bul.group(3))
            out_lines.append(
                f'{m_bul.group(1)}<a id="{anchor_id(def_id)}"></a>`{def_id}`{rest}'
            )
            continue

        # Also catch bold non-backticked scenario definitions like `* **SC-01 (...):**`
        m_sc = re.match(r"^(\s*[-*]\s+\*\*)(SC-\d+)(\s+\([^)]+\):.*)$", line)
        if m_sc and current_doc == "StRS.md":
            def_id = m_sc.group(2)
            rest = pattern.sub(repl, m_sc.group(3))
            out_lines.append(f'{m_sc.group(1)}<a id="{anchor_id(def_id)}"></a>{def_id}{rest}')
            continue

        # Catch inline decision definitions like `* **Key Decisions:** `STR-DEC-01`:` or `(`BMA-DEC-01`):`
        m_dec = re.search(r"`((?:BMA|STR|SYS|ARCH|DES)-DEC-\d+)`", line)
        if m_dec and target_doc_for_id(m_dec.group(1)) == current_doc and f'id="{anchor_id(m_dec.group(1))}"' not in "\n".join(out_lines):
            def_id = m_dec.group(1)
            anchored = line.replace(f"`{def_id}`", f'<a id="{anchor_id(def_id)}"></a>`{def_id}`', 1)
            # Linkify any other IDs on the same line except the just-anchored one
            parts = anchored.split(f'<a id="{anchor_id(def_id)}"></a>`{def_id}`', 1)
            out_lines.append(
                pattern.sub(repl, parts[0])
                + f'<a id="{anchor_id(def_id)}"></a>`{def_id}`'
                + pattern.sub(repl, parts[1])
            )
            continue

        out_lines.append(pattern.sub(repl, line))
    return "\n".join(out_lines)


def make_doc_header(
    doc_id: str,
    title: str,
    iso_ref: str,
    meta: Dict[str, str],
    rev_table: str,
) -> str:
    rev = meta.get("Revision", "`Rev 0.1`")
    status = meta.get("Baseline Status", "Working Draft")
    date = meta.get("Date", "2026-12-03")
    org = meta.get("Organization", "BRAIN Robotics Lab, IST, VISTEC")
    soi = meta.get("System of Interest (SoI)", "Configurable Force Bench (CFB)")
    authors = meta.get("Author(s)", "`[INFO NEEDED]`")

    return f"""# {title}

> **Generated Document:** Automatically generated from `System_Process_Design_Worksheet.md` ({rev}) via `scripts/generate_specs.py`. Do not edit directly—update the master worksheet and re-run the generator.

| Field | Value |
| :--- | :--- |
| **Document ID** | `{doc_id}` |
| **System of Interest (SoI)** | {soi} |
| **Organization** | {org} |
| **Revision** | {rev} |
| **Baseline Status** | {status} |
| **Author(s)** | {authors} |
| **Date** | {date} |
| **ISO Alignment** | {iso_ref} |
| **Related Specs** | [Portal](../index.html) · [BRS](BRS.md) · [StRS](StRS.md) · [SyRS](SyRS.md) · [SAD](SAD.md) · [ADR](ADR.md) · [RTM](RTM.md) |

## Revision History

{rev_table}
"""


# ---------------------------------------------------------------------------
# Spec Generators
# ---------------------------------------------------------------------------

def generate_brs(meta: Dict[str, str], rev_table: str, intro: str, bma: Dict[str, str]) -> str:
    header = make_doc_header(
        doc_id="CFB-BRS-001",
        title="Business Requirements Specification (BRS)",
        iso_ref="ISO/IEC/IEEE 29148:2018 §9.2 & ISO/IEC/IEEE 15288:2023 §6.4.1",
        meta=meta,
        rev_table=rev_table,
    )

    body = f"""
---

## 1. Purpose, Scope & System Overview

This Business Requirements Specification (BRS) defines the strategic problem, opportunity space, preliminary life cycle concepts, and preferred solution class for the **Configurable Force Bench (CFB)**. It provides the upstream baseline for the [Stakeholder Requirements Specification (StRS)](StRS.md).

### 1.1 System Introduction

{intro}

---

## 2. Organizational Context & Trade-Space Analysis

### 2.1 Organizational Strategy & Capability Gaps

{strip_draft_wrapper(bma.get("a.1", ""))}

### 2.2 Business Analysis Strategy & Enabling Systems

{strip_draft_wrapper(bma.get("a.2", ""))}

**Enabling Systems & Access:**
{strip_draft_wrapper(bma.get("a.3", ""))}

### 2.3 SWOT & Trade-Space Factors

{strip_draft_wrapper(bma.get("b.1", ""))}

---

## 3. Business Problem, Opportunity & Success Measures

{strip_draft_wrapper(bma.get("b.2", ""))}

### 3.1 Prioritization Against Competing Needs

{strip_draft_wrapper(bma.get("b.3", ""))}

---

## 4. Preliminary Life Cycle & Operational Concepts

{strip_draft_wrapper(bma.get("c.1", ""))}

---

## 5. Solution Space & Alternative Solution Class Evaluation

### 5.1 Candidate Solution Classes

{strip_draft_wrapper(bma.get("c.2", ""))}

### 5.2 Trade-Off Evaluation Matrix

{strip_draft_wrapper(bma.get("d.1", ""))}

### 5.3 Preferred Solution Class Selection

{strip_draft_wrapper(bma.get("d.2", ""))}

### 5.4 Feedback to Strategic Life Cycle Concepts

{strip_draft_wrapper(bma.get("d.3", ""))}

---

## 6. Governance, Decisions & Traceability

* **Key Decision Record:** {strip_draft_wrapper(bma.get("e.1", ""))}
* **Traceability:** {strip_draft_wrapper(bma.get("e.2", ""))}
* **Baseline Artefacts:** {strip_draft_wrapper(bma.get("e.3", ""))}
* **Next Downstream Document:** [Stakeholder Requirements Specification (StRS)](StRS.md) · [Traceability Matrix (RTM)](RTM.md)
"""
    return header + linkify_ids(body, "BRS.md")


def generate_strs(meta: Dict[str, str], rev_table: str, stk: Dict[str, str]) -> str:
    header = make_doc_header(
        doc_id="CFB-StRS-001",
        title="Stakeholder Requirements Specification (StRS)",
        iso_ref="ISO/IEC/IEEE 29148:2018 §9.3 & ISO/IEC/IEEE 15288:2023 §6.4.2",
        meta=meta,
        rev_table=rev_table,
    )

    body = f"""
---

## 1. Purpose & Scope

This Stakeholder Requirements Specification (StRS) captures the stakeholders, operational context, scenarios, constraints, prioritized needs, and validated stakeholder requirements for the **Configurable Force Bench (CFB)**. It traces upstream to the [Business Requirements Specification (BRS)](BRS.md) and downstream to the [System Requirements Specification (SyRS)](SyRS.md).

---

## 2. Stakeholder Identification & Elicitation Strategy

### 2.1 Stakeholder Register

{strip_draft_wrapper(stk.get("a.1", ""))}

### 2.2 Elicitation & Conflict Resolution Strategy

{strip_draft_wrapper(stk.get("a.2", ""))}

---

## 3. Operational Concept & Context of Use

### 3.1 Context of Use

{strip_draft_wrapper(stk.get("b.1", ""))}

### 3.2 Operational Environment & Intended Users

{strip_draft_wrapper(stk.get("b.3", ""))}

### 3.3 Human-System Interactions & Usability Factors

{strip_draft_wrapper(stk.get("b.4", ""))}

---

## 4. Operational, Support & Failure Scenarios

{strip_draft_wrapper(stk.get("b.2", ""))}

---

## 5. External Interface Boundaries & Constraints

### 5.1 External Interface Boundaries

{strip_draft_wrapper(stk.get("b.5", ""))}

### 5.2 System Constraints

{strip_draft_wrapper(stk.get("b.6", ""))}

---

## 6. Prioritized Stakeholder Needs

{strip_draft_wrapper(stk.get("c.3", ""))}

---

## 7. Stakeholder Requirements

{strip_draft_wrapper(stk.get("d.2", ""))}

---

## 8. Critical Performance Measures (MOEs & MOSs)

{strip_draft_wrapper(stk.get("e.2", ""))}

---

## 9. Requirements Analysis, Open Issues & Agreement

### 9.1 Quality & Consistency Audit

{strip_draft_wrapper(stk.get("e.1", ""))}

### 9.2 Open Issues

{strip_draft_wrapper(stk.get("e.4", ""))}

### 9.3 Stakeholder Review & Agreement

* **Validation Review:** {strip_draft_wrapper(stk.get("e.3", ""))}
* **Sign-Off Status:** {strip_draft_wrapper(stk.get("f.1", ""))}
* **Key Decisions:** {strip_draft_wrapper(stk.get("f.2", ""))}
* **Baseline Artefacts:** {strip_draft_wrapper(stk.get("f.4", ""))}
* **Downstream Specification:** [System Requirements Specification (SyRS)](SyRS.md) · [Traceability Matrix (RTM)](RTM.md)
"""
    return header + linkify_ids(body, "StRS.md")


def generate_syrs(
    meta: Dict[str, str],
    rev_table: str,
    sys_b: Dict[str, str],
    arch_b: Dict[str, str],
    des_b: Dict[str, str],
) -> str:
    header = make_doc_header(
        doc_id="CFB-SyRS-001",
        title="System Requirements Specification (SyRS / SYS)",
        iso_ref="ISO/IEC/IEEE 29148:2018 §9.4 & ISO/IEC/IEEE 15288:2023 §6.4.3 (with §6.4.4–6.4.5 Allocation)",
        meta=meta,
        rev_table=rev_table,
    )

    body = f"""
---

## 1. Purpose & Scope

This System Requirements Specification (SyRS) transforms the user-oriented [Stakeholder Requirements Specification (StRS)](StRS.md) into measurable, verifiable technical requirements, critical performance measures (TPMs), and preliminary architectural/interface allocations for the **Configurable Force Bench (CFB)**.

---

## 2. System Functional Boundary & External Flows

{strip_draft_wrapper(sys_b.get("a.1", ""))}

---

## 3. System Modes & Core Functions

{strip_draft_wrapper(sys_b.get("b.1", ""))}

---

## 4. Implementation Constraints

{strip_draft_wrapper(sys_b.get("b.2", ""))}

---

## 5. Technical System Requirements

> **Verification Methods:** `I` = Inspection · `A` = Analysis · `D` = Demonstration · `T` = Test

{strip_draft_wrapper(sys_b.get("b.4", ""))}

---

## 6. Technical Performance Measures (TPMs / MOPs)

{strip_draft_wrapper(sys_b.get("c.2", ""))}

---

## 7. Requirements Analysis, Decisions & Verification Strategy

### 7.1 Verification & Definition Strategy

{strip_draft_wrapper(sys_b.get("a.2", ""))}

### 7.2 Coupling & Conflict Analysis

{strip_draft_wrapper(sys_b.get("c.1", ""))}

### 7.3 Key Technical Decisions

{strip_draft_wrapper(sys_b.get("d.2", ""))}

---

## 8. Preliminary Architecture & Design Allocation (ISO 15288 §6.4.4–6.4.5)

### 8.1 Logical / Physical Architecture Block Diagram

{strip_draft_wrapper(arch_b.get("d.2", ""))}

### 8.2 Preliminary Design Element Breakdown

{strip_draft_wrapper(des_b.get("b.3", ""))}

### 8.3 Preliminary Interface Control Definitions (ICDs)

{strip_draft_wrapper(des_b.get("b.6", ""))}
"""
    return header + linkify_ids(body, "SyRS.md")


def generate_rtm(
    meta: Dict[str, str],
    rev_table: str,
    stk: Dict[str, str],
    sys_b: Dict[str, str],
    arch_b: Dict[str, str],
    des_b: Dict[str, str],
    full_worksheet: str,
) -> Tuple[str, int]:
    """Generate Bi-Directional Requirements Traceability Matrix + Open Items Tracker."""
    header = make_doc_header(
        doc_id="CFB-RTM-001",
        title="Requirements Traceability Matrix (RTM) & Open Items",
        iso_ref="ISO/IEC/IEEE 15288:2023 §6.4.1–6.4.5 Bi-Directional Traceability",
        meta=meta,
        rev_table=rev_table,
    )

    str_rows = parse_markdown_table(stk.get("d.2", ""))
    sys_rows = parse_markdown_table(sys_b.get("b.4", ""))
    arch_rows = parse_markdown_table(arch_b.get("d.2", ""))
    des_rows = parse_markdown_table(des_b.get("b.3", ""))

    # Build lookup maps: STR -> [SYS], SYS -> [ARCH], ARCH -> [DES]
    str_to_sys: Dict[str, List[str]] = {}
    for row in sys_rows:
        sys_id = row.get("Sys Req ID", "").strip("` ")
        traces = re.findall(r"STR-\d+", row.get("Traces To", ""))
        for st in traces:
            str_to_sys.setdefault(st, []).append(sys_id)

    sys_to_arch: Dict[str, List[str]] = {}
    for row in arch_rows:
        arch_id = row.get("Entity ID", "").strip("` ")
        alloc_text = row.get("Allocated System Requirements", "")
        # Handle ranges like SYS-FUNC-01–04
        for m_rng in re.finditer(r"(SYS-[A-Z]+-)(\d+)[–-](\d+)", alloc_text):
            prefix, start, end = m_rng.group(1), int(m_rng.group(2)), int(m_rng.group(3))
            for n in range(start, end + 1):
                sys_to_arch.setdefault(f"{prefix}{n:02d}", []).append(arch_id)
        for sid in re.findall(r"SYS-[A-Z]+-\d+", alloc_text):
            if arch_id not in sys_to_arch.setdefault(sid, []):
                sys_to_arch[sid].append(arch_id)

    arch_to_des: Dict[str, List[str]] = {}
    for row in des_rows:
        des_id = row.get("Design ID", "").strip("` ")
        parents = re.findall(r"ARCH-ENT-\d+", row.get("Parent Arch Entity", ""))
        # Also catch shorthand like `ARCH-ENT-04`, `06`
        parent_raw = row.get("Parent Arch Entity", "")
        for m_short in re.finditer(r"ARCH-ENT-(\d+)`?,\s*`?(\d+)", parent_raw):
            parents.append(f"ARCH-ENT-{m_short.group(2)}")
        for p in dict.fromkeys(parents):
            arch_to_des.setdefault(p, []).append(des_id)

    # Construct End-to-End Traceability Table
    rtm_lines = [
        "| Stakeholder Req (`StRS`) | Traces Upstream (`STN` / `CON`) | System Reqs (`SyRS`) | Arch Entities | Design Elements |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for row in str_rows:
        str_id = row.get("Req ID", "").strip("` ")
        upstream = row.get("Traces To", "")
        sys_list = str_to_sys.get(str_id, [])
        arch_list: List[str] = []
        for s in sys_list:
            for a in sys_to_arch.get(s, []):
                if a not in arch_list:
                    arch_list.append(a)
        des_list: List[str] = []
        for a in arch_list:
            for d in arch_to_des.get(a, []):
                if d not in des_list:
                    des_list.append(d)

        sys_str = ", ".join(f"`{s}`" for s in sys_list) if sys_list else "_None (Constraint/Process)_"
        arch_str = ", ".join(f"`{a}`" for a in arch_list) if arch_list else "_TBD_"
        des_str = ", ".join(f"`{d}`" for d in des_list) if des_list else "_TBD_"
        rtm_lines.append(f"| `{str_id}` | {upstream} | {sys_str} | {arch_str} | {des_str} |")

    # Extract all [INFO NEEDED] items
    info_items = extract_info_needed(full_worksheet)
    open_lines = [
        "| # | Worksheet Section | Missing Information (`[INFO NEEDED]`) |",
        "| :---: | :--- | :--- |",
    ]
    for idx, (sec, desc) in enumerate(info_items, 1):
        open_lines.append(f"| {idx} | {sec} | {desc} |")

    body = f"""
---

## 1. End-to-End Bi-Directional Traceability

Every stakeholder requirement in [StRS](StRS.md) traces upstream to stakeholder needs / [BRS](BRS.md) and downstream through [SyRS](SyRS.md) to architecture entities and design elements.

{chr(10).join(rtm_lines)}

---

## 2. Open `[INFO NEEDED]` Tracker ({len(info_items)} items remaining)

Fill these items in `System_Process_Design_Worksheet.md` and re-run `python scripts/generate_specs.py` to update all specifications automatically.

{chr(10).join(open_lines)}
"""
    return header + linkify_ids(body, "RTM.md"), len(info_items)


def generate_index(
    meta: Dict[str, str],
    intro: str,
    arch_b: Dict[str, str],
    counts: Dict[str, int],
) -> str:
    rev = meta.get("Revision", "`Rev 0.1`")
    status = meta.get("Baseline Status", "Working Draft")
    date = meta.get("Date", "2026-12-03")
    org = meta.get("Organization", "BRAIN Robotics Lab, IST, VISTEC")

    # Extract just the mermaid block from arch_b d.2
    m_mermaid = re.search(r"```mermaid.*?```", arch_b.get("d.2", ""), re.DOTALL)
    mermaid_block = m_mermaid.group(0) if m_mermaid else ""

    return f"""# Configurable Force Bench — Systems Engineering Documentation

> **Organization:** {org}  
> **Revision:** {rev} · **Status:** {status} · **Last Generated:** {date}

## Specification Suite

This site publishes the linked **ISO/IEC/IEEE 15288:2023** & **ISO/IEC/IEEE 29148:2018** specifications automatically generated from the master engineering worksheet (`System_Process_Design_Worksheet.md`).

| Document | ID | ISO Reference | Items | Link |
| :--- | :--- | :--- | :---: | :--- |
| **Business Requirements Specification (BRS)** | `CFB-BRS-001` | ISO 15288 §6.4.1 / ISO 29148 §9.2 | Problem, SWOT, 4 Solution Classes | [Open BRS →](BRS.md) |
| **Stakeholder Requirements Specification (StRS)** | `CFB-StRS-001` | ISO 15288 §6.4.2 / ISO 29148 §9.3 | {counts['str']} Stakeholder Reqs · {counts['stn']} Needs | [Open StRS →](StRS.md) |
| **System Requirements Specification (SyRS / SYS)** | `CFB-SyRS-001` | ISO 15288 §6.4.3 / ISO 29148 §9.4 | {counts['sys']} System Reqs · 9 ICDs | [Open SyRS →](SyRS.md) |
| **Requirements Traceability Matrix (RTM)** | `CFB-RTM-001` | ISO 15288 §6.4.1–6.4.5 | {counts['open']} Open `[INFO NEEDED]` Items | [Open RTM →](RTM.md) |

---

## System Overview

{intro}

---

## System Architecture Overview

{mermaid_block}

---

## Workflow: Updating Specifications

1. Edit the master worksheet `System_Process_Design_Worksheet.md` (bump the revision in the **Revision History** table when baselining).
2. Run the generator:
   ```bash
   python scripts/generate_specs.py
   ```
3. Commit and push to GitHub — GitHub Pages automatically serves the updated `docs/` web view.
"""


def main() -> None:
    if not WORKSHEET_PATH.exists():
        raise FileNotFoundError(f"Master worksheet not found: {WORKSHEET_PATH}")

    raw = WORKSHEET_PATH.read_text(encoding="utf-8")
    meta = parse_metadata(raw)
    rev_table = parse_revision_history(raw)
    intro = parse_system_introduction(raw)
    clauses = split_clauses(raw)

    bma = extract_draft_blocks(clauses.get("6.4.1", ""))
    stk = extract_draft_blocks(clauses.get("6.4.2", ""))
    sys_b = extract_draft_blocks(clauses.get("6.4.3", ""))
    arch_b = extract_draft_blocks(clauses.get("6.4.4", ""))
    des_b = extract_draft_blocks(clauses.get("6.4.5", ""))

    DOCS_DIR.mkdir(parents=True, exist_ok=True)

    brs_md = generate_brs(meta, rev_table, intro, bma)
    strs_md = generate_strs(meta, rev_table, stk)
    syrs_md = generate_syrs(meta, rev_table, sys_b, arch_b, des_b)
    rtm_md, open_count = generate_rtm(meta, rev_table, stk, sys_b, arch_b, des_b, raw)

    counts = {
        "stn": len(parse_markdown_table(stk.get("c.3", ""))),
        "str": len(parse_markdown_table(stk.get("d.2", ""))),
        "sys": len(parse_markdown_table(sys_b.get("b.4", ""))),
        "open": open_count,
    }
    (DOCS_DIR / "BRS.md").write_text(brs_md, encoding="utf-8")
    (DOCS_DIR / "StRS.md").write_text(strs_md, encoding="utf-8")
    (DOCS_DIR / "SyRS.md").write_text(syrs_md, encoding="utf-8")
    (DOCS_DIR / "RTM.md").write_text(rtm_md, encoding="utf-8")

    print("Generated specification suite in docs/:")
    print(f"  - docs/BRS.md")
    print(f"  - docs/StRS.md  ({counts['stn']} needs, {counts['str']} requirements)")
    print(f"  - docs/SyRS.md  ({counts['sys']} system requirements)")
    print(f"  - docs/RTM.md   ({counts['open']} open [INFO NEEDED] items)")


if __name__ == "__main__":
    main()
