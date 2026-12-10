# Requirements Traceability Matrix (RTM) & Open Items

> **Generated Document:** Automatically generated from `System_Process_Design_Worksheet.md` (`Rev 0.4` (`v0.4.0-sad-pdr`)) via `scripts/generate_specs.py`. Do not edit directly—update the master worksheet and re-run the generator.

| Field | Value |
| :--- | :--- |
| **Document ID** | `CFB-RTM-001` |
| **System of Interest (SoI)** | Configurable Force Bench (CFB) |
| **Organization** | BRAIN Robotics Lab, School of Information Science and Technology (IST), VISTEC |
| **Revision** | `Rev 0.4` (`v0.4.0-sad-pdr`) |
| **Baseline Status** | PDR Baseline Candidate (BRS, StRS, SyRS & ISO 42010 SAD Complete) |
| **Author(s)** | Dhamdhawach Horsuwan (PhD Student, Project Owner) |
| **Date** | 2026-12-11 |
| **ISO Alignment** | ISO/IEC/IEEE 15288:2023 §6.4.1–6.4.5 Bi-Directional Traceability |
| **Related Specs** | [Portal](../index.html) · [BRS](BRS.md) · [StRS](StRS.md) · [SyRS](SyRS.md) · [SAD](SAD.md) · [ADR](ADR.md) · [RTM](RTM.md) |

## Revision History

| Revision | Date | Author(s) | Baseline / Status | Summary of Changes |
| :--- | :--- | :--- | :--- | :--- |
| `Rev 0.1` | 2026-12-03 | Dhamdhawach Horsuwan | Working Draft | Initial ISO/IEC/IEEE 15288:2023 worksheet draft from System Introduction; established traceability scheme and `[INFO NEEDED]` placeholders; enabled linked BRS/StRS/SyRS generation. |
| `Rev 0.2` | 2026-12-05 | Dhamdhawach Horsuwan | Pre-PDR Draft | Integrated Round 1 stakeholder & engineering answers (`Q-01`–`Q-21`): governance (`Prof. Poramate Manoonpong`), `10,000 THB/set` budget target, 1-wk PDR / 1-mo build schedule, portable `2060` frame (`≤ 400×400×400 mm`, `M3`/`M5`), `150 mm` (`1 mm/rev`) linear & `±180°` rotary specs, `12 V` dual `TTL`/`RS-485` Dynamixel 2.0 bus (with `STM32` `TLV` magnetic SUT), `≥ 100 Hz` flexible load-cell architecture (`2` internal + `2` external channels), `30 W` PCB heater, `ESP32-S3` + `JST` + `EasyEDA`/`Onshape`/`JLCPCB` stack, and multi-persona host software (Python API, Python GUI, Zero-Install Web UI). |
| `Rev 0.3` | 2026-12-06 | Dhamdhawach Horsuwan | PDR Baseline Candidate | Integrated Round 2 clarifications (`Q-22`–`Q-27`) & thermal/AFE updates: confirmed `10,000 THB/set` budget, `20–40 °C` ambient operating range, Pizza's (MSE PhD student) `Ambient–120 °C` (`≤ 30 W`, `12 V`) PCB heater stage, `XT30` `12 V` (`5 A` nom.) inlet, `≤ 10 mm/s` linear speed, `2` onboard + `2` external load-cell amplifier channels of identical capability (`≥ HX711`-equivalent `10 Hz` minimum baseline, `≥ 100 Hz` target), `3× A4988` StepStick sockets + `3×` axis limit channels, `WebSerial` + `WebBLE` UI, and `≤ 24-hour` autonomous repetitive fatigue mode with onboard `microSD` logging. |
| `Rev 0.4` | 2026-12-11 | Dhamdhawach Horsuwan | PDR Baseline Candidate (SAD) | Integrated all 24 SAD & Design questionnaire inputs (`SAD-Q01`–`SAD-Q24`) per ISO/IEC/IEEE 42010:2022 & 15288:2023 (§6.4.4–6.4.5): formalized 6 stakeholder perspectives (`PERSP-01`–`06`), 6 concerns (`CONC-01`–`06`), 7 aspects (`ASP-01`–`07`), 6 viewpoints & views (`VP-01`–`06` / `VIEW-01`–`06`), 5 correspondence methods (`CM-01`–`05`), and 6 full Architecture Decision Records (`ADR-01`–`06`); generated `docs/SAD.md`, `sad.html`, and `pdf/04-sad-rev0.1.pdf`. |

