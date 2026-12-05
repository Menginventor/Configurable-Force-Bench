# Configurable Force Bench (CFB)

**Organization:** BRAIN Robotics Laboratory, School of Information Science and Technology (IST), VISTEC  
**Current Revision:** `Rev 0.3` (`v0.3.0-pdr-candidate`)

## Systems Engineering Documentation Portal (Single Source of Truth)

This repository uses the **ISO/IEC/IEEE 15288:2023** master worksheet to automatically generate linked **ISO/IEC/IEEE 29148:2018** specifications (`docs/`), a static **GitHub Pages** web documentation portal (`index.html`, `brs.html`, `strs.html`, `syrs.html`, `rtm.html`), and publication-grade **A4 PDFs** (`pdf/`).

| Artifact | Web View | A4 PDF | Source Markdown |
| :--- | :--- | :--- | :--- |
| **Documentation Portal** | [index.html](index.html) | — | — |
| **01 — Business Requirements (BRS)** | [brs.html](brs.html) | [01-brs-rev0.3.pdf](pdf/01-brs-rev0.3.pdf) | [docs/BRS.md](docs/BRS.md) |
| **02 — Stakeholder Requirements (StRS)** | [strs.html](strs.html) | [02-strs-rev0.3.pdf](pdf/02-strs-rev0.3.pdf) | [docs/StRS.md](docs/StRS.md) |
| **03 — System Requirements (SyRS)** | [syrs.html](syrs.html) | [03-syrs-rev0.3.pdf](pdf/03-syrs-rev0.3.pdf) | [docs/SyRS.md](docs/SyRS.md) |
| **04 — Traceability Matrix (RTM)** | [rtm.html](rtm.html) | [04-rtm-rev0.3.pdf](pdf/04-rtm-rev0.3.pdf) | [docs/RTM.md](docs/RTM.md) |

## Rebuilding Everything (One Command)

Whenever you update [System_Process_Design_Worksheet.md](System_Process_Design_Worksheet.md):

```bash
python scripts/build_site.py
```

This runs:
1. `scripts/generate_specs.py` → extracts project content (excluding verbatim copyrighted ISO text) into `docs/BRS.md`, `docs/StRS.md`, `docs/SyRS.md`, and `docs/RTM.md`.
2. `scripts/build_site.py` → compiles `index.html`, `brs.html`, `strs.html`, `syrs.html`, `rtm.html` with interactive sidebar TOC, instant search, dark mode, Mermaid diagrams, and A4 PDFs under `pdf/`.

## Deploying on GitHub Pages

1. Push this repository to GitHub.
2. Go to **Settings → Pages → Build and deployment**.
3. Set **Source** to **Deploy from a branch**, select branch **`main`** and folder **`/ (root)`**, then click **Save**.

> **Copyright Note:** `System_Process_Design_Worksheet.md` contains verbatim ISO/IEC/IEEE 15288:2023 text for internal exercise and must not be published publicly. The generator intentionally excludes verbatim ISO text from `docs/`, `*.html`, and `pdf/`. If this GitHub repository itself is public, keep `System_Process_Design_Worksheet.md` out of the public branch (e.g., via `.gitignore` or a private repo).

## Local Question Sheet & To-Do Web Interface

Answer missing `[INFO NEEDED]` questions and track project problems/to-dos in your browser:

```bash
python scripts/question_server.py
```

Then open `http://127.0.0.1:8080/` (your answers and to-do list auto-save to `question_answers.json` and sync directly to [Question_Sheet_Missing_Info.md](Question_Sheet_Missing_Info.md)). The documentation portal preview is also available at `http://127.0.0.1:8080/portal/index.html`.

## Local Preview (Docs Portal Only)

```bash
python -m http.server 8000
```
Then open `http://localhost:8000/index.html` in your browser.
