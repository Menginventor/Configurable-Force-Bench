# Stakeholder Requirements Specification (StRS)

> **Generated Document:** Automatically generated from `System_Process_Design_Worksheet.md` (`Rev 0.1` (`v0.1.0-draft`)) via `scripts/generate_specs.py`. Do not edit directly—update the master worksheet and re-run the generator.

| Field | Value |
| :--- | :--- |
| **Document ID** | `CFB-StRS-001` |
| **System of Interest (SoI)** | Configurable Force Bench (CFB) |
| **Organization** | BRAIN Robotics Lab, School of Information Science and Technology (IST), VISTEC |
| **Revision** | `Rev 0.1` (`v0.1.0-draft`) |
| **Baseline Status** | Working Draft (Pre-Baseline) |
| **Author(s)** | `[INFO NEEDED: Author name(s) and role(s)]` |
| **Date** | 2026-12-03 |
| **ISO Alignment** | ISO/IEC/IEEE 29148:2018 §9.3 & ISO/IEC/IEEE 15288:2023 §6.4.2 |
| **Related Specs** | [Portal](../index.html) · [BRS](BRS.md) · [StRS](StRS.md) · [SyRS](SyRS.md) · [RTM](RTM.md) |

## Revision History

| Revision | Date | Author(s) | Baseline / Status | Summary of Changes |
| :--- | :--- | :--- | :--- | :--- |
| `Rev 0.1` | 2026-12-03 | `[INFO NEEDED: Author]` | Working Draft | Initial ISO/IEC/IEEE 15288:2023 worksheet draft from System Introduction; established traceability scheme and `[INFO NEEDED]` placeholders; enabled linked BRS/StRS/SyRS generation. |

---

## 1. Purpose & Scope

This Stakeholder Requirements Specification (StRS) captures the stakeholders, operational context, scenarios, constraints, prioritized needs, and validated stakeholder requirements for the **Configurable Force Bench (CFB)**. It traces upstream to the [Business Requirements Specification (BRS)](BRS.md) and downstream to the [System Requirements Specification (SyRS)](SyRS.md).

---

## 2. Stakeholder Identification & Elicitation Strategy

### 2.1 Stakeholder Register

| ID | Stakeholder / Class | Specific Representative(s) | Life Cycle Role(s) | Primary Interest |
| :--- | :--- | :--- | :--- | :--- |
| <a id="stk-01"></a>`STK-01` | Primary Users (Sensor Calibration) | P'Harn (Postdoc), Meng (MS), Gem (Intern) | Operator, End User | Accurate 2D/3D force & rotational stiffness calibration; custom fixture mounting |
| <a id="stk-02"></a>`STK-02` | Collaborating User (Materials/Adhesives) | Pizza (VISTEC MSE) | Operator, End User | Automated repetitive measurements synchronized with programmable temperature control |
| <a id="stk-03"></a>`STK-03` | Upcoming Users | Aon, Soft Robotics Researchers | Future End User | 3-axis magnetic force sensor & soft actuator characterization; easy onboarding |
| <a id="stk-04"></a>`STK-04` | System Owner / Acquirer | BRAIN Robotics Lab PI (`[INFO NEEDED: Name]`) | Acquirer, Sponsor | Budget compliance, research output, lab asset longevity, safety |
| <a id="stk-05"></a>`STK-05` | Developers & Maintainers | `[INFO NEEDED: Engineer/Student name(s)]` | Developer, Producer, Maintainer, Trainer | Clean PCB/CAD design, easy debugging, spare-parts availability, documentation |
| <a id="stk-06"></a>`STK-06` | Lab Safety & Facilities | VISTEC Lab Safety Officer / Admin | Regulator, Disposer | Electrical/thermal/mechanical safety compliance; e-waste disposal |
| <a id="stk-07"></a>`STK-07` | External Suppliers | PCB fab house, Dynamixel/sensor vendors | Supplier | Standard manufacturable designs (DFM), COTS availability |

### 2.2 Elicitation & Conflict Resolution Strategy

