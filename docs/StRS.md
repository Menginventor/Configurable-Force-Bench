# Stakeholder Requirements Specification (StRS)

> **Generated Document:** Automatically generated from `System_Process_Design_Worksheet.md` (`Rev 0.4` (`v0.4.0-sad-pdr`)) via `scripts/generate_specs.py`. Do not edit directly—update the master worksheet and re-run the generator.

| Field | Value |
| :--- | :--- |
| **Document ID** | `CFB-StRS-001` |
| **System of Interest (SoI)** | Configurable Force Bench (CFB) |
| **Organization** | BRAIN Robotics Lab, School of Information Science and Technology (IST), VISTEC |
| **Revision** | `Rev 0.4` (`v0.4.0-sad-pdr`) |
| **Baseline Status** | PDR Baseline Candidate (BRS, StRS, SyRS & ISO 42010 SAD Complete) |
| **Author(s)** | Dhamdhawach Horsuwan (PhD Student, Project Owner) |
| **Date** | 2026-12-11 |
| **ISO Alignment** | ISO/IEC/IEEE 29148:2018 §9.3 & ISO/IEC/IEEE 15288:2023 §6.4.2 |
| **Related Specs** | [Portal](../index.html) · [BRS](BRS.md) · [StRS](StRS.md) · [SyRS](SyRS.md) · [SAD](SAD.md) · [ADR](ADR.md) · [RTM](RTM.md) |

## Revision History

| Revision | Date | Author(s) | Baseline / Status | Summary of Changes |
| :--- | :--- | :--- | :--- | :--- |
| `Rev 0.1` | 2026-12-03 | Dhamdhawach Horsuwan | Working Draft | Initial ISO/IEC/IEEE 15288:2023 worksheet draft from System Introduction; established traceability scheme and `[INFO NEEDED]` placeholders; enabled linked BRS/StRS/SyRS generation. |
| `Rev 0.2` | 2026-12-05 | Dhamdhawach Horsuwan | Pre-PDR Draft | Integrated Round 1 stakeholder & engineering answers (`Q-01`–`Q-21`): governance (`Prof. Poramate Manoonpong`), `10,000 THB/set` budget target, 1-wk PDR / 1-mo build schedule, portable `2060` frame (`≤ 400×400×400 mm`, `M3`/`M5`), `150 mm` (`1 mm/rev`) linear & `±180°` rotary specs, `12 V` dual `TTL`/`RS-485` Dynamixel 2.0 bus (with `STM32` `TLV` magnetic SUT), `≥ 100 Hz` flexible load-cell architecture (`2` internal + `2` external channels), `30 W` PCB heater, `ESP32-S3` + `JST` + `EasyEDA`/`Onshape`/`JLCPCB` stack, and multi-persona host software (Python API, Python GUI, Zero-Install Web UI). |
| `Rev 0.3` | 2026-12-06 | Dhamdhawach Horsuwan | PDR Baseline Candidate | Integrated Round 2 clarifications (`Q-22`–`Q-27`) & thermal/AFE updates: confirmed `10,000 THB/set` budget, `20–40 °C` ambient operating range, Pizza's (MSE PhD student) `Ambient–120 °C` (`≤ 30 W`, `12 V`) PCB heater stage, `XT30` `12 V` (`5 A` nom.) inlet, `≤ 10 mm/s` linear speed, `2` onboard + `2` external load-cell amplifier channels of identical capability (`≥ HX711`-equivalent `10 Hz` minimum baseline, `≥ 100 Hz` target), `3× A4988` StepStick sockets + `3×` axis limit channels, `WebSerial` + `WebBLE` UI, and `≤ 24-hour` autonomous repetitive fatigue mode with onboard `microSD` logging. |
| `Rev 0.4` | 2026-12-11 | Dhamdhawach Horsuwan | PDR Baseline Candidate (SAD) | Integrated all 24 SAD & Design questionnaire inputs (`SAD-Q01`–`SAD-Q24`) per ISO/IEC/IEEE 42010:2022 & 15288:2023 (§6.4.4–6.4.5): formalized 6 stakeholder perspectives (`PERSP-01`–`06`), 6 concerns (`CONC-01`–`06`), 7 aspects (`ASP-01`–`07`), 6 viewpoints & views (`VP-01`–`06` / `VIEW-01`–`06`), 5 correspondence methods (`CM-01`–`05`), and 6 full Architecture Decision Records (`ADR-01`–`06`); generated `docs/SAD.md`, `sad.html`, and `pdf/04-sad-rev0.1.pdf`. |

---

## 1. Purpose & Scope

This Stakeholder Requirements Specification (StRS) captures the stakeholders, operational context, scenarios, constraints, prioritized needs, and validated stakeholder requirements for the **Configurable Force Bench (CFB)**. It traces upstream to the [Business Requirements Specification (BRS)](BRS.md) and downstream to the [System Requirements Specification (SyRS)](SyRS.md).

---

## 2. Stakeholder Identification & Elicitation Strategy

### 2.1 Stakeholder Register

| ID | Stakeholder / Class | Specific Representative(s) | Life Cycle Role(s) | Primary Interest |
| :--- | :--- | :--- | :--- | :--- |
| <a id="stk-01"></a>`STK-01` | Primary Users (Sensor Calibration) | P'Harn (Postdoc), Meng (MS), Gem (Intern) | Operator, End User | Accurate 2D/3D force & rotational stiffness calibration; custom fixture mounting |
| <a id="stk-02"></a>`STK-02` | Collaborating User (Materials/Adhesives) | Pizza (PhD Student, VISTEC MSE) | Operator, End User | Autonomous `≤ 24h` repetitive adhesive measurements synchronized with `Ambient–120 °C` temperature control via zero-install Web UI |
| <a id="stk-03"></a>`STK-03` | Upcoming & Additional Lab Users | Aon, Lian, Soft Robotics Researchers | End User | 3-axis magnetic force sensor (`TLV`/`STM32`) & soft actuator characterization; Python API (Aon) & Python GUI (Lian) |
| <a id="stk-04"></a>`STK-04` | System Owner / Acquirer | Prof. Poramate Manoonpong (BRAIN Robotics Lab PI) | Acquirer, Sponsor | Budget compliance (`~10,000 THB/set`), research output, lab asset longevity, safety |
| <a id="stk-05"></a>`STK-05` | Project Owner, Developer & Maintainer | Dhamdhawach Horsuwan (PhD Student) | Project Owner, Developer, Producer, Maintainer, Trainer | Clean `EasyEDA`/`Onshape` design, `JST` hand-crimp serviceability, fast 1-month build, documentation |
| <a id="stk-06"></a>`STK-06` | Lab Safety & Facilities | VISTEC Lab Safety Officer / Admin | Regulator, Disposer | Electrical/thermal/mechanical safety compliance; e-waste disposal |
| <a id="stk-07"></a>`STK-07` | External Suppliers | `JLCPCB` (PCB fab), Dynamixel & sensor vendors | Supplier | Standard manufacturable designs (DFM), COTS availability |

### 2.2 Elicitation & Conflict Resolution Strategy

* **Elicitation Methods:** Direct stakeholder consultations and structured Q&A with [`STK-01`](#stk-01)–[`STK-05`](#stk-05), observation of existing prototype test runs, and review of past experimental friction (loose jumper disconnects, UTD2 setup overhead, software setup preferences).
* **Conflict Resolution:** Prioritize shared core capabilities (kinematics, flexible force sensing, electrical reliability) over single-user-only hardware; accommodate specialized needs (rotational stiffness fixture, `30 W` PCB heating module, Python API vs. Python GUI vs. zero-install Web UI) via modular hardware interfaces and a multi-tier software stack.
* **Validation Approach:** Joint stakeholder walkthrough of scenarios, requirements, and generated web/PDF specifications prior to PDR baseline sign-off.

---

## 3. Operational Concept & Context of Use

### 3.1 Context of Use

* The Configurable Force Bench ([`BMA-SOL-03`](BRS.md#bma-sol-03)) operates as a compact, portable (`≤ 400 × 400 × 400 mm`) benchtop laboratory instrument in an indoor, climate-controlled university research laboratory (BRAIN Robotics Lab, VISTEC). Users mount a specimen or sensor under test (SUT) using standard or 3D-printed fixtures (`M3`/`M5` fasteners) onto the `2060` aluminum profile frame, connect the bench to a host computer via USB-C (or browser Web UI, eliminating the external UTD2), execute manual or scripted multi-axis force/displacement/temperature profiles via Python API, Python GUI, or Web UI, and export time-synchronized data for offline analysis.

### 3.2 Operational Environment & Intended Users

* **Physical Environment:** Indoor/tropical university laboratory benchtop with an **ambient operating temperature range of `20–40 °C`** and relative humidity ~40–70% (non-condensing); lab mains (`220–240 VAC, 50 Hz`) stepped down externally to `12 V DC` (`5 A` nominal) via **`XT30`** inlet (with optional barrel-jack adapter). The `TLV` 3-axis magnetic sensor SUT communicates digitally via `STM32` over `Dynamixel 2.0` (`TTL`/`RS-485`) with no special external EMI/magnetic shielding clearance mandated beyond standard fixture separation.
* **Intended Users:** PhD/Master's students, postdocs, and interns across IST and MSE (including Pizza, PhD student in MSE). Workflow preferences span Python scripting ([`STK-03`](#stk-03) Aon), Python desktop GUI ([`STK-03`](#stk-03) Lian), and zero-install **WebSerial / WebBLE** browser UI with unattended `≤ 24-hour` repetitive test operation ([`STK-02`](#stk-02) Pizza).

### 3.3 Human-System Interactions & Usability Factors

* **Physical Interactions:** Relocating the portable `≤ 400 × 400 × 400 mm` bench; mounting/unmounting 3D-printed fixtures (`M3`/`M5` fasteners, `≤ 15 min` swap); plugging `12 V` power into the polarized **`XT30`** inlet; plugging/unplugging keyed, hand-crimpable `JST` sensor, stepper/Dynamixel actuator, 3-axis limit-switch, and `30 W` (`120 °C`) heater cables; inserting/removing `microSD` card or syncing logs; pressing the physical Emergency Stop (E-Stop) button; observing status LEDs (Power, Ready, **Hot Surface `> 50 °C`**, Fault).
* **Software/Cognitive Interactions:** Multi-modal host access tailored to each researcher persona: (1) **Python API** for custom scripted experiments (Aon), (2) **Python Desktop GUI** for interactive bench operation and plotting (Lian), and (3) **Zero-Install Browser Web UI over WebSerial (USB-C) or WebBLE** supporting start/monitor/download of `≤ 24-hour` autonomous repetitive tests (Pizza).

---

## 4. Operational, Support & Failure Scenarios

* **<a id="sc-01"></a>SC-01 (Normal — 2D/3D Force Sensor Calibration):** Operator ([`STK-01`](#stk-01) / [`STK-03`](#stk-03)) mounts an `STM32`-based `TLV` 3-axis magnetic force sensor (connected via `Dynamixel 2.0` `TTL` or `RS-485`) and probe fixture, homes the 2 linear stages (`150 mm`, `≤ 10 mm/s`) and 1 rotational axis (`±180°`) via the 3 dedicated limit-switch channels, runs an automated 3D grid indentation/loading script, and logs synchronized position, angle, reference load cell force (`10–100 Hz`), and SUT readings to CSV/file.
* **<a id="sc-02"></a>SC-02 (Normal — Rotational Stiffness Testing):** Operator ([`STK-01`](#stk-01), P'Harn) swaps in a custom 3D-printed double-spiral fixture (`≤ 15 min` swap using `M3`/`M5` mounts) onto the `2060` aluminum profile base, runs controlled displacement/rotation sweeps (via `12 V` Dynamixel or `A4988` StepStick stepper stage), and records force-displacement curves.
* **<a id="sc-03"></a>SC-03 (Normal — Autonomous 24-Hour Repetitive Thermal-Adhesive Fatigue Test):** Operator ([`STK-02`](#stk-02), Pizza — PhD student, MSE) attaches the `≤ 30 W` PCB heating module and adhesive specimen, connects via the zero-install **WebSerial (USB-C) or WebBLE** browser UI, configures a repetitive heat-up (**`Ambient (20–40 °C) to 120 °C`**), cool-down, and pull/shear loading cycle **until adhesive failure (up to `24 hours` per sample)**, and starts autonomous execution on the `ESP32-S3` with continuous non-volatile cycle logging to onboard `microSD`/flash.
* **<a id="sc-04"></a>SC-04 (Support — Fixture Reconfiguration & Calibration):** Operator swaps an interchangeable single-axis load cell (on any of the 2 onboard or 2 external load-cell amplifier channels) or 3D-printed fixture and performs software zero/tare and known-weight calibration check.
* **<a id="sc-05"></a>SC-05 (Failure/Abuse — Over-Force / Collision):** Misconfigured script commands stage beyond mechanical limit or reaches `100%` of the configured load cell rated capacity → system detects one of the 3 axis limit switches or force threshold, immediately halts motion, and protects load cell and specimen.
* **<a id="sc-06"></a>SC-06 (Failure/Abuse — Thermal Runaway / Sensor Disconnect):** Thermistor/active-thermistor detaches or exceeds the **`> 125–135 °C` over-temperature safety threshold** during `120 °C` adhesive heating → system detects out-of-range temperature or open sensor, cuts `30 W` PCB heater power immediately, illuminates fault/hot warning, and raises an alert.
* **<a id="sc-07"></a>SC-07 (Failure/Abuse — Host PC Disconnect / Power Loss During Long Run):** If a browser tab closes or USB/BLE disconnects mid-way through a `24-hour` autonomous repetitive test, `ESP32-S3` continues safe autonomous execution and logs to onboard `microSD`/flash; if `12 V` power is lost or interactive jog connection drops, actuators stop safely, heater defaults OFF, and all previously completed cycle logs remain preserved in non-volatile storage.

---

## 5. External Interface Boundaries & Constraints

### 5.1 External Interface Boundaries

1. **Electrical Power Boundary:** `12 V DC` (`5 A` nominal) input via polarized **`XT30`** connector (with optional `XT30`-to-barrel-jack adapter) supplying logic, `12 V` Dynamixel/stepper actuators, and `≤ 30 W` PCB heater.
2. **Host Computer / Client Data Boundary:** Single USB-C cable (`USB-CDC` / `WebSerial`) and **`ESP32-S3` Bluetooth Low Energy (`WebBLE`)** wireless link between CFB Controller PCB and Host PC/browser.
3. **Specimen / Sensor Under Test (SUT) Boundary:**
   * *Mechanical:* Standardized `M3` / `M5` mounting pattern on the `2060` aluminum extrusion frame and stage carriages.
   * *Electrical/Data:* Onboard **dual `TTL` and `RS-485` Dynamixel 2.0 buses** directly interface with `STM32`-based `TLV` 3-axis magnetic sensor SUTs alongside actuators, supplemented by **2 external load-cell amplifier module ports** matching the 2 onboard channels.
4. **Human-Machine Interface (HMI) Boundary:** Physical E-Stop, status/hot-surface indicators, `microSD` non-volatile log media, and multi-persona Host Software (Python API, Python GUI, Zero-Install WebSerial/WebBLE UI).
5. **Thermal / Environmental Boundary:** **`20–40 °C` ambient operating range**; localized **`Ambient–120 °C` (`≤ 30 W`)** conductive heating and ambient cool-down cycles at Pizza's adhesive test stage over up to `24 hours` per sample.

### 5.2 System Constraints

* <a id="con-01"></a>`CON-01`: Must retain a modular **`2060` aluminum extrusion** frame and support 3D-printed custom fixtures using **`M3` and `M5`** fasteners.
* <a id="con-02"></a>`CON-02`: Must support **both `12 V` Dynamixel** actuators (**`Half-Duplex TTL` and `RS-485`**, eliminating external UTD2) **and `3-channel` stepper motors** (**`3× A4988`-compatible StepStick sockets**) plus **`3` dedicated limit-switch channels (1 per axis)** on the custom PCB.
* <a id="con-03"></a>`CON-03`: Must use interchangeable single-axis load cells across **2 onboard and 2 external load-cell amplifier channels** of identical specification (**at least `HX711`-equivalent `≥ 10 Hz` minimum baseline, aiming for `≥ 100 Hz`**) rather than expensive commercial 6-axis F/T sensors.
* <a id="con-04"></a>`CON-04`: Must replace loose jumper wires and off-the-shelf breakout boards with dedicated custom PCB(s) (`EasyEDA` / `JLCPCB`), **`XT30`** `12 V` power inlet, and hand-crimpable **`JST`** signal/motor connectors.
* <a id="con-05"></a>`CON-05`: Budget constraint: Confirmed target **`≤ 10,000 THB per bench set`** for custom PCB fabrication, electronics, connectors, and enclosure.
* <a id="con-06"></a>`CON-06`: Schedule constraint: **PDR in 1 week**, **CDR in +1 week (Week 2)**, **working bench in 1 month**, and **adoption across 4+ projects within 6 months**.
* <a id="con-07"></a>`CON-07`: Portability & footprint constraint: Maximum overall dimensions **`≤ 400 × 400 × 400 mm` (`40 × 40 × 40 cm` cube)** optimized for benchtop portability.

---

## 6. Prioritized Stakeholder Needs

| Need ID | Priority | Source | Stakeholder Need Statement | Rationale | Trace to 6.4.1 |
| :--- | :---: | :--- | :--- | :--- | :--- |
| <a id="stn-01"></a>`STN-01` | Must | [`STK-01`](#stk-01), [`STK-03`](#stk-03) | Conduct repeatable 2D linear force-displacement mapping and 3D multi-axis characterization via an added rotational axis. | Core capability for compliant mechanisms, 3-axis magnetic sensors, and soft robotics. | [`BMA-OPP-01`](BRS.md#bma-opp-01) |
| <a id="stn-02"></a>`STN-02` | Must | [`STK-01`](#stk-01), [`STK-04`](#stk-04) | Measure multi-axis force profiles accurately using economical single-axis load cell(s) with high structural rigidity. | Controls cost while preserving measurement fidelity. | [`BMA-SOL-03`](BRS.md#bma-sol-03) |
| <a id="stn-03"></a>`STN-03` | Must | [`STK-01`](#stk-01)–[`STK-05`](#stk-05) | Operate reliably without loose wiring, breakout-board disconnects, or external UTD2 adapters. | Eliminates primary root cause of downtime and setup friction in current prototype. | [`BMA-PROB-01`](BRS.md#bma-prob-01) |
| <a id="stn-04"></a>`STN-04` | Must | [`STK-01`](#stk-01), [`STK-02`](#stk-02), [`STK-03`](#stk-03) | Rapidly reconfigure fixtures and modules on the aluminum frame for diverse specimens (e.g., double spiral, adhesives, soft actuators). | Enables multi-project sharing across IST and MSE. | [`BMA-OPP-01`](BRS.md#bma-opp-01) |
| <a id="stn-05"></a>`STN-05` | Must | [`STK-02`](#stk-02) | Automate repetitive force measurements synchronized with programmable temperature control for heat-activated adhesives. | Essential for Pizza's MSE adhesive characterization. | [`BMA-OPP-01`](BRS.md#bma-opp-01) |
| <a id="stn-06"></a>`STN-06` | Must | [`STK-04`](#stk-04), [`STK-06`](#stk-06) | Ensure mechanical, electrical, and thermal safety during both attended and unattended automated tests. | Prevents user injury, lab fire hazards, and load-cell/specimen damage. | [`BMA-PROB-01`](BRS.md#bma-prob-01) |
| <a id="stn-07"></a>`STN-07` | Should | [`STK-01`](#stk-01)–[`STK-03`](#stk-03) | Provide clean, time-synchronized data logging and an accessible control/scripting interface for non-robotics users. | Reduces onboarding effort and data post-processing errors. | [`BMA-OPP-01`](BRS.md#bma-opp-01) |
| <a id="stn-08"></a>`STN-08` | Should | [`STK-05`](#stk-05) | Be easy to assemble, troubleshoot, calibrate, and maintain with documented schematics, BOM, and spare parts. | Ensures long-term lab sustainability as students graduate. | [`BMA-SOL-03`](BRS.md#bma-sol-03) |

---

## 7. Stakeholder Requirements

| Req ID | Category | Stakeholder Requirement ("The system shall...") | Rationale / Critical Quality | Traces To |
| :--- | :--- | :--- | :--- | :--- |
| <a id="str-01"></a>`STR-01` | Operational / Kinematic | The system shall provide programmable 2-axis linear translation (`150 mm` per axis, `≤ 10 mm/s`) and 1-axis rotational positioning (`±180°`) supporting `12 V` Dynamixel and `3-axis` stepper actuation with 3 dedicated limit-switch channels. | Core measurement kinematics | [`STN-01`](#stn-01), [`CON-02`](#con-02) |
| <a id="str-02"></a>`STR-02` | Force Measurement | The system shall measure applied force using interchangeable, user-calibrated single-axis load cells across **2 onboard and 2 external load-cell amplifier channels** of identical capability, providing **at least `HX711`-equivalent (`≥ 10 Hz`) baseline performance** and targeting **`≥ 100 Hz` sampling** on all channels. | Cost-effective, modular sensing | [`STN-02`](#stn-02), [`CON-03`](#con-03) |
| <a id="str-03"></a>`STR-03` | Thermal & Fatigue Cycling | The system shall support a modular **`Ambient (20–40 °C) to 120 °C`** (`≤ 30 W` PCB heater + high-temperature thermistor) stage synchronized with autonomous repetitive heat/cool/force-displacement cycles **up to `24 hours` per sample until adhesive failure**. | Adhesive fatigue testing (Pizza, MSE) | [`STN-05`](#stn-05), [`SC-03`](#sc-03) |
| <a id="str-04"></a>`STR-04` | Modularity & Portability | The system shall preserve a portable `2060` aluminum-profile structural frame (`≤ 400 × 400 × 400 mm`) with standardized `M3`/`M5` mounting interfaces allowing users to swap 3D-printed custom fixtures in `≤ 15 minutes`. | Multi-project adaptability | [`STN-04`](#stn-04), [`CON-01`](#con-01), [`CON-07`](#con-07) |
| <a id="str-05"></a>`STR-05` | Reliability & Integration | The system shall integrate `12 V` (`XT30`) power, dual `TTL`/`RS-485` Dynamixel 2.0, `3×` StepStick (`A4988`) sockets, `2×` onboard load-cell AFEs, and `ESP32-S3` control electronics onto dedicated PCB(s) with hand-crimpable `JST` connectors. | Eliminates prototype fragility | [`STN-03`](#stn-03), [`CON-02`](#con-02), [`CON-04`](#con-04) |
| <a id="str-06"></a>`STR-06` | Safety (Mechanical) | The system shall prevent stage over-travel (via 3 axis limit switches) and load-cell overload (`100%` of configured rated capacity) and provide a physical Emergency Stop that immediately removes actuator power. | Critical Quality: Safety | [`STN-06`](#stn-06), [`SC-05`](#sc-05) |
| <a id="str-07"></a>`STR-07` | Safety (Thermal/Electrical) | The system shall automatically de-energize the `30 W` (`120 °C`) PCB heating element upon over-temperature (`> 125–135 °C` safety cutoff), sensor fault, or power fault, provide hot-surface warning (`> 50 °C`), and protect all power rails against overcurrent. | Critical Quality: Safety/Health | [`STN-06`](#stn-06), [`SC-06`](#sc-06), [`SC-07`](#sc-07) |
| <a id="str-08"></a>`STR-08` | Usability & Data Persistence | The system shall provide Python API (Aon), Python Desktop GUI (Lian), and zero-install **WebSerial / WebBLE** Web UI (Pizza), plus onboard non-volatile logging (`microSD`/flash) ensuring zero data loss across `≤ 24-hour` repetitive runs. | Critical Quality: Usability & Reliability | [`STN-07`](#stn-07), [`SC-01`](#sc-01)–[`SC-03`](#sc-03), [`SC-07`](#sc-07) |
| <a id="str-09"></a>`STR-09` | Maintainability | The system shall be accompanied by complete assembly instructions, `EasyEDA` schematics, `Onshape` CAD templates, `JST`/`XT30` wiring diagrams, calibration SOP, and source code under version control, enabling fault recovery in `≤ 30 minutes`. | Critical Quality: Supportability | [`STN-08`](#stn-08) |
| <a id="str-10"></a>`STR-10` | Affordability | The total incremental cost per bench set for PCB fabrication (`JLCPCB`), electronics, connectors, and enclosure upgrades shall not exceed **`10,000 THB`**. | Stakeholder constraint | [`STK-04`](#stk-04), [`CON-05`](#con-05) |

---

## 8. Critical Performance Measures (MOEs & MOSs)

| Measure ID | Type | Metric | Target Value | Linked Req |
| :--- | :---: | :--- | :--- | :--- |
| <a id="moe-01"></a>`MOE-01` | MOE | Multi-axis force calibration repeatability (RMSE across repeated runs) | Sensor-dependent (calibrated to installed load cell & SUT) | [`STR-01`](#str-01), [`STR-02`](#str-02) |
| <a id="moe-02"></a>`MOE-02` | MOE | Autonomous `Ambient–120 °C` repetitive adhesive test completion & data retention (`≤ 24 h`/sample) | `100%` cycle-log retention over `≤ 24 h` continuous heat/cool-to-failure runs | [`STR-03`](#str-03), [`STR-05`](#str-05), [`STR-08`](#str-08) |
| <a id="mos-01"></a>`MOS-01` | MOS | Mean time to reconfigure 3D-printed fixture & start new test | `≤ 15 min` | [`STR-04`](#str-04), [`STR-08`](#str-08) |
| <a id="mos-02"></a>`MOS-02` | MOS | Mean time to diagnose/recover from a hardware/sensor/connector fault | `≤ 30 min` | [`STR-09`](#str-09) |
| <a id="mos-03"></a>`MOS-03` | MOS | Safety trip response (E-Stop / `> 125–135 °C` over-temp / `100%` load-cell overload / 3-axis limits) | 100% pass on all fault injection tests | [`STR-06`](#str-06), [`STR-07`](#str-07) |

---

## 9. Requirements Analysis, Open Issues & Agreement

### 9.1 Quality & Consistency Audit

* *Completeness / Ambiguity Check:* All 10 stakeholder requirements ([`STR-01`](#str-01)–[`STR-10`](#str-10)) are fully quantified and bounded in `Rev 0.3` (`20–40 °C` ambient operating range, `150 mm` / `≤ 10 mm/s` / `±180°` kinematics, `3×` limit switches, `2` onboard + `2` external uniform load-cell AFE channels with `≥ HX711` `10 Hz` baseline and `≥ 100 Hz` target, `Ambient–120 °C` `30 W` heater up to `24 h` per sample, `≤ 15 min` fixture swap, `≤ 30 min` fault recovery, `10,000 THB/set` budget).
* *Implementation Independence:* [`STR-05`](#str-05), [`STR-08`](#str-08), and [`STR-09`](#str-09) capture explicit stakeholder-imposed platform constraints (`ESP32-S3`, `TTL`/`RS-485` + `A4988` sockets, `XT30`/`JST`, `WebSerial`/`WebBLE`) traced to [`CON-02`](#con-02)–[`CON-04`](#con-04).
* *Thermal & Mechanical Consistency Check:* Because Pizza's PCB heater reaches **`120 °C`** ([`STR-03`](#str-03)), standard 3D-printed **`PLA` (`T_g ≈ 60 °C`) and `PETG` (`T_g ≈ 80 °C`)** fixtures ([`STR-04`](#str-04)) would soften if directly contacting the heater, and heat conduction would cause load-cell zero-drift ([`STR-02`](#str-02)). **Mandatory Design Allocation:** [`DES-ELM-03`](SyRS.md#des-elm-03) must use high-temperature thermal-insulating standoffs (`PEEK`, `PTFE`, `FR-4` fiberglass, ceramic, or mica) between the `120 °C` PCB heater and any 3D-printed mounts or load cells, plus a `≥ 150 °C`-rated temperature sensor.

### 9.2 Open Issues

* *All Technical Issues Resolved (`Rev 0.3`):* Clarified `20–40 °C` ambient operating range vs. `Ambient–120 °C` (`≤ 30 W`) PCB heater for Pizza (MSE PhD student), `2` onboard + `2` external identical-capability load-cell amplifier channels (`≥ HX711` `10 Hz` baseline, `≥ 100 Hz` target; `Q-22`, `Q-25`), `3× A4988` StepStick sockets + `3×` axis limit channels (`Q-22`), `≤ 10 mm/s` linear speed (`Q-23`), `XT30` `12 V` (`5 A` nom.) inlet (`Q-24`), `WebSerial` + `WebBLE` + `≤ 24 h` autonomous `microSD` logging (`Q-26`), and `10,000 THB` budget (`Q-27`).

### 9.3 Stakeholder Review & Agreement

* **Validation Review:** * Rounds 1 & 2 stakeholder and engineering inputs (`Q-01`–`Q-27`) completed (`2026-12-06`); `[INFO NEEDED: Conduct PDR walkthrough with Prof. Poramate, P'Harn, Pizza, Aon, and Lian to baseline StRS Rev 0.3]`.
* **Sign-Off Status:** `[INFO NEEDED: PDR Sign-off — Dhamdhawach Horsuwan (Project Owner) & Prof. Poramate Manoonpong (Lab PI)]`
* **Key Decisions:** * <a id="str-dec-01"></a>`STR-DEC-01`: Heating capability is specified as a *modular* subsystem ([`STR-03`](#str-03)) rather than permanently heated bed, so non-thermal users ([`STK-01`](#stk-01), [`STK-03`](#stk-03)) are not encumbered by thermal hardware or magnetic interference.
* **Baseline Artefacts:** Baseline Candidates: (1) Stakeholder Register, (2) Operational Concept & Scenarios ([`SC-01`](#sc-01)–[`SC-07`](#sc-07)), (3) Prioritized Stakeholder Needs (`STN-*`), (4) Stakeholder Requirements Specification (`STR-*`) & MOEs/MOSs.
* **Downstream Specification:** [System Requirements Specification (SyRS)](SyRS.md) · [Traceability Matrix (RTM)](RTM.md)