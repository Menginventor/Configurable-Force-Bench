# Configurable Force Bench (CFB)

**Organization:** BRAIN Robotics Laboratory, School of Information Science and Technology (IST), VISTEC  
**Current Revision:** `Rev 0.4` (`v0.4.0-sad-pdr` · SAD `Rev 0.1`)

## Systems Engineering Documentation Portal (Single Source of Truth)

This repository uses the **ISO/IEC/IEEE 15288:2023** master worksheet to automatically generate linked **ISO/IEC/IEEE 29148:2018** & **ISO/IEC/IEEE 42010:2022** specifications (`docs/`), a static **GitHub Pages** web documentation portal (`index.html`, `brs.html`, `strs.html`, `syrs.html`, `sad.html`, `rtm.html`), and publication-grade **A4 PDFs** (`pdf/`).

| Artifact | Web View | A4 PDF | Source Markdown |
| :--- | :--- | :--- | :--- |
| **Documentation Portal** | [index.html](index.html) | — | — |
| **01 — Business Requirements (BRS)** | [brs.html](brs.html) | [01-brs-rev0.4.pdf](pdf/01-brs-rev0.4.pdf) | [docs/BRS.md](docs/BRS.md) |
| **02 — Stakeholder Requirements (StRS)** | [strs.html](strs.html) | [02-strs-rev0.4.pdf](pdf/02-strs-rev0.4.pdf) | [docs/StRS.md](docs/StRS.md) |
| **03 — System Requirements (SyRS)** | [syrs.html](syrs.html) | [03-syrs-rev0.4.pdf](pdf/03-syrs-rev0.4.pdf) | [docs/SyRS.md](docs/SyRS.md) |
| **04 — System Architecture Description (SAD — ISO 42010:2022)** | [sad.html](sad.html) | [04-sad-rev0.1.pdf](pdf/04-sad-rev0.1.pdf) | [docs/SAD.md](docs/SAD.md) |
| **05 — Architecture Decision Records (ADR — ISO 42010 §6.10)** | [adr.html](adr.html) | [05-adr-rev0.1.pdf](pdf/05-adr-rev0.1.pdf) | [docs/ADR.md](docs/ADR.md) |
| **06 — Traceability Matrix (RTM)** | [rtm.html](rtm.html) | [06-rtm-rev0.4.pdf](pdf/06-rtm-rev0.4.pdf) | [docs/RTM.md](docs/RTM.md) |

## Rebuilding Everything (One Command)

Whenever you update [System_Process_Design_Worksheet.md](System_Process_Design_Worksheet.md) or [docs/SAD.md](docs/SAD.md):

```bash
python scripts/build_site.py
```

This runs:
1. `scripts/generate_specs.py` → extracts project content (excluding verbatim copyrighted ISO text) into `docs/BRS.md`, `docs/StRS.md`, `docs/SyRS.md`, and `docs/RTM.md`.
2. `scripts/build_site.py` → compiles `index.html`, `brs.html`, `strs.html`, `syrs.html`, `sad.html`, `rtm.html` with interactive sidebar TOC, instant search, dark mode, Mermaid diagrams, and A4 PDFs under `pdf/`.

## Deploying on GitHub Pages

1. Push this repository to GitHub.
2. Go to **Settings → Pages → Build and deployment**.
3. Set **Source** to **Deploy from a branch**, select branch **`main`** and folder **`/ (root)`**, then click **Save**.

> **Copyright Note:** `System_Process_Design_Worksheet.md` contains verbatim ISO/IEC/IEEE 15288:2023 text for internal exercise and must not be published publicly. The generator intentionally excludes verbatim ISO text from `docs/`, `*.html`, and `pdf/`. If this GitHub repository itself is public, keep `System_Process_Design_Worksheet.md` out of the public branch (e.g., via `.gitignore` or a private repo).

## Local Question Sheet, SAD/Design & To-Do Web Interface

Answer requirements & ISO 42010 SAD/Design questions and track open project to-dos in your browser:

```bash
python scripts/question_server.py
```

Then open `http://127.0.0.1:8080/` (answers auto-save to `question_answers.json` / `sad_design_answers.json` and sync to [Question_Sheet_Missing_Info.md](Question_Sheet_Missing_Info.md) & [Question_Sheet_SAD_Design.md](Question_Sheet_SAD_Design.md)). The full Docs Portal preview is available at `http://127.0.0.1:8080/portal/index.html`.
