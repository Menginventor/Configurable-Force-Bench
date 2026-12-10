# Configurable Force Bench — SAD & Design Definition Questionnaire (ISO 42010:2022 & ISO 15288:2023)

| Field | Value |
| :--- | :--- |
| **Target Documents** | `docs/SAD.md` (`CFB-SAD-001`), `sad.html`, `pdf/04-sad-rev0.1.pdf`, and [System_Process_Design_Worksheet.md](System_Process_Design_Worksheet.md) (§6.4.4 & §6.4.5) |
| **Standards Alignment** | ISO/IEC/IEEE 42010:2022 (Clauses 6 & 8 — Architecture Description, Viewpoints, Model Kinds, Correspondences, ADRs) · ISO/IEC/IEEE 15288:2023 (§6.4.4 System Architecture Definition & §6.4.5 Design Definition) |
| **How to Use** | Answer via the local web interface (`http://127.0.0.1:8080/` → **SAD & Design** tab) or fill in the **Answer:** fields directly. Answers save to `sad_design_answers.json` and sync here automatically. |

---

## Part 1: AD Identification, Governance & Preparation (42010 §6.1 · 15288 §6.4.4a)
*Suggested Respondent: System Architect / Lab PI*

### SAD-Q01 — Entity of Interest (EoI), Environment & Intended Purpose
*Unlocks: ISO 42010 §6.1 (AD Identification & Overview)*
- Confirm the exact Entity of Interest (EoI) name and scope boundary (e.g., `Configurable Force Bench (CFB)` including frame, 3-DOF stages, load cell AFE, optional thermal module, custom PCB, firmware, and host software; excluding lab AC mains, Host PC OS, and user-specific test specimens).
- What is the primary intended purpose of this SAD? (e.g., guide PCB/MCAD/firmware implementation, serve as PDR baseline for Lab PI sign-off, and document standardized fixture/electrical expansion interfaces for future VISTEC researchers).

**Answer:**
- Entity of Interest & Scope: Configurable Force Bench (CFB): portable 2060 aluminum frame (<=400x400x400 mm), 2x linear (150 mm, 1 mm/rev, <=10 mm/s) + 1x rotary (+/-180 deg) stages, 3x axis limit switches, 2 onboard + 2 external identical-capability load-cell AFEs, modular Ambient-120 C (<=30 W) PCB heating stage, ESP32-S3 Controller PCB (XT30 12V inlet, dual TTL/RS-485, 3x A4988 sockets, microSD, E-Stop), JST harnesses, firmware, and multi-persona host suite. Excludes: external 12V 5A DC adapter/SMPSU, Host PC/browser OS, test specimens/SUTs, and user-specific 3D-printed fixtures.
- Expected Environment Summary: Indoor research lab benchtop (BRAIN Robotics Lab, IST, VISTEC), 20-40 C ambient, non-condensing; external 12V DC 5A PSU on 220 VAC 50 Hz mains; supports up to 24-hour unattended thermal-cycled adhesive tests.
- Intended Purpose of SAD: Guide EasyEDA PCB, Onshape MCAD, ESP32-S3 firmware, and Python/Web UI implementation; serve as Week-1 PDR baseline for Prof. Poramate Manoonpong sign-off; document standardized M3/M5 fixture and electrical/Dynamixel expansion interfaces for VISTEC researchers.

### SAD-Q02 — Architecture Milestones, Governance & Approving Authority
*Unlocks: ISO 42010 §6.1 · ISO 15288 §6.4.4a(1–3)*
- Who are the Architect(s), Reviewer(s), and Approving Authority for the SAD?
- What key milestones/decisions must the SAD inform (e.g., PDR date, PCB architecture freeze, CDR date)?
- What change-control rule applies after PDR baseline (e.g., GitHub PR + Lab PI review + revision bump)?

**Answer:**
- Architect(s) / Reviewer(s) / Approver: Architect & Developer: Dhamdhawach Horsuwan (PhD student, Project Owner) | Approving Authority: Prof. Poramate Manoonpong (Lab PI) | Reviewers: P'Harn, Pizza, Aon, Lian
- Key Milestones (PDR / CDR): PDR (Architecture Freeze): 1 week (~2026-12-12) | CDR (EasyEDA/Onshape Freeze & JLCPCB Order): +1 week (~2026-12-19) | Working Bench: 1 month (~2027-01-05) | Multi-project Adoption: within 6 months
- Governance & Change Control: Stakeholder feedback reviews with Prof. Poramate Manoonpong and researchers; interface/architecture changes update System_Process_Design_Worksheet.md, bump revision, and regenerate docs via scripts/build_site.py.

### SAD-Q03 — Architecture Strategy & Enabling Systems
*Unlocks: ISO 15288 §6.4.4a(2, 4–5)*
- What architecting approach will you use? (e.g., Model-assisted document-centric using Mermaid/SysML diagrams in Markdown + KiCad/CAD verification).
- Which enabling tools/repositories are required and confirmed accessible?

**Answer:** Model-assisted document-centric architecting per ISO/IEC/IEEE 42010:2022 & 15288:2023 using Mermaid diagrams + structured Markdown tables in GitHub, verified against EasyEDA (ECAD), Onshape (MCAD), JLCPCB DFM rules, and lab test equipment (oscilloscope, multimeter, calibration weights).

---

## Part 2: Stakeholders, Perspectives, Concerns & Aspects (42010 §6.2–6.5)
*Suggested Respondent: System Architect / Lead Engineer*

### SAD-Q04 — Fundamental Architecture Stakeholders & Known Limitations
*Unlocks: ISO 42010 §6.2 (Stakeholders, Impacts, Resource Limitations, Non-Conformances)*
- Confirm which stakeholders have fundamental concerns for the architecture (e.g., `STK-01` Sensor Calibration Users, `STK-02` Adhesive/Thermal User Pizza, `STK-03` Upcoming Soft Robotics Users, `STK-04` Lab PI/Owner, `STK-05` Hardware/FW/SW Developers & Maintainers, `STK-06` Lab Safety).
- Are there any known resource limitations, schedule constraints, or intentional ISO 42010 non-conformances (with rationale) to record?

**Answer:**
- Fundamental Stakeholders: STK-01 Sensor Calibration (P'Harn, Meng, Gem), STK-02 Adhesive/Thermal Testing (Pizza, VISTEC MSE), STK-03 Upcoming Users (Aon, Lian, Soft Robotics), STK-04 System Owner/PI (Prof. Poramate Manoonpong), STK-05 Developer/Maintainer (Dhamdhawach Horsuwan), STK-06 VISTEC Lab Safety, STK-07 Suppliers (JLCPCB, COTS vendors).
- Impacts on Current & Future Stakeholders: Eliminates loose jumper/UTD2 downtime for STK-01..03; adds zero-install WebSerial/WebBLE + 24h autonomous microSD logging for Pizza; provides Python API (Aon) & Python GUI (Lian); standardizes M3/M5 fixtures & Dynamixel 2.0 SUT bus for future projects.
- Known Resource Limitations / Non-Conformances: Budget cap: 10,000 THB per set; single primary developer (Dhamdhawach Horsuwan); compressed 1-week PDR / 1-week CDR / 1-month build timeline. No intentional ISO 42010 Clause 6 non-conformances (confirm if any).

### SAD-Q05 — Stakeholder Perspectives
*Unlocks: ISO 42010 §6.3 (Stakeholder Perspectives)*
- Which stakeholder perspectives should organize our SAD? (Recommended set: `Operational / User`, `Logical / Functional`, `Electrical & Signal Integrity`, `Mechanical & Thermal`, `Safety & Assurance`, `Development & Maintainability`).
- Confirm or edit the perspective-to-stakeholder mapping.

**Answer:** Confirmed 6 stakeholder perspectives: (1) Operational / User (STK-01, STK-02, STK-03), (2) Logical / Functional (STK-01..05), (3) Electrical & Signal Integrity (STK-05), (4) Mechanical & Thermal (STK-01, STK-02, STK-05), (5) Safety & Assurance (STK-04, STK-06), (6) Development & Maintainability (STK-04, STK-05, STK-07).

### SAD-Q06 — Fundamental Architecture Concerns
*Unlocks: ISO 42010 §6.4 (Concerns)*
- Rank or confirm the top architectural concerns (expressed as questions per 42010 §6.4 Note 3):
  1. *Reliability & Integration:* How do we eliminate loose jumpers, breakout boards, and the external UTD2 dongle?
  2. *Signal Integrity:* How do we prevent motor/heater PWM switching noise from corrupting microvolt load-cell and magnetic SUT readings?
  3. *Modularity & Reconfigurability:* How can researchers swap fixtures, load cells, and the optional thermal stage without rewiring or PCB redesign?
  4. *Safety & Fault Tolerance:* How are E-Stop, over-travel, over-force, and thermal runaway guaranteed independent of software crashes?
  5. *Synchronization & Usability:* How are 3-DOF motion, force, temperature, and SUT data synchronized over a single host interface?
  6. *Affordability & Maintainability:* How do we keep BOM cost low and maintainable by graduating/incoming students?
- Any additional concerns to add (e.g., magnetic/EMI shielding near 3-axis magnetic sensors, portability)?

**Answer:**
Confirmed top concerns (ranked):
1. Reliability & Integration: Eliminate loose jumpers, breakout boards, and external UTD2 dongle via integrated ESP32-S3 PCB with dual TTL/RS-485 & JST connectors.
2. Modularity & Actuator/Sensor Flexibility: Support both 12V Dynamixel (TTL/RS-485) and 3x A4988 steppers, 2 onboard + 2 external identical-capability load-cell AFEs, and plug-in 30W PCB heater.
3. Long-Duration Autonomy & Multi-Persona Usability: Survive <=24h repetitive thermal fatigue tests via onboard microSD CSV logging; support Python API (Aon), Python GUI (Lian), and Zero-Install WebSerial/WebBLE (Pizza).
4. Safety & Fault Tolerance: Hardware-cut E-Stop (<=100 ms), 3x NC axis limits & 100% overload halt (<=50 ms), and hardware+firmware thermal cutoff (>125-150 C).
5. Signal Integrity: Isolate 2 onboard load-cell AFEs from stepper/RS-485/heater switching noise and allow remote AFE placement via 2 external channels.
6. Affordability & Portability: Stay <=10,000 THB/set and <=400x400x400 mm portable 2060 cube.

### SAD-Q07 — Architecture Aspects
*Unlocks: ISO 42010 §6.5 (Aspects)*
- Which aspects of the CFB should be explicitly modelled to refine the concerns above? (Recommended: `Structural`, `Functional`, `Behavioural / State & Timing`, `Connectivity / Interface`, `Power & Safety`, `Thermal & Physical Spatial`, `Informational / Data`).

**Answer:** Confirmed aspects: Structural, Functional, Behavioural (State & Timing), Connectivity / Interface, Power & Safety, Thermal & Physical Spatial (2060 cube + 120 C isolation), and Informational / Data (microSD CSV + WebSerial/WebBLE/USB-CDC).

---

## Part 3: Architecture Conceptualization & Evaluation (15288 §6.4.4b–c)
*Suggested Respondent: System Architect / Hardware Engineer*

### SAD-Q08 — Architecture Objectives & Critical Success Criteria
*Unlocks: ISO 15288 §6.4.4b(1–2)*
- What measurable criteria define a successful CFB architecture? (e.g., zero external UTD2, single USB host cable, hardware-cut E-Stop ≤ 100 ms, load-cell noise floor ≤ target, modular thermal plug-in without core PCB changes).

**Answer:** Critical success criteria: (1) Zero external UTD2 (native dual TTL/RS-485 Dynamixel 2.0 on PCB), (2) Hybrid 2 onboard + 2 external uniform load-cell AFEs (>=HX711 10 Hz baseline, >=100 Hz target), (3) Dual actuator support (12V Dynamixel + 3x A4988 steppers + 3x NC limits), (4) <=24h autonomous repetitive test endurance with microSD CSV logging, (5) Hardware E-Stop <=100 ms & overload/limit halt <=50 ms, (6) <=10,000 THB/set & <=400x400x400 mm portable envelope.

### SAD-Q09 — Candidate Architectures & Trade-Off Evaluation
*Unlocks: ISO 15288 §6.4.4b(3–6), §6.4.4c(1–5)*
- Compare our candidate architectures (or add your own):
  - `ARCH-CAND-01`: Single All-in-One Controller PCB + Host PC
  - `ARCH-CAND-02`: Core Mainboard PCB + Remote Load-Cell AFE Daughterboard + Optional Plug-In Thermal Module + Host PC
  - `ARCH-CAND-03`: Embedded SBC (e.g., Raspberry Pi) + Custom HAT
- Which candidate is selected, what evaluation criteria/weights did you use, and why were the alternatives rejected?

**Answer:**
- Selected Architecture Candidate: ARCH-HYB-01 (Hybrid: CFB-MAIN-v1 ESP32-S3 Core Mainboard with 2 onboard AFEs + CFB-AFE-v1 2 external identical-capability AFE modules + optional 30W PCB heater module)
- Evaluation Criteria & Weights: Provisional weights from BRS/SAD: Signal Integrity 25%, Modularity & Maintainability 25%, Development Simplicity 20%, Deterministic Safety/Reliability 20%, Cost (<=10k THB) 10%. [CONFIRM weights]
- Rationale & Rejected Alternatives: Selected ARCH-HYB-01 over ARCH-CAND-01 (all-in-one lacks close-to-sensor remote AFE option), ARCH-CAND-02 (pure remote adds wiring even for simple single-cell tests), and ARCH-CAND-03 (SBC+HAT adds OS complexity, cost, and non-RT safety risk).

### SAD-Q10 — Alignment with Related Architectures & Lab Ecosystem
*Unlocks: ISO 15288 §6.4.4b(7), §6.4.4d(3)*
- What external/related architectures must this SAD stay consistent with? (e.g., Dynamixel Protocol 2.0/1.0 bus architecture, lab Python/ROS2 software stack, aluminum 2020/3030 mechanical fixture standard, VISTEC lab electrical safety rules).

**Answer:** Aligned with: Dynamixel Protocol 2.0/1.0 (TTL & RS-485, shared with both servos and STM32-based TLV 3-axis magnetic SUT), A4988 StepStick pinout, standard 2060 aluminum extrusion & M3/M5 3D-printed fixture ecosystem, WebSerial/WebBLE browser APIs, and BRAIN Robotics Lab Python workflows.

---

## Part 4: Viewpoints, Model Kinds, ADLs & Legends (42010 §6.6, §7–8)
*Suggested Respondent: System Architect*

### SAD-Q11 — Selected Architecture Viewpoints (ISO 42010 §8.1)
*Unlocks: ISO 42010 §6.6, §8.1 · ISO 15288 §6.4.4d(1)*
- Which viewpoints should be formally specified and included in `CFB-SAD-001`? (Recommended 6-viewpoint set covering 100% of perspectives/concerns):
  1. `VP-01` **Context & Boundary Viewpoint** (External entities, flows, physical/electrical boundaries)
  2. `VP-02` **Functional & Behavioural Viewpoint** (Modes/state machine, control/safety loops, data acquisition sequence)
  3. `VP-03` **Logical & Subsystem Decomposition Viewpoint** (Architectural entities, requirement allocation)
  4. `VP-04` **Electrical, Power & Safety Interlock Viewpoint** (Power tree, ground partitioning, E-Stop/thermal cutoff hardware chain)
  5. `VP-05` **Physical, Mechanical & Thermal Spatial Viewpoint** (Frame layout, fixture datum, thermal isolation, magnetic clearance)
  6. `VP-06` **Interface & Data Protocol Viewpoint** (Connectors, buses, USB framing, SUT sync, CSV/HDF5 schema)
- Confirm, remove, or add viewpoints:

**Answer:**
- VP-01: Context & Boundary Viewpoint
- VP-02: Functional & Behavioural Viewpoint (including <=24h autonomous repetitive state machine)
- VP-03: Logical & Subsystem Decomposition Viewpoint (ARCH-ENT-01..07 + SyRS allocation)
- VP-04: Electrical, Power & Safety Interlock Viewpoint (XT30 12V 5A tree, E-Stop, thermal cutoff, GND split)
- VP-05: Physical, Mechanical & Thermal Spatial Viewpoint (2060 400mm cube, M3/M5 datum, 120 C standoffs)
- VP-06: Interface & Data Protocol Viewpoint (USB-C/WebSerial, WebBLE, Dynamixel 2.0, A4988, JST, microSD CSV)

### SAD-Q12 — Architecture Description Framework (ADF), Languages (ADLs) & Model Kinds
*Unlocks: ISO 42010 §7, §8.2, §6.10.2*
- What Architecture Description Language(s) / notations will govern our model kinds? (e.g., `Mermaid Block/Flowchart/State/Sequence diagrams` + `Structured Markdown Tables` for ICDs/Allocation/Correspondences + `KiCad/MCAD` reference views).
- Confirm whether a lightweight tailored ADF (42010-native multi-viewpoint + 15288 allocation) is preferred over heavyweight DoDAF/UAF.

**Answer:**
- Selected ADLs & Model Kinds: Mermaid (Flowchart/Block, State Machine, Sequence diagrams) + Structured Markdown Tables (Requirement Allocation, ICDs, Correspondences, ADRs) + EasyEDA schematics & Onshape CAD reference views.
- ADF Choice & Rationale: Lightweight tailored ISO/IEC/IEEE 42010:2022 + 15288:2023 ADF (6 viewpoints + correspondence methods) — avoids heavyweight DoDAF/UAF overhead while maintaining full Clause 6 & 8 conformance for a 1-month lab build.

### SAD-Q13 — View Methods & Legends
*Unlocks: ISO 42010 §6.8, §8.1–8.3*
- Confirm view methods to document for each viewpoint:
  - *Construction:* Derived from `SyRS` requirements & lab hardware inventory.
  - *Interpretive:* Explicit symbology legends (solid arrow = power/hardwired safety, dashed = optional modular link, bold box = hardware safety barrier).
  - *Analysis:* Requirement allocation coverage check, single-point-of-failure / safety-path check, power & noise-budget review.

**Answer:** Confirmed view methods: Construction (derived from Rev 0.3 SyRS & hardware inventory), Interpretive (explicit Mermaid symbology legends: solid = power/hardwired safety, dashed = optional modular/wireless link, bold = hardware safety barrier), Analysis (100% SyRS allocation check, single-point-of-failure safety path check, 12V 5A power budget & analog noise check).

---

## Part 5: Architecture Views, Allocation & Correspondences (42010 §6.7–6.9 · 15288 §6.4.4d)
*Suggested Respondent: System Architect / Domain Engineers*

### SAD-Q14 — Architectural Entities & Control-Loop Partitioning
*Unlocks: ISO 42010 §6.7 · ISO 15288 §6.4.4d(2), Annex C.6*
- Confirm the core architectural entities (`ARCH-ENT-01`..`07`: Mechanical Frame, 3-DOF Actuation, Force Sensing AFE, Core Controller PCB/FW, Modular Thermal Control, Power & Hardware Safety Interlock, Host Control/Logging SW).
- How are real-time control loops partitioned between the **MCU** and the **Host PC**?
  - Motion trajectory generation: MCU vs. Host PC?
  - Force overload cutoff (`≤ 50 ms`): MCU firmware vs. Host PC?
  - Thermal PID loop: MCU firmware vs. dedicated PID module vs. Host PC?
  - Timestamping for force/position/SUT sync: MCU hardware timer vs. Host PC clock?

**Answer:**
- Architectural Entities (confirm/modify): Confirmed ARCH-ENT-01..07: (01) 2060 Modular Frame & M3/M5 Fixtures, (02) 3-DOF Dual-Mode Actuation (Dynamixel + 3x A4988 + 3x Limits), (03) 4-Ch Uniform Force Sensing (2 Onboard + 2 External AFEs), (04) ESP32-S3 Core Controller PCB & Firmware (w/ microSD), (05) Modular 30W/120 C Thermal Stage, (06) XT30 12V Power & Hardware Safety Interlock, (07) Multi-Persona Host Suite (Python API, Python GUI, WebSerial/WebBLE).
- Motion Loop Partitioning: ESP32-S3 executes real-time step generation, Dynamixel 2.0 polling, homing, and autonomous <=24h repetitive cycles; Host PC/Web UI sends high-level profiles/waypoints and monitors live telemetry.
- Safety & Force Cutoff Partitioning: Hardware E-Stop cuts 12V actuator/heater rails directly (<=100 ms); ESP32-S3 firmware enforces 3x NC limit switches & >=100% load-cell overload halt (<=50 ms) independently of Host PC.
- Thermal PID & Timestamping Partitioning: ESP32-S3 runs closed-loop thermal PID (Ambient-120 C), hardware timer timestamps, and writes CSV logs directly to onboard microSD so runs survive host sleep/disconnect.

### SAD-Q15 — Power Tree, Grounding & Hardware Safety Interlock Topology
*Unlocks: `VP-04` Electrical/Power/Safety View*
- Specify the intended power rails (e.g., `24V DC` main input → `24V` heater + `12V` Dynamixel buck + `5V/3.3V` logic + isolated/filtered `3.3V/5V` analog LDO for load cell).
- When E-Stop is pressed, which rails are hardware-cut (Motors + Heater) and which stay alive (MCU logic + USB for fault reporting)?
- How is thermal runaway prevented if MCU hangs (e.g., inline thermal fuse/bimetal switch + hardware watchdog/comparator)?

**Answer:**
- Power Rail Architecture: External 12V DC 5A PSU -> polarized XT30 inlet (reverse-polarity + main fuse) -> Switched 12V Actuator/Heater Bus (Dynamixel TTL/RS-485, 3x A4988 VMOT, 30W PCB heater MOSFET) + Always-On Logic Buck (12V->5V->3.3V ESP32-S3/microSD/transceivers) + Low-Noise Filtered Analog LDO (3.3V/5V for load-cell AFEs).
- E-Stop Cutoff Scope: Hardware latching NC E-Stop interrupts relay/high-side MOSFET coil cutting 12V power to Dynamixel motors, A4988 VMOT, and 30W PCB heater within <=100 ms, while keeping ESP32-S3 logic + USB/BLE + microSD alive to log the fault.
- Hardware Thermal Safety Mechanism: Inline hardware thermal cutoff/fuse (~135-150 C) on Pizza's PCB heater + hot-surface LED (>50 C) + ESP32-S3 firmware over-temp (>125 C), open-thermistor detection, and hardware watchdog defaulting heater MOSFET OFF.

### SAD-Q16 — Architecture Correspondences & Consistency Rules
*Unlocks: ISO 42010 §6.9 (Consistency, Correspondences, Correspondence Methods)*
- Confirm the mandatory consistency rules (Correspondence Methods `CM-01`..`CM-05`) to enforce across the SAD:
  - `CM-01`: Every stakeholder concern (`42010 §6.4`) is framed by ≥1 viewpoint and addressed by ≥1 view.
  - `CM-02`: Every system requirement (`SYS-*` in `SyRS`) is allocated to ≥1 architectural entity (`ARCH-ENT-*`).
  - `CM-03`: Every external boundary flow in `VP-01` corresponds to an interface entry in `VP-06` / ICD table.
  - `CM-04`: Every safety requirement (`SYS-QUAL-01..04`) maps to a hardware safety barrier in `VP-04`.
  - `CM-05`: Every architectural entity (`ARCH-ENT-*`) maps to ≥1 design element (`DES-ELM-*`) in §6.4.5.
- Are there any known inconsistencies or open view issues to record now?

**Answer:** Confirmed CM-01 through CM-05 correspondence methods (all concerns framed by >=1 viewpoint; all 18 SYS-* allocated to >=1 ARCH-ENT-*; all external boundary flows matched to DES-ICD-*; all safety reqs SYS-QUAL-01..04 mapped to hardware barriers in VP-04; all ARCH-ENT-* mapped to DES-ELM-*). Known open item to record: provisional trade-off weights pending Prof. Poramate Manoonpong sign-off.

---

## Part 6: Essential Architecture Decisions & Rationale — ADRs (42010 §6.10 · 15288 §6.4.4e)
*Suggested Respondent: System Architect*

### SAD-Q17 — Essential Architecture Decision Records (ADRs)
*Unlocks: ISO 42010 §6.10.1–6.10.2 · ISO 15288 §6.4.4e(4)*
- Confirm or add the essential ADRs to formally record in the SAD:
  - `ADR-01`: PCB Partitioning (`ARCH-CAND-01` vs. `ARCH-CAND-02`)
  - `ADR-02`: Eliminating External UTD2 via On-Board Dynamixel Bus Transceiver + MCU Native USB
  - `ADR-03`: Hardware-Enforced E-Stop & Thermal Cutoff Independent of Firmware/Host PC
  - `ADR-04`: Modular Plug-In Thermal Stage & Auxiliary SUT Expansion Header
  - `ADR-05`: Single-Axis Load Cell + 3-DOF Kinematic Mapping vs. Commercial 6-Axis F/T Sensor
- Any additional ADRs you want captured (e.g., communication protocol choice, host software framework, enclosure/grounding strategy)?

**Answer:**
- ADR-01: Hybrid PCB Architecture ARCH-HYB-01 (2 onboard + 2 external identical-capability load-cell AFEs)
- ADR-02: Native Dual TTL + RS-485 Dynamixel 2.0 Bus on ESP32-S3 PCB (eliminating UTD2 & unifying servos + STM32 TLV SUT)
- ADR-03: Hardware-Enforced E-Stop (<=100 ms) & Thermal Cutoff Independent of Firmware/Host PC
- ADR-04: Dual-Mode Actuation (12V Dynamixel + 3x A4988 StepStick Sockets + 3x NC Limit Switches)
- ADR-05: Autonomous <=24h ESP32-S3 Repetitive Test Engine with Onboard microSD CSV + Multi-Persona Host Suite (Python API, Python GUI, WebSerial/WebBLE)
- ADR-06: XT30 12V 5A Power Inlet & Hand-Crimpable JST Connector Standard

### SAD-Q18 — Architecture Baseline & Stakeholder Agreement
*Unlocks: ISO 15288 §6.4.4e(2, 6)*
- What artefacts constitute the formal PDR / Architecture Baseline, and who must sign off?

**Answer:** PDR / Architecture Baseline artefacts: CFB-SAD-001 (6 views + correspondences + ADR-01..06), updated System_Process_Design_Worksheet.md (§6.4.4), and RTM. Sign-off by Dhamdhawach Horsuwan (Architect) & Prof. Poramate Manoonpong (Lab PI) in Week 1.

---

## Part 7: Design Definition — Technologies, Elements & Margins (15288 §6.4.5a–b)
*Suggested Respondent: Electrical, Mechanical, Firmware & Software Engineers*

### SAD-Q19 — Design Strategy, Characteristic Categories & Evolution Principles
*Unlocks: ISO 15288 §6.4.5a(1, 3–4)*
- Confirm design implementation workflow (e.g., schematic → ERC/peer review → PCB layout/DRC → CDR → fab/bring-up → integration).
- Confirm priority design characteristics (Reliability, Modularity, Safety, Signal Integrity, Maintainability, Affordability) and evolution/obsolescence rules (multi-sourced COTS parts, spare expansion pins, semantic versioning).

**Answer:** Design workflow: EasyEDA schematic -> ERC & peer review -> 4-layer PCB layout/DRC -> Onshape 2060/thermal clearance review -> Week-2 CDR -> JLCPCB fab/PCBA -> bring-up & calibration. Priority characteristics: Reliability, Modularity, Safety, Signal Integrity, Portability, Affordability (<=10k THB). Evolution: multi-sourced JLCPCB basic/extended COTS parts, 2 external module ports, semantic versioning.

### SAD-Q20 — Technology & Component Selections per Design Element
*Unlocks: ISO 15288 §6.4.5a(2), §6.4.5b(2–3, 5)*
- Specify chosen technologies / parts (or shortlist to trade off) for each design element:
  - `DES-ELM-01` Core Controller PCB: MCU, USB-C ESD IC, Dynamixel transceiver IC, PCB layer count (2 vs. 4 layers)
  - `DES-ELM-02` Load Cell AFE: ADC IC (`HX711`/`ADS1232`/`ADS1256`/`NAU7802`), excitation LDO, filtering
  - `DES-ELM-03` Thermal Module: Heater driver (MOSFET vs. SSR), temp sensor IC (`MAX31865`/`MAX31856`/NTC ADC), thermal insulator material (PEEK/PTFE/mica)
  - `DES-ELM-04` Frame & Enclosure: Extrusion profile, linear rails/leadscrews, enclosure material/IP rating
  - `DES-ELM-05` Firmware: RTOS vs. bare-metal/HAL, language (C/C++/Arduino/STM32Cube/ESP-IDF), framing protocol
  - `DES-ELM-06` Host Software: Python package structure, GUI toolkit, data format (CSV/HDF5/Parquet)

**Answer:**
- Core PCB (MCU / Transceiver / Layers): ESP32-S3-WROOM-1, USB-C w/ ESD protection, half-duplex TTL buffer (e.g. 74LVC2G241) + RS-485 transceiver (e.g. MAX485/THVD1450), 3x A4988 StepStick sockets, microSD slot, [CONFIRM: 4-layer FR-4 PCB with dedicated GND/PWR planes]
- Load Cell AFE (ADC / Excitation): 4 uniform channels (2 onboard + 2 external): >=HX711 (10 Hz) baseline, targeting >=100 Hz 24-bit PGA ADC [CONFIRM IC: e.g., ADS1232 / NAU7802 / ADS1256 or HX711-80Hz] + low-noise LDO excitation
- Thermal Module (Driver / Sensor / Insulator): 12V low-side N-MOSFET (rated >=2x 2.5A) for <=30W PCB heater, >=150 C NTC thermistor or active thermistor IC, PEEK/PTFE/FR-4 thermal isolation standoffs
- Frame & Enclosure: 2060 aluminum extrusion cube (<=400x400x400 mm) in Onshape, 150 mm 1 mm/rev leadscrew stages, M3/M5 fixture datum, 3D-printed/laser-cut IP20 finger-safe electronics enclosure
- Firmware Stack: ESP32-S3 [CONFIRM: ESP-IDF / FreeRTOS vs. Arduino-ESP32], Dynamixel 2.0 packet handler, stepper pulse generator, <=24h repetitive state machine, microSD FATFS CSV logger, [CONFIRM: 500 ms hardware watchdog]
- Host Software Stack: Python API (Aon), Python GUI (Lian — e.g. PyQt/Tkinter), Zero-Install Web UI (Pizza — WebSerial USB-C & WebBLE), unified CSV log schema

### SAD-Q21 — Design Margins & Design Enablers
*Unlocks: ISO 15288 §6.4.5b(3–4)*
- What engineering margins should be mandated? (e.g., ≥ 25% PSU current margin, ≥ 2× MOSFET/relay current rating, ≥ 1.5× structural safety factor, ≥ 20 °C thermal margin below 3D-printed fixture `T_g`).
- Which standards/analytical models will serve as design enablers? (e.g., IPC-2221 trace width/clearance, ISO 13850 E-Stop, beam deflection calc, PID tuning model, ADC ENOB/noise budget).

**Answer:** Design margins: >=25% PSU/trace current margin (XT30 >=15A for 5A nominal rail), >=2x MOSFET/relay rating (>=5A for 2.5A 30W heater), >=20 C thermal margin below 3D-printed fixture Tg via PEEK/PTFE/FR-4 standoffs. Design enablers: IPC-2221 trace width/clearance, ISO 13850 E-Stop principles, USB-IF ESD guidelines, 12V 5A power budget, ADC ENOB/noise budget.

### SAD-Q22 — NDI / COTS Reuse vs. Custom Build Decisions
*Unlocks: ISO 15288 §6.4.5b(5)*
- List which items are reused NDI/COTS (e.g., existing aluminum frame, Dynamixel actuators, linear stages, load cells, DC PSU) vs. newly designed custom items (PCBs, enclosure, fixture datum plate, firmware, host SW).

**Answer:** Reused NDI/COTS: 2060 aluminum extrusions, 150 mm 1 mm/rev leadscrew stages, 12V Dynamixel actuators / NEMA steppers + A4988 modules, interchangeable single-axis load cells, external 12V 5A DC PSU, STM32 TLV 3-axis magnetic SUT. Custom designed: CFB-MAIN-v1 PCB, CFB-AFE-v1 remote AFE PCB, Pizza's 30W PCB heater interface, IP20 enclosure, M3/M5 fixture datum plate, ESP32-S3 firmware, Python/Web host software.

---

## Part 8: Detailed Interfaces (ICDs), Design Evaluation & Baselines (15288 §6.4.5b–d)
*Suggested Respondent: Hardware / Mechanical / Software Leads*

### SAD-Q23 — Detailed Interface Control Definitions (ICDs)
*Unlocks: ISO 15288 §6.4.5b(6)*
- Confirm connector families, pin counts, and electrical specs for:
  - Host PC ↔ Main PCB (`DES-ICD-01`, e.g., panel-mount USB-C)
  - Main PCB ↔ Dynamixel Bus (`DES-ICD-02`, e.g., Molex SPOX / JST-XH 3- or 4-pin)
  - Main PCB ↔ Load Cell / AFE (`DES-ICD-03`, e.g., shielded GX16 / JST-XH)
  - Main PCB ↔ Thermal Module (`DES-ICD-04`, e.g., XT30/Molex Micro-Fit power + JST-XH signal)
  - Limit Switches (`DES-ICD-05`, Normally-Closed fail-safe) & E-Stop (`DES-ICD-06`)
  - Auxiliary SUT Port (`DES-ICD-07`, e.g., 3.3V I2C/SPI + Sync GPIO)
  - Mechanical Fixture Datum (`DES-ICD-08`, bolt size & hole grid)

**Answer:**
- Power & Actuator Connectors: DES-ICD-01: Panel-mount USB-C (WebSerial/CDC) | DES-ICD-02: Keyed JST 3-pin (TTL) & 4-pin (RS-485) Dynamixel + 4-pin JST stepper headers | Power Inlet: Polarized XT30 12V 5A (w/ optional XT30-to-barrel-jack adapter) | DES-ICD-06: Panel-mount latching NC E-Stop
- Sensor, Thermal & Aux SUT Connectors: DES-ICD-03: Hand-crimpable keyed JST for 2 onboard load cells + 2 external AFE module ports | DES-ICD-04: Keyed JST/XT30 12V heater + 2-pin JST thermistor | DES-ICD-05: 3x keyed 2/3-pin JST NC limit switches | DES-ICD-07: Native Dynamixel 2.0 TTL/RS-485 header for STM32 TLV SUT
- Mechanical Fixture Datum Spec: DES-ICD-08: Standardized M3 and M5 bolted mounting pattern on 2060 frame and stage carriages documented as an Onshape CAD template (<=15 min fixture swap)

### SAD-Q24 — Design Artefacts, CDR Evaluation Criteria & Baselines
*Unlocks: ISO 15288 §6.4.5b(7–8), §6.4.5c(1–3), §6.4.5d(1–5)*
- Confirm required design artefacts before PCB order (Schematics, Gerbers/BOM/CPL, STEP/STL CAD, ICD spec, Firmware/SW protocol spec, FMEA checklist).
- Confirm CDR evaluation criteria (ERC/DRC zero errors, thermal/mechanical clearance check, DFM/DFA check, safety fault-injection plan) and CDR approver(s).

**Answer:** CDR Design Artefacts (Week 2 before JLCPCB order): EasyEDA schematics, 4-layer PCB Gerbers/Drill/BOM/CPL, Onshape STEP/STL assembly & M3/M5 fixture template, ICD table, firmware/host protocol spec, safety FMEA checklist. CDR Criteria: zero ERC/DRC errors, verified 12V 5A thermal/power budget, 120 C thermal standoff clearance, E-Stop/overload/over-temp fault-injection plan. Approvers: Dhamdhawach Horsuwan & Prof. Poramate Manoonpong.

---

## Open Problems & To-Do List
*Last updated via Local Web Interface: 2026-12-11 01:12:12*

| Status | ID | Priority | Category | Item | Notes |
| :---: | :--- | :---: | :--- | :--- | :--- |
| ⬜ Open | `TODO-08` | High | Hardware | Draft CFB-MAIN-v1 & CFB-AFE-v1 schematics in EasyEDA (ESP32-S3, XT30 12V, dual TTL/RS-485, 3x A4988 sockets, 3x NC limits, 2 onboard + 2 external uniform load-cell AFEs [≥ HX711 baseline, ≥ 100 Hz target], 30W heater MOSFET, microSD, E-Stop) | Target CDR in Week 2 (DES-ELM-01, DES-ELM-02) |
| ⬜ Open | `TODO-09` | High | Mechanical | Finalize Onshape 2060 portable cube (≤ 400×400×400 mm), 150 mm (≤ 10 mm/s) stages, 3-axis limit mounts, M3/M5 fixture template, and PEEK/PTFE/FR-4 thermal standoffs for 120 °C heater | Target CDR in Week 2 (DES-ELM-03, DES-ELM-04) |
| ⬜ Open | `TODO-10` | Medium | Firmware | Implement ESP32-S3 firmware with ≤ 24h autonomous repetitive fatigue engine (Amb–120 °C), microSD CSV logging, Dynamixel 2.0 (TLV + servo) + stepper control, and WebSerial/WebBLE | Supports Pizza's 24h adhesive fatigue mode (DES-ELM-05, DES-ELM-06) |
| ⬜ Open | `TODO-11` | Low | Stakeholder | Finalize provisional solution trade-off weights (Q-21/Q-27) and complete Week-1 PDR sign-off with Prof. Poramate Manoonpong | Formal PDR gate (CFB-BRS-001, CFB-StRS-001, CFB-SyRS-001) |
| ✅ Done | `TODO-04` | High | Architecture | Clarify "2 internal, 2 external" channel scope & stepper driver need | Resolved in Rev 0.3: 2 onboard + 2 external identical-capability load-cell AFEs; 3× A4988 sockets + 3× axis limits (Q-22) |
| ✅ Done | `TODO-05` | High | Mechanical | Reconcile 100/sec linear speed target with 1 mm/rev leadscrew RPM limit | Resolved in Rev 0.3: max 10 mm/s or motor limit (Q-23) |
| ✅ Done | `TODO-06` | High | Hardware | Size 12V power inlet for 30W heater + 3 motors & select ≥100 Hz 24-bit ADC IC | Resolved in Rev 0.3: XT30 12V 5A inlet; ≥HX711-equiv. (≥10Hz) baseline & ≥100Hz target on all 4 channels (Q-24, Q-25) |
| ✅ Done | `TODO-07` | Medium | Software | Choose ESP32-S3 Zero-Install Web UI mode (WebSerial USB-C vs. Wi-Fi) for Pizza | Resolved in Rev 0.3: WebSerial (USB) + WebBLE + ≤24h autonomous microSD logging (Q-26) |
| ✅ Done | `TODO-01` | High | Hardware | Confirm Dynamixel motor model, voltage (12V/24V), and TTL/RS-485 bus type | Resolved in Rev 0.2: 12V rail, any 12V Dynamixel, dual TTL + RS-485 (Q-06) |
| ✅ Done | `TODO-02` | High | Stakeholder | Collect Pizza's thermal range, heater wattage, and test duration requirements | Resolved in Rev 0.3: Ambient 20–40 °C; Pizza's PCB heater up to 120 °C (≤30W), ≤24h cycles (Q-12, Q-13, Q-26) |
| ✅ Done | `TODO-03` | Medium | Architecture | Decide between Single All-in-One PCB (ARCH-CAND-01) vs. Mainboard + Remote AFE (ARCH-CAND-02) | Resolved in Rev 0.2: Hybrid ARCH-HYB-01 supporting 2 internal + 2 external (Q-17) |
