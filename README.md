# Configurable Force Bench (CFB)

**Organization:** BRAIN Robotics Lab, School of Information Science and Technology (IST), VISTEC  
**Current Revision:** `Rev 0.1` (`v0.1.0-draft`)

## Systems Engineering Workflow (Single Source of Truth)

This repository uses an **ISO/IEC/IEEE 15288:2023** master worksheet to automatically generate linked **ISO/IEC/IEEE 29148:2018** specifications and a **GitHub Pages** web documentation site:

| File | Role |
| :--- | :--- |
| [System_Process_Design_Worksheet.md](System_Process_Design_Worksheet.md) | Master ISO 15288:2023 process worksheet (**internal use only** — contains exact ISO text) |
| [scripts/generate_specs.py](scripts/generate_specs.py) | Zero-dependency Python generator producing publication-safe specs in `docs/` |
| [docs/index.md](docs/index.md) | Documentation Hub (GitHub Pages homepage) |
| [docs/BRS.md](docs/BRS.md) | Business Requirements Specification (`CFB-BRS-001`) |
| [docs/StRS.md](docs/StRS.md) | Stakeholder Requirements Specification (`CFB-StRS-001`) |
| [docs/SyRS.md](docs/SyRS.md) | System Requirements Specification (`CFB-SyRS-001`) |
| [docs/RTM.md](docs/RTM.md) | Bi-Directional Requirements Traceability Matrix & Open `[INFO NEEDED]` Tracker (`CFB-RTM-001`) |

## Regenerating Specifications

Whenever you update `System_Process_Design_Worksheet.md`:

```bash
python scripts/generate_specs.py
```

## Viewing the GitHub Pages Web Site

### On GitHub
1. Push this repository to GitHub.
2. Go to **Settings → Pages → Build and deployment**.
3. Set **Source** to **Deploy from a branch**, select branch **`main`** and folder **`/docs`**, then click **Save**.

> **Copyright Note:** `System_Process_Design_Worksheet.md` contains verbatim ISO/IEC/IEEE 15288:2023 text for internal exercise and must not be published publicly. The generator intentionally excludes verbatim ISO text from `docs/`. If this GitHub repository itself is public, consider keeping `System_Process_Design_Worksheet.md` in a private repo or `.gitignore` before pushing.

### Local Preview
```bash
python -m http.server 8000 --directory docs
```
Then open `http://localhost:8000` in your browser.