---

## 1. End-to-End Bi-Directional Traceability

Every stakeholder requirement in [StRS](StRS.md) traces upstream to stakeholder needs / [BRS](BRS.md) and downstream through [SyRS](SyRS.md) to architecture entities and design elements.

| Stakeholder Req (`StRS`) | Traces Upstream (`STN` / `CON`) | System Reqs (`SyRS`) | Arch Entities | Design Elements |
| :--- | :--- | :--- | :--- | :--- |
| [`STR-01`](StRS.md#str-01) | [`STN-01`](StRS.md#stn-01), [`CON-02`](StRS.md#con-02) | [`SYS-FUNC-01`](SyRS.md#sys-func-01), [`SYS-FUNC-02`](SyRS.md#sys-func-02), [`SYS-PERF-01`](SyRS.md#sys-perf-01), [`SYS-PERF-02`](SyRS.md#sys-perf-02), [`SYS-INT-02`](SyRS.md#sys-int-02) | [`ARCH-ENT-02`](SyRS.md#arch-ent-02), [`ARCH-ENT-04`](SyRS.md#arch-ent-04), [`ARCH-ENT-07`](SyRS.md#arch-ent-07) | [`DES-ELM-04`](SyRS.md#des-elm-04), [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ELM-05`](SyRS.md#des-elm-05), [`DES-ELM-06`](SyRS.md#des-elm-06) |
| [`STR-02`](StRS.md#str-02) | [`STN-02`](StRS.md#stn-02), [`CON-03`](StRS.md#con-03) | [`SYS-FUNC-03`](SyRS.md#sys-func-03), [`SYS-PERF-03`](SyRS.md#sys-perf-03), [`SYS-PERF-04`](SyRS.md#sys-perf-04) | [`ARCH-ENT-03`](SyRS.md#arch-ent-03), [`ARCH-ENT-07`](SyRS.md#arch-ent-07), [`ARCH-ENT-01`](SyRS.md#arch-ent-01) | [`DES-ELM-02`](SyRS.md#des-elm-02), [`DES-ELM-06`](SyRS.md#des-elm-06), [`DES-ELM-04`](SyRS.md#des-elm-04) |
| [`STR-03`](StRS.md#str-03) | [`STN-05`](StRS.md#stn-05), [`SC-03`](StRS.md#sc-03) | [`SYS-FUNC-02`](SyRS.md#sys-func-02), [`SYS-FUNC-04`](SyRS.md#sys-func-04), [`SYS-PERF-05`](SyRS.md#sys-perf-05), [`SYS-QUAL-05`](SyRS.md#sys-qual-05) | [`ARCH-ENT-02`](SyRS.md#arch-ent-02), [`ARCH-ENT-07`](SyRS.md#arch-ent-07), [`ARCH-ENT-05`](SyRS.md#arch-ent-05), [`ARCH-ENT-04`](SyRS.md#arch-ent-04) | [`DES-ELM-04`](SyRS.md#des-elm-04), [`DES-ELM-06`](SyRS.md#des-elm-06), [`DES-ELM-03`](SyRS.md#des-elm-03), [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ELM-05`](SyRS.md#des-elm-05) |
| [`STR-04`](StRS.md#str-04) | [`STN-04`](StRS.md#stn-04), [`CON-01`](StRS.md#con-01), [`CON-07`](StRS.md#con-07) | [`SYS-PERF-04`](SyRS.md#sys-perf-04) | [`ARCH-ENT-01`](SyRS.md#arch-ent-01) | [`DES-ELM-04`](SyRS.md#des-elm-04) |
| [`STR-05`](StRS.md#str-05) | [`STN-03`](StRS.md#stn-03), [`CON-02`](StRS.md#con-02), [`CON-04`](StRS.md#con-04) | [`SYS-INT-01`](SyRS.md#sys-int-01), [`SYS-INT-02`](SyRS.md#sys-int-02), [`SYS-INT-03`](SyRS.md#sys-int-03), [`SYS-QUAL-05`](SyRS.md#sys-qual-05) | [`ARCH-ENT-04`](SyRS.md#arch-ent-04), [`ARCH-ENT-07`](SyRS.md#arch-ent-07), [`ARCH-ENT-06`](SyRS.md#arch-ent-06) | [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ELM-05`](SyRS.md#des-elm-05), [`DES-ELM-06`](SyRS.md#des-elm-06) |
| [`STR-06`](StRS.md#str-06) | [`STN-06`](StRS.md#stn-06), [`SC-05`](StRS.md#sc-05) | [`SYS-FUNC-01`](SyRS.md#sys-func-01), [`SYS-QUAL-01`](SyRS.md#sys-qual-01), [`SYS-QUAL-02`](SyRS.md#sys-qual-02) | [`ARCH-ENT-02`](SyRS.md#arch-ent-02), [`ARCH-ENT-04`](SyRS.md#arch-ent-04), [`ARCH-ENT-06`](SyRS.md#arch-ent-06) | [`DES-ELM-04`](SyRS.md#des-elm-04), [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ELM-05`](SyRS.md#des-elm-05) |
| [`STR-07`](StRS.md#str-07) | [`STN-06`](StRS.md#stn-06), [`SC-06`](StRS.md#sc-06), [`SC-07`](StRS.md#sc-07) | [`SYS-QUAL-01`](SyRS.md#sys-qual-01), [`SYS-QUAL-03`](SyRS.md#sys-qual-03), [`SYS-QUAL-04`](SyRS.md#sys-qual-04) | [`ARCH-ENT-06`](SyRS.md#arch-ent-06), [`ARCH-ENT-05`](SyRS.md#arch-ent-05) | [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ELM-03`](SyRS.md#des-elm-03) |
| [`STR-08`](StRS.md#str-08) | [`STN-07`](StRS.md#stn-07), [`SC-01`](StRS.md#sc-01)–[`SC-03`](StRS.md#sc-03), [`SC-07`](StRS.md#sc-07) | [`SYS-FUNC-02`](SyRS.md#sys-func-02), [`SYS-INT-01`](SyRS.md#sys-int-01), [`SYS-INT-04`](SyRS.md#sys-int-04), [`SYS-QUAL-05`](SyRS.md#sys-qual-05) | [`ARCH-ENT-02`](SyRS.md#arch-ent-02), [`ARCH-ENT-07`](SyRS.md#arch-ent-07), [`ARCH-ENT-04`](SyRS.md#arch-ent-04) | [`DES-ELM-04`](SyRS.md#des-elm-04), [`DES-ELM-06`](SyRS.md#des-elm-06), [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ELM-05`](SyRS.md#des-elm-05) |
| [`STR-09`](StRS.md#str-09) | [`STN-08`](StRS.md#stn-08) | _None (Constraint/Process)_ | _TBD_ | _TBD_ |
| [`STR-10`](StRS.md#str-10) | [`STK-04`](StRS.md#stk-04), [`CON-05`](StRS.md#con-05) | _None (Constraint/Process)_ | _TBD_ | _TBD_ |

---

## 2. Open `[INFO NEEDED]` Tracker (7 items remaining)

Fill these items in `System_Process_Design_Worksheet.md` and re-run `python scripts/generate_specs.py` to update all specifications automatically.

| # | Worksheet Section | Missing Information (`[INFO NEEDED]`) |
| :---: | :--- | :--- |
| 1 | 1) Assess each alternative solution class. | Finalize solution-class trade-off weights at PDR; provisional weights retained |
| 2 | 3) Feed back the analysed requirements to applicable stakeholders to validate that their needs and expectations have been adequately captured and expressed. | Conduct PDR walkthrough with Prof. Poramate, P'Harn, Pizza, Aon, and Lian to baseline StRS Rev 0.3 |
| 3 | 1) Obtain explicit agreement on the stakeholder requirements. | PDR Sign-off — Dhamdhawach Horsuwan (Project Owner) & Prof. Poramate Manoonpong (Lab PI) |
| 4 | 1) Obtain explicit agreement on the system requirements. | SyRS PDR approval sign-off by Dhamdhawach Horsuwan & Prof. Poramate Manoonpong |
| 5 | 2) Obtain agreement on the architecture definition. | PDR architecture sign-off by Dhamdhawach Horsuwan & Prof. Poramate Manoonpong |
| 6 | 3) Combine the analyses and assessments into an overall evaluation to select a preferred system design solution. | Record CDR evaluation results once EasyEDA schematics and Onshape CAD are completed |
| 7 | 1) Obtain agreement on the design. | CDR Approval Sign-off before JLCPCB fabrication order |