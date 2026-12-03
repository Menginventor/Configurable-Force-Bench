# Requirements Traceability Matrix (RTM) & Open Items

> **Generated Document:** Automatically generated from `System_Process_Design_Worksheet.md` (`Rev 0.1` (`v0.1.0-draft`)) via `scripts/generate_specs.py`. Do not edit directly—update the master worksheet and re-run the generator.

| Field | Value |
| :--- | :--- |
| **Document ID** | `CFB-RTM-001` |
| **System of Interest (SoI)** | Configurable Force Bench (CFB) |
| **Organization** | BRAIN Robotics Lab, School of Information Science and Technology (IST), VISTEC |
| **Revision** | `Rev 0.1` (`v0.1.0-draft`) |
| **Baseline Status** | Working Draft (Pre-Baseline) |
| **Author(s)** | `[INFO NEEDED: Author name(s) and role(s)]` |
| **Date** | 2026-12-03 |
| **ISO Alignment** | ISO/IEC/IEEE 15288:2023 §6.4.1–6.4.5 Bi-Directional Traceability |
| **Related Specs** | [Portal](../index.html) · [BRS](BRS.md) · [StRS](StRS.md) · [SyRS](SyRS.md) · [RTM](RTM.md) |

## Revision History

| Revision | Date | Author(s) | Baseline / Status | Summary of Changes |
| :--- | :--- | :--- | :--- | :--- |
| `Rev 0.1` | 2026-12-03 | `[INFO NEEDED: Author]` | Working Draft | Initial ISO/IEC/IEEE 15288:2023 worksheet draft from System Introduction; established traceability scheme and `[INFO NEEDED]` placeholders; enabled linked BRS/StRS/SyRS generation. |

---

## 1. End-to-End Bi-Directional Traceability

Every stakeholder requirement in [StRS](StRS.md) traces upstream to stakeholder needs / [BRS](BRS.md) and downstream through [SyRS](SyRS.md) to architecture entities and design elements.

| Stakeholder Req (`StRS`) | Traces Upstream (`STN` / `CON`) | System Reqs (`SyRS`) | Arch Entities | Design Elements |
| :--- | :--- | :--- | :--- | :--- |
| [`STR-01`](StRS.md#str-01) | [`STN-01`](StRS.md#stn-01) | [`SYS-FUNC-01`](SyRS.md#sys-func-01), [`SYS-FUNC-02`](SyRS.md#sys-func-02), [`SYS-PERF-01`](SyRS.md#sys-perf-01), [`SYS-PERF-02`](SyRS.md#sys-perf-02) | [`ARCH-ENT-02`](SyRS.md#arch-ent-02), [`ARCH-ENT-04`](SyRS.md#arch-ent-04), [`ARCH-ENT-07`](SyRS.md#arch-ent-07) | [`DES-ELM-04`](SyRS.md#des-elm-04), [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ELM-05`](SyRS.md#des-elm-05), [`DES-ELM-06`](SyRS.md#des-elm-06) |
| [`STR-02`](StRS.md#str-02) | [`STN-02`](StRS.md#stn-02), [`CON-03`](StRS.md#con-03) | [`SYS-FUNC-03`](SyRS.md#sys-func-03), [`SYS-PERF-03`](SyRS.md#sys-perf-03), [`SYS-PERF-04`](SyRS.md#sys-perf-04) | [`ARCH-ENT-03`](SyRS.md#arch-ent-03), [`ARCH-ENT-07`](SyRS.md#arch-ent-07), [`ARCH-ENT-01`](SyRS.md#arch-ent-01) | [`DES-ELM-02`](SyRS.md#des-elm-02), [`DES-ELM-06`](SyRS.md#des-elm-06), [`DES-ELM-04`](SyRS.md#des-elm-04) |
| [`STR-03`](StRS.md#str-03) | [`STN-05`](StRS.md#stn-05), [`SC-03`](StRS.md#sc-03) | [`SYS-FUNC-02`](SyRS.md#sys-func-02), [`SYS-FUNC-04`](SyRS.md#sys-func-04), [`SYS-PERF-05`](SyRS.md#sys-perf-05) | [`ARCH-ENT-02`](SyRS.md#arch-ent-02), [`ARCH-ENT-07`](SyRS.md#arch-ent-07), [`ARCH-ENT-05`](SyRS.md#arch-ent-05) | [`DES-ELM-04`](SyRS.md#des-elm-04), [`DES-ELM-06`](SyRS.md#des-elm-06), [`DES-ELM-03`](SyRS.md#des-elm-03) |
| [`STR-04`](StRS.md#str-04) | [`STN-04`](StRS.md#stn-04), [`CON-01`](StRS.md#con-01) | [`SYS-PERF-04`](SyRS.md#sys-perf-04) | [`ARCH-ENT-01`](SyRS.md#arch-ent-01) | [`DES-ELM-04`](SyRS.md#des-elm-04) |
| [`STR-05`](StRS.md#str-05) | [`STN-03`](StRS.md#stn-03), [`CON-02`](StRS.md#con-02), [`CON-04`](StRS.md#con-04) | [`SYS-INT-01`](SyRS.md#sys-int-01), [`SYS-INT-02`](SyRS.md#sys-int-02), [`SYS-INT-03`](SyRS.md#sys-int-03), [`SYS-QUAL-05`](SyRS.md#sys-qual-05) | [`ARCH-ENT-04`](SyRS.md#arch-ent-04), [`ARCH-ENT-07`](SyRS.md#arch-ent-07) | [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ELM-05`](SyRS.md#des-elm-05), [`DES-ELM-06`](SyRS.md#des-elm-06) |
| [`STR-06`](StRS.md#str-06) | [`STN-06`](StRS.md#stn-06), [`SC-05`](StRS.md#sc-05) | [`SYS-QUAL-01`](SyRS.md#sys-qual-01), [`SYS-QUAL-02`](SyRS.md#sys-qual-02) | [`ARCH-ENT-06`](SyRS.md#arch-ent-06), [`ARCH-ENT-04`](SyRS.md#arch-ent-04) | [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ELM-05`](SyRS.md#des-elm-05) |
| [`STR-07`](StRS.md#str-07) | [`STN-06`](StRS.md#stn-06), [`SC-06`](StRS.md#sc-06), [`SC-07`](StRS.md#sc-07) | [`SYS-QUAL-01`](SyRS.md#sys-qual-01), [`SYS-QUAL-03`](SyRS.md#sys-qual-03), [`SYS-QUAL-04`](SyRS.md#sys-qual-04) | [`ARCH-ENT-06`](SyRS.md#arch-ent-06), [`ARCH-ENT-05`](SyRS.md#arch-ent-05) | [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ELM-03`](SyRS.md#des-elm-03) |
| [`STR-08`](StRS.md#str-08) | [`STN-07`](StRS.md#stn-07), [`SC-01`](StRS.md#sc-01)–[`SC-03`](StRS.md#sc-03) | [`SYS-FUNC-02`](SyRS.md#sys-func-02), [`SYS-INT-01`](SyRS.md#sys-int-01), [`SYS-INT-04`](SyRS.md#sys-int-04) | [`ARCH-ENT-02`](SyRS.md#arch-ent-02), [`ARCH-ENT-07`](SyRS.md#arch-ent-07), [`ARCH-ENT-04`](SyRS.md#arch-ent-04) | [`DES-ELM-04`](SyRS.md#des-elm-04), [`DES-ELM-06`](SyRS.md#des-elm-06), [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ELM-05`](SyRS.md#des-elm-05) |
| [`STR-09`](StRS.md#str-09) | [`STN-08`](StRS.md#stn-08) | _None (Constraint/Process)_ | _TBD_ | _TBD_ |
| [`STR-10`](StRS.md#str-10) | [`STK-04`](StRS.md#stk-04), [`CON-05`](StRS.md#con-05) | _None (Constraint/Process)_ | _TBD_ | _TBD_ |

---

## 2. Open `[INFO NEEDED]` Tracker (89 items remaining)

Fill these items in `System_Process_Design_Worksheet.md` and re-run `python scripts/generate_specs.py` to update all specifications automatically.

| # | Worksheet Section | Missing Information (`[INFO NEEDED]`) |
| :---: | :--- | :--- |
| 1 | System Process Design Worksheet | Author name(s) and role(s) |
| 2 | Revision History | Author |
| 3 | 1) Review changes to the organization strategy and concept of operations to identify potential problems and opportunities with respect to desired organization mission(s), vision, goals, and objectives. | Confirm official lab mission statement or grant/project strategic goals |
| 4 | 2) Define the business or mission analysis strategy. | Who approves the business analysis and budget? e.g., Lab PI / Advisor |
| 5 | 3) Identify and plan for the necessary enabling systems or services needed to support business or mission analysis. | e.g., VISTEC procurement portal, lab Notion/Google Drive, vendor catalogs |
| 6 | 4) Obtain or acquire access to the enabling systems or services to be used. | Confirm access to lab budget/procurement records and stakeholder scheduling |
| 7 | 1) Analyse the problems and opportunities in the context of relevant trade-space factors. | Target budget cap in THB/USD and target completion date/semester |
| 8 | 2) Define the mission, business, or operational problem or opportunity to be addressed by a solution. | target metric, e.g., < 15 min fixture swap |
| 9 | 2) Define the mission, business, or operational problem or opportunity to be addressed by a solution. | e.g., > 99% run completion without connection drop |
| 10 | 2) Define the mission, business, or operational problem or opportunity to be addressed by a solution. | budget target |
| 11 | 2) Define the mission, business, or operational problem or opportunity to be addressed by a solution. | timeframe, e.g., 6 months |
| 12 | 3) Prioritise the potential problem or opportunity against other business needs. | How does this rank against other lab equipment/research priorities in terms of funding and engineering hours? |
| 13 | 1) Define preliminary operational concepts and other life cycle concepts. | e.g., JLCPCB/PCBWay |
| 14 | 1) Assess each alternative solution class. | Confirm weights & refine scores |
| 15 | 3) Provide key artefacts that have been selected for baselines. | Define Git tag/baseline naming convention, e.g., v0.1-BMA-Baseline |
| 16 | 1) Identify the stakeholders who have an interest in the solution throughout its life cycle. | Name |
| 17 | 1) Identify the stakeholders who have an interest in the solution throughout its life cycle. | Engineer/Student name(s) |
| 18 | 3) Identify and plan for the necessary enabling systems or services needed to support stakeholder needs and requirements definition. | Any additional tools, e.g., Google Forms for user survey, spreadsheets for RTM |
| 19 | 4) Obtain or acquire access to the enabling systems or services to be used. | Confirm stakeholder access to review drafts |
| 20 | 2) Define the context of use and a set of scenarios (or use cases) to identify all required capabilities that correspond to anticipated operational concepts and other life cycle concepts. | typical test duration, e.g., 1–8 hours |
| 21 | 3) Characterize the operational environment and the intended users. | confirm magnetic shielding/clearance needs for 3-axis magnetic sensors |
| 22 | 4) Identify interactions between users and the system and the factors affecting the interactions. | preferred host software interface — Python library, GUI, ROS2, MATLAB? |
| 23 | 5) Identify all interface boundaries across which the SoI interacts with external systems. | Does the CFB PCB read the 3-axis magnetic sensor directly, or does the SUT connect separately to the host PC? |
| 24 | 6) Identify the constraints on a system solution. | Specify exact Dynamixel model(s) and protocol — TTL vs. RS-485, Protocol 1.0 vs. 2.0, voltage 12V vs. 24V |
| 25 | 6) Identify the constraints on a system solution. | Specify load cell capacity/model(s) currently used |
| 26 | 6) Identify the constraints on a system solution. | Maximum total BOM + PCB fabrication budget |
| 27 | 6) Identify the constraints on a system solution. | Target delivery date / milestone dates |
| 28 | 6) Identify the constraints on a system solution. | Maximum bench dimensions / weight |
| 29 | 2) Define stakeholder requirements, consistent with life cycle concepts, scenarios, interactions, constraints, critical quality characteristics, and SoS considerations. | force range, e.g., 0–50 N |
| 30 | 2) Define stakeholder requirements, consistent with life cycle concepts, scenarios, interactions, constraints, critical quality characteristics, and SoS considerations. | e.g., ±0.5% FS |
| 31 | 2) Define stakeholder requirements, consistent with life cycle concepts, scenarios, interactions, constraints, critical quality characteristics, and SoS considerations. | temp range, e.g., Ambient–150 °C |
| 32 | 2) Define stakeholder requirements, consistent with life cycle concepts, scenarios, interactions, constraints, critical quality characteristics, and SoS considerations. | ±X °C |
| 33 | 2) Define stakeholder requirements, consistent with life cycle concepts, scenarios, interactions, constraints, critical quality characteristics, and SoS considerations. | e.g., 15 minutes |
| 34 | 2) Define stakeholder requirements, consistent with life cycle concepts, scenarios, interactions, constraints, critical quality characteristics, and SoS considerations. | budget limit |
| 35 | 2) Define critical performance measures and quality characteristics that enable the assessment of technical achievement. | e.g., < 1% FS |
| 36 | 2) Define critical performance measures and quality characteristics that enable the assessment of technical achievement. | e.g., ≥ 99% over N cycles |
| 37 | 2) Define critical performance measures and quality characteristics that enable the assessment of technical achievement. | e.g., ≤ 15 min |
| 38 | 2) Define critical performance measures and quality characteristics that enable the assessment of technical achievement. | e.g., ≤ 30 min |
| 39 | 3) Feed back the analysed requirements to applicable stakeholders to validate that their needs and expectations have been adequately captured and expressed. | Schedule review meeting with P'Harn, Meng, Gem, Pizza, Aon, and Lab PI to confirm quantitative targets in STR-01 through STR-10 |
| 40 | 1) Obtain explicit agreement on the stakeholder requirements. | Sign-off table — Stakeholder Name, Role, Date, Status (Pending/Approved) |
| 41 | 1) Define the functional boundary of the system in terms of the behaviour and properties to be provided. | internal vs external PSU |
| 42 | 2) Define necessary implementation constraints. | TTL 5V half-duplex or RS-485, baud rate |
| 43 | 2) Define necessary implementation constraints. | profile size, e.g., 2020 or 3030 |
| 44 | 4) Define system requirements and rationale. | e.g., ≥ 100 mm |
| 45 | 4) Define system requirements and rationale. | e.g., ±0.05 mm |
| 46 | 4) Define system requirements and rationale. | mm/s |
| 47 | 4) Define system requirements and rationale. | e.g., 0–360° or ±180° |
| 48 | 4) Define system requirements and rationale. | e.g., ±0.2° |
| 49 | 4) Define system requirements and rationale. | e.g., 80 Hz or 500 Hz |
| 50 | 4) Define system requirements and rationale. | e.g., 0.01 N |
| 51 | 4) Define system requirements and rationale. | e.g., ±0.5% FS |
| 52 | 4) Define system requirements and rationale. | e.g., 50 N |
| 53 | 4) Define system requirements and rationale. | e.g., 0.1 mm |
| 54 | 4) Define system requirements and rationale. | e.g., 150 °C |
| 55 | 4) Define system requirements and rationale. | e.g., 1.0 °C |
| 56 | 4) Define system requirements and rationale. | TTL/RS-485 |
| 57 | 4) Define system requirements and rationale. | e.g., 3.3V/5V I2C/SPI + digital trigger |
| 58 | 4) Define system requirements and rationale. | e.g., 110% of configured load cell limit |
| 59 | 4) Define system requirements and rationale. | e.g., 8-hour |
| 60 | 2) Define critical performance measures that enable the assessment of technical achievement. | e.g., ≤ 0.005 N |
| 61 | 2) Define critical performance measures that enable the assessment of technical achievement. | measure current |
| 62 | 2) Define critical performance measures that enable the assessment of technical achievement. | e.g., ≤ 5 ms |
| 63 | 2) Define critical performance measures that enable the assessment of technical achievement. | e.g., ≥ 500 N/mm |
| 64 | 2) Define critical performance measures that enable the assessment of technical achievement. | e.g., ±1.0 °C |
| 65 | 3) Feed back the analysed requirements to applicable stakeholders for review. | Conduct technical review with Lab PI and key users (P'Harn, Pizza) once quantitative values are filled |
| 66 | 1) Obtain explicit agreement on the system requirements. | Technical Lead & Lab PI approval sign-off |
| 67 | 1) Identify key milestones and decisions to be informed by the system architecture effort. | Target Date |
| 68 | 4) Identify and plan for the necessary enabling systems or services needed to support system architecture definition efforts. | Confirm lab's preferred ECAD and MCAD tools |
| 69 | 5) Obtain or acquire access to the enabling systems or services to be used in the system architecture definition efforts. | Confirm tool licenses/installations |
| 70 | 7) Relate the architecture to other architectures and to relevant affected entities to help ensure consistency. | e.g., Python Dynamixel SDK, ROS2 |
| 71 | 5) Combine the analyses and assessments into an overall evaluation to select a preferred system architecture solution. | Review & confirm preferred candidate |
| 72 | 8) Capture and communicate evaluation results. | Confirm whether team prefers ARCH-CAND-01 (1 PCB) or ARCH-CAND-02 (Mainboard + Modular Daughterboards) |
| 73 | 5) Coordinate use of elaborated architecture by intended users. | Share elaborated block diagram & mounting/connector interfaces with electrical, mechanical, and software contributors |
| 74 | 2) Obtain agreement on the architecture definition. | PDR sign-off by Technical Lead and Lab PI |
| 75 | 2) Determine technologies required for each system element comprising the system. | Confirm specific part selections |
| 76 | 2) Determine technologies required for each system element comprising the system. | e.g., STM32F4/G4, ESP32-S3, RP2040, or Teensy-class MCU + USB-C |
| 77 | 5) Identify and plan for the necessary enabling systems or services needed to support design definition efforts. | KiCad / Altium / EasyEDA |
| 78 | 5) Identify and plan for the necessary enabling systems or services needed to support design definition efforts. | SolidWorks / Fusion 360 |
| 79 | 5) Identify and plan for the necessary enabling systems or services needed to support design definition efforts. | JLCPCB / PCBWay |
| 80 | 6) Obtain or acquire access to the enabling systems or services to be used in the design definition efforts. | Confirm software versions, fab accounts, and lab test equipment availability |
| 81 | 3) Transform architectural characteristics into design characteristics. | e.g., 500 ms |
| 82 | 5) Examine design alternatives. | Finalize selections |
| 83 | 5) Examine design alternatives. | Watts |
| 84 | 6) Refine or define the interfaces between the system elements and with external entities. | 12V or 24V, max A, baud |
| 85 | 6) Refine or define the interfaces between the system elements and with external entities. | 24V DC, max A |
| 86 | 6) Refine or define the interfaces between the system elements and with external entities. | M4/M5 bolt grid |
| 87 | 3) Combine the analyses and assessments into an overall evaluation to select a preferred system design solution. | Record actual CDR evaluation results once schematics/CAD are drafted |
| 88 | 1) Obtain agreement on the design. | CDR Approval Sign-off before PCB fabrication order |
| 89 | 3) Record key design decisions and the rationale. | Record final MCU, ADC, heater voltage, and connector family choices |