* **Elicitation Methods:** Structured interviews with [`STK-01`](#stk-01)–[`STK-04`](#stk-04), observation of existing prototype test runs, and review of past experimental failures (wiring disconnects, UTD2 setup issues, thermal drift).
* **Conflict Resolution:** Prioritize shared core capabilities (kinematics, force sensing, reliability) over single-user-only features; accommodate specialized needs (rotational stiffness fixture, heating module) via modular mechanical and electrical expansion interfaces.
* **Validation Approach:** Joint stakeholder review walkthrough of scenarios and requirements table prior to baseline sign-off.

---

## 3. Operational Concept & Context of Use

### 3.1 Context of Use

* The Configurable Force Bench ([`BMA-SOL-03`](BRS.md#bma-sol-03)) operates as a benchtop laboratory instrument in an indoor, climate-controlled university research laboratory (BRAIN Robotics Lab, VISTEC). Users mount a specimen or sensor under test (SUT) using either standard or 3D-printed fixtures onto the aluminum profile frame, connect the bench to a host computer via a single data interface (eliminating the external UTD2), execute manual or scripted multi-axis force/displacement/temperature profiles, and export time-synchronized data for offline analysis.

### 3.2 Operational Environment & Intended Users

* **Physical Environment:** Indoor robotics lab benchtop; ambient temperature ~20–28 °C, relative humidity ~40–70% (non-condensing); standard lab power (`220–240 VAC, 50 Hz` in Thailand); potential EMI from nearby motors/power supplies; magnetic sensor testing requires minimizing stray ferromagnetic/EMI interference near the SUT (`[INFO NEEDED: confirm magnetic shielding/clearance needs for 3-axis magnetic sensors]`).
* **Intended Users:** Graduate students, postdocs, interns, and collaborating materials-science researchers. Technical skill varies from robotics/embedded experts ([`STK-01`](#stk-01)) to non-electrical materials researchers ([`STK-02`](#stk-02)). Fatigue/unattended operation applies during long thermal cycling runs.

### 3.3 Human-System Interactions & Usability Factors

* **Physical Interactions:** Mounting/unmounting 3D-printed fixtures (tool-accessible fasteners, clear mounting datum), plugging/unplugging keyed/locking sensor and heater cables (mistake-proofing / Poka-Yoke), pressing Emergency Stop (E-Stop) button, observing status LEDs (Power, Ready, Heating/Hot, Fault).
* **Software/Cognitive Interactions:** Single-cable PC connection, intuitive GUI or documented Python API for scripting custom trajectories/thermal profiles, clear live plots and error messages, minimal onboarding time (`[INFO NEEDED: preferred host software interface — Python library, GUI, ROS2, MATLAB?]`).

---

## 4. Operational, Support & Failure Scenarios

* **<a id="sc-01"></a>SC-01 (Normal — 2D/3D Force Sensor Calibration):** Operator ([`STK-01`](#stk-01) / [`STK-03`](#stk-03)) mounts a 3-axis magnetic force sensor and probe fixture, homes the 2 linear stages and 1 rotational axis, runs an automated 3D grid indentation/loading script, and logs synchronized position, angle, reference load cell force, and SUT readings to CSV/file.
* **<a id="sc-02"></a>SC-02 (Normal — Rotational Stiffness Testing):** Operator ([`STK-01`](#stk-01), P'Harn) swaps in a custom 3D-printed double-spiral fixture onto the aluminum profile base, runs controlled displacement/rotation sweeps, and records force-displacement curves.
* **<a id="sc-03"></a>SC-03 (Normal — Automated Thermal-Cycled Adhesive Evaluation):** Operator ([`STK-02`](#stk-02), Pizza) attaches the heating module and adhesive sample, configures a programmable temperature profile + repetitive pull/shear measurement cycles, and runs the test automatically over an extended period (`[INFO NEEDED: typical test duration, e.g., 1–8 hours]`).
* **<a id="sc-04"></a>SC-04 (Support — Fixture Reconfiguration & Calibration):** Operator swaps load cell or 3D-printed fixture and performs zero/tare and known-weight calibration check.
* **<a id="sc-05"></a>SC-05 (Failure/Abuse — Over-Force / Collision):** Misconfigured script commands stage beyond mechanical limit or exceeds load cell rated capacity → system must detect limit switch / force threshold, immediately halt motion, and protect load cell and specimen.
* **<a id="sc-06"></a>SC-06 (Failure/Abuse — Thermal Runaway / Sensor Disconnect):** Thermocouple/thermistor detaches during adhesive heating → system must detect out-of-range temperature or open sensor, cut heater power immediately, and raise an alert.
* **<a id="sc-07"></a>SC-07 (Failure/Abuse — Host PC Disconnect / Power Loss):** USB cable unplugged or power lost mid-run → actuators stop safely, heater defaults OFF, and partial data logged up to failure is preserved.

---

## 5. External Interface Boundaries & Constraints

### 5.1 External Interface Boundaries

1. **Electrical Power Boundary:** Lab AC mains (`220 VAC, 50 Hz`) → external/internal DC PSU(s) supplying logic, motors, and heater.
2. **Host Computer Data Boundary:** Single USB (or Ethernet) interface between CFB Controller PCB and Host PC.
3. **Specimen / Sensor Under Test (SUT) Boundary:**
   * *Mechanical:* Standardized mounting interface on aluminum frame / stage carriage for 3D-printed fixtures.
   * *Electrical/Data (Optional):* Auxiliary I2C/SPI/ADC or sync-trigger port for reading/synchronizing external SUTs (e.g., 3-axis magnetic sensor). `[INFO NEEDED: Does the CFB PCB read the 3-axis magnetic sensor directly, or does the SUT connect separately to the host PC?]`
4. **Human-Machine Interface (HMI) Boundary:** Physical E-Stop, status indicators, and Host PC control software.
5. **Thermal / Environmental Boundary:** Heat dissipation to lab ambient air; localized thermal contact with adhesive test specimen.

### 5.2 System Constraints

* <a id="con-01"></a>`CON-01`: Must retain the modular aluminum extrusion frame and support 3D-printed custom fixtures.
* <a id="con-02"></a>`CON-02`: Must support existing Dynamixel motors **without** requiring an external UTD2/U2D2 dongle (bus transceiver integrated onto dedicated PCB). `[INFO NEEDED: Specify exact Dynamixel model(s) and protocol — TTL vs. RS-485, Protocol 1.0 vs. 2.0, voltage 12V vs. 24V]`
* <a id="con-03"></a>`CON-03`: Must use cost-effective single-axis load cell(s) rather than expensive commercial 6-axis F/T sensors. `[INFO NEEDED: Specify load cell capacity/model(s) currently used]`
* <a id="con-04"></a>`CON-04`: Must replace loose jumper wires and off-the-shelf breakout boards with dedicated custom PCB(s) and reliable connectors.
* <a id="con-05"></a>`CON-05`: Budget constraint: `[INFO NEEDED: Maximum total BOM + PCB fabrication budget]`.
* <a id="con-06"></a>`CON-06`: Schedule constraint: `[INFO NEEDED: Target delivery date / milestone dates]`.
* <a id="con-07"></a>`CON-07`: Benchtop footprint constraint: `[INFO NEEDED: Maximum bench dimensions / weight]`.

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
| <a id="str-01"></a>`STR-01` | Operational / Kinematic | The system shall provide programmable 2-axis linear translation and 1-axis rotational positioning to enable 2D and 3D force-displacement characterization. | Core measurement kinematics | [`STN-01`](#stn-01) |
| <a id="str-02"></a>`STR-02` | Force Measurement | The system shall measure applied force using an interchangeable single-axis load cell within `[INFO NEEDED: force range, e.g., 0–50 N]` and accuracy `[INFO NEEDED: e.g., ±0.5% FS]`. | Cost-effective sensing | [`STN-02`](#stn-02), [`CON-03`](#con-03) |
| <a id="str-03"></a>`STR-03` | Thermal Cycling | The system shall support a modular, programmable temperature-controlled stage synchronized with automated repetitive force-displacement cycles over `[INFO NEEDED: temp range, e.g., Ambient–150 °C]` with stability `[INFO NEEDED: ±X °C]`. | Adhesive testing | [`STN-05`](#stn-05), [`SC-03`](#sc-03) |
| <a id="str-04"></a>`STR-04` | Modularity | The system shall preserve an aluminum-profile structural frame with standardized mounting interfaces allowing users to swap 3D-printed custom fixtures in under `[INFO NEEDED: e.g., 15 minutes]`. | Multi-project adaptability | [`STN-04`](#stn-04), [`CON-01`](#con-01) |
| <a id="str-05"></a>`STR-05` | Reliability & Integration | The system shall integrate motor communication (eliminating external UTD2), sensor acquisition, and control electronics onto dedicated PCB(s) using secure, keyed connectors. | Eliminates prototype fragility | [`STN-03`](#stn-03), [`CON-02`](#con-02), [`CON-04`](#con-04) |
| <a id="str-06"></a>`STR-06` | Safety (Mechanical) | The system shall prevent stage over-travel and load-cell overload through hardware/software limits and provide a readily accessible physical Emergency Stop that immediately removes actuator power. | Critical Quality: Safety | [`STN-06`](#stn-06), [`SC-05`](#sc-05) |
| <a id="str-07"></a>`STR-07` | Safety (Thermal/Electrical) | The system shall automatically de-energize the heating element upon over-temperature, temperature-sensor fault, or controller disconnect, and provide overcurrent protection on all power rails. | Critical Quality: Safety/Health | [`STN-06`](#stn-06), [`SC-06`](#sc-06), [`SC-07`](#sc-07) |
| <a id="str-08"></a>`STR-08` | Usability & Data | The system shall provide a single-cable host interface, intuitive experiment configuration/scripting, and time-synchronized export of position, angle, force, temperature, and optional SUT data. | Critical Quality: Usability | [`STN-07`](#stn-07), [`SC-01`](#sc-01)–[`SC-03`](#sc-03) |
| <a id="str-09"></a>`STR-09` | Maintainability | The system shall be accompanied by complete assembly instructions, schematics, wiring diagrams, calibration SOP, and source code under version control. | Critical Quality: Supportability | [`STN-08`](#stn-08) |
| <a id="str-10"></a>`STR-10` | Affordability | The total incremental cost for PCB fabrication, electronics, and enclosure upgrades shall not exceed `[INFO NEEDED: budget limit]`. | Stakeholder constraint | [`STK-04`](#stk-04), [`CON-05`](#con-05) |

---

## 8. Critical Performance Measures (MOEs & MOSs)

| Measure ID | Type | Metric | Target Value | Linked Req |
| :--- | :---: | :--- | :--- | :--- |
| <a id="moe-01"></a>`MOE-01` | MOE | Multi-axis force calibration repeatability (CV or RMSE across repeated runs) | `[INFO NEEDED: e.g., < 1% FS]` | [`STR-01`](#str-01), [`STR-02`](#str-02) |
| <a id="moe-02"></a>`MOE-02` | MOE | Automated thermal-cycled test completion rate (unattended runs without fault) | `[INFO NEEDED: e.g., ≥ 99% over N cycles]` | [`STR-03`](#str-03), [`STR-05`](#str-05) |
| <a id="mos-01"></a>`MOS-01` | MOS | Mean time to reconfigure fixture & start new test | `[INFO NEEDED: e.g., ≤ 15 min]` | [`STR-04`](#str-04), [`STR-08`](#str-08) |
| <a id="mos-02"></a>`MOS-02` | MOS | Mean time to diagnose/recover from a hardware/sensor fault | `[INFO NEEDED: e.g., ≤ 30 min]` | [`STR-09`](#str-09) |
| <a id="mos-03"></a>`MOS-03` | MOS | Safety trip response (E-Stop / over-temp / over-force) | 100% pass on all fault injection tests | [`STR-06`](#str-06), [`STR-07`](#str-07) |

---

## 9. Requirements Analysis, Open Issues & Agreement

### 9.1 Quality & Consistency Audit

* *Completeness / Ambiguity Check:* [`STR-02`](#str-02), [`STR-03`](#str-03), [`STR-04`](#str-04), and [`STR-10`](#str-10) currently contain `[INFO NEEDED]` placeholders; these must be quantified before baselining to satisfy *unambiguous* and *verifiable* criteria.
* *Implementation Independence:* [`STR-05`](#str-05) references dedicated PCBs and elimination of UTD2 as explicit stakeholder-imposed constraints ([`CON-02`](#con-02), [`CON-04`](#con-04)); this is acceptable under ISO 15288 when traced to documented constraints.
* *Consistency Check:* Verify that the thermal stage ([`STR-03`](#str-03)) does not violate the thermal limits of adjacent 3D-printed PLA/PETG fixtures ([`STR-04`](#str-04)) or load cell temperature drift ([`STR-02`](#str-02)) — requires thermal isolation design.

### 9.2 Open Issues

* Open Issue #1: Quantify force range/resolution, stage travel/resolution, temperature range, and budget ([`STR-02`](#str-02), [`STR-03`](#str-03), [`STR-10`](#str-10)).
* Open Issue #2: Clarify whether 3-axis magnetic sensor ([`STK-01`](#stk-01)/[`STK-03`](#stk-03)) data acquisition is integrated into the CFB PCB or synced via trigger/PC software ([`STR-08`](#str-08)).

### 9.3 Stakeholder Review & Agreement

* **Validation Review:** * `[INFO NEEDED: Schedule review meeting with P'Harn, Meng, Gem, Pizza, Aon, and Lab PI to confirm quantitative targets in STR-01 through STR-10]`
* **Sign-Off Status:** `[INFO NEEDED: Sign-off table — Stakeholder Name, Role, Date, Status (Pending/Approved)]`
* **Key Decisions:** * <a id="str-dec-01"></a>`STR-DEC-01`: Heating capability is specified as a *modular* subsystem ([`STR-03`](#str-03)) rather than permanently heated bed, so non-thermal users ([`STK-01`](#stk-01), [`STK-03`](#stk-03)) are not encumbered by thermal hardware or magnetic interference.
* **Baseline Artefacts:** Baseline Candidates: (1) Stakeholder Register, (2) Operational Concept & Scenarios ([`SC-01`](#sc-01)–[`SC-07`](#sc-07)), (3) Prioritized Stakeholder Needs (`STN-*`), (4) Stakeholder Requirements Specification (`STR-*`) & MOEs/MOSs.
* **Downstream Specification:** [System Requirements Specification (SyRS)](SyRS.md) · [Traceability Matrix (RTM)](RTM.md)