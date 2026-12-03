# Business Requirements Specification (BRS)

> **Generated Document:** Automatically generated from `System_Process_Design_Worksheet.md` (`Rev 0.1` (`v0.1.0-draft`)) via `scripts/generate_specs.py`. Do not edit directly—update the master worksheet and re-run the generator.

| Field | Value |
| :--- | :--- |
| **Document ID** | `CFB-BRS-001` |
| **System of Interest (SoI)** | Configurable Force Bench (CFB) |
| **Organization** | BRAIN Robotics Lab, School of Information Science and Technology (IST), VISTEC |
| **Revision** | `Rev 0.1` (`v0.1.0-draft`) |
| **Baseline Status** | Working Draft (Pre-Baseline) |
| **Author(s)** | `[INFO NEEDED: Author name(s) and role(s)]` |
| **Date** | 2026-12-03 |
| **ISO Alignment** | ISO/IEC/IEEE 29148:2018 §9.2 & ISO/IEC/IEEE 15288:2023 §6.4.1 |
| **Related Specs** | [Portal](../index.html) · [BRS](BRS.md) · [StRS](StRS.md) · [SyRS](SyRS.md) · [RTM](RTM.md) |

## Revision History

| Revision | Date | Author(s) | Baseline / Status | Summary of Changes |
| :--- | :--- | :--- | :--- | :--- |
| `Rev 0.1` | 2026-12-03 | `[INFO NEEDED: Author]` | Working Draft | Initial ISO/IEC/IEEE 15288:2023 worksheet draft from System Introduction; established traceability scheme and `[INFO NEEDED]` placeholders; enabled linked BRS/StRS/SyRS generation. |

---

## 1. Purpose, Scope & System Overview

This Business Requirements Specification (BRS) defines the strategic problem, opportunity space, preliminary life cycle concepts, and preferred solution class for the **Configurable Force Bench (CFB)**. It provides the upstream baseline for the [Stakeholder Requirements Specification (StRS)](StRS.md).

### 1.1 System Introduction

Our laboratory frequently conducts force and displacement measurements across various research initiatives, including the characterization of compliant mechanisms. The platform supports several current users and scheduled applications:

* **Sensor Calibration:** P'Harn (Postdoc), Meng (Master's student), and Gem (Intern) employ the bench to calibrate non-linear compliant force sensors using a 3-axis magnetic sensor.
* **Adhesive Evaluation:** Pizza, a researcher at VISTEC's School of Materials Science and Engineering, uses the apparatus to test heat-activated adhesives.
* **Upcoming Projects:** The system is planned for Aon’s 3-axis magnetic force sensor characterization and offers strong potential for soft robotics testing.

The demonstrated reusability of this apparatus across various projects underscores its broad utility. While specific applications demand base-module modifications—such as P’Harn’s custom fixture for evaluating the 3-axis rotational stiffness of a double spiral mechanism—the core functional requirements remain consistent:

* **Kinematic Mapping:** Integrating two linear motor-driven translation stages facilitates 2D force profiling. Introducing a rotational axis turns the 2D measurement plane, enabling complete 3D characterization of 3-axis force sensors.
* **Cost-Effective Architecture:** This motion strategy simplifies 3-axis force sensor construction by incorporating economical, single-axis load cells without sacrificing structural rigidity.
* **Automated Environmental Cycling:** Applications such as Pizza's adhesive testing require automated repetitive measurements synchronized with programmable temperature control.

As an early-stage working prototype, the physical system currently relies on off-the-shelf breakout boards and loose jumper connections. Furthermore, communicating with the Dynamixel motors necessitates an external UTD2 interface, which introduces operational complexity and compromises system reliability. The primary goal of this project is to address these operational constraints by designing and fabricating dedicated PCBs while maintaining the modularity offered by the aluminum profile frame and 3D-printed custom fixtures to accommodate various workpieces and measurement modes.

---

## 2. Organizational Context & Trade-Space Analysis

### 2.1 Organizational Strategy & Capability Gaps

* **Organizational Mission & Vision:** BRAIN Robotics Lab (IST, VISTEC) conducts experimental robotics research—including compliant mechanisms, soft robotics, and tactile/force sensing—and collaborates across VISTEC schools (e.g., School of Materials Science and Engineering). `[INFO NEEDED: Confirm official lab mission statement or grant/project strategic goals]`
* **Identified Capability Gaps:**
  1. Current force-displacement characterization relies on an ad-hoc prototype using loose jumper wires, breakout boards, and an external Dynamixel U2D2 (UTD2) adapter, causing intermittent failures, setup friction, and low repeatability across users.
  2. Multiple concurrent and upcoming research projects (sensor calibration, heat-activated adhesive testing, 3-axis magnetic sensor characterization, soft robotics) need reliable, shared, reconfigurable mechanical testing without buying separate single-purpose commercial machines.

### 2.2 Business Analysis Strategy & Enabling Systems

* **Approach:** Conduct an internal capability-gap review and SWOT/trade-space analysis based on active and planned VISTEC research use cases. Characterize life cycle concepts (acquisition, deployment, operation, support, retirement), enumerate candidate solution classes (commercial purchase, prototype hardening/redesign, external testing service, etc.), and evaluate them using a weighted multi-criteria decision matrix (cost, modularity, reliability, lead time, multi-user usability).
* **Governance / Approval:** `[INFO NEEDED: Who approves the business analysis and budget? e.g., Lab PI / Advisor]`

**Enabling Systems & Access:**
* GitHub repository (`Configurable Force Bench`) for version-controlled engineering documents and decision records.
* Lab project tracking / budget records (`[INFO NEEDED: e.g., VISTEC procurement portal, lab Notion/Google Drive, vendor catalogs]`).
* Stakeholder interview/meeting channels (lab meetings, direct consultations with P'Harn, Meng, Gem, Pizza, Aon).

### 2.3 SWOT & Trade-Space Factors

* **Strengths:** Existing working prototype validates the 2D linear + 1D rotational kinematic concept and single-axis load cell cost-saving strategy; aluminum extrusion frame and 3D-printed fixtures already prove mechanical modularity; strong in-house robotics/electronics expertise.
* **Weaknesses:** Fragile wiring (loose jumpers and breakout boards), external UTD2/U2D2 dependency, lack of standardized documentation/UI for cross-disciplinary users, unverified thermal/electrical safety during unattended automated temperature cycling.
* **Opportunities:** Serve as a shared multi-school VISTEC characterization asset (IST + MSE); accelerate publications for 4+ ongoing/planned projects; potential open-source hardware publication or replication for other labs.
* **Threats:** Downtime delaying thesis/paper deadlines; component obsolescence or long procurement lead times; safety hazards (pinch points, thermal burns/fire from heated adhesive stage) if not engineered properly.
* **Trade-Space Drivers (Cost, Effectiveness, Safety, Usability):** `[INFO NEEDED: Target budget cap in THB/USD and target completion date/semester]`

---

## 3. Business Problem, Opportunity & Success Measures

* **<a id="bma-prob-01"></a>`BMA-PROB-01` (Operational Problem):** Researchers across BRAIN Robotics Lab and collaborating VISTEC groups lack a reliable, safe, and easily reconfigurable benchtop capability for automated multi-axis (2D/3D) force-displacement and temperature-cycled characterization. Existing prototype hardware suffers from electrical unreliability, complex setup, and maintenance overhead that impede repeatable experimental data collection.
* **<a id="bma-opp-01"></a>`BMA-OPP-01` (Strategic Opportunity):** Establish a cost-effective, modular, multi-user characterization capability that accommodates diverse specimen geometries and environmental conditions (including automated thermal cycling), reducing per-project test-rig engineering time and enabling higher-throughput experimental research.
* **Critical Business Success Measures:**
  1. Reduction in experiment setup/troubleshooting time per user (`[INFO NEEDED: target metric, e.g., < 15 min fixture swap]`).
  2. Hardware/electrical uptime during automated test runs (`[INFO NEEDED: e.g., > 99% run completion without connection drop]`).
  3. Total acquisition/development cost significantly lower than commercial 3-axis testing systems (`[INFO NEEDED: budget target]`).
  4. Adoption by at least 4 distinct research projects within `[INFO NEEDED: timeframe, e.g., 6 months]`.

### 3.1 Prioritization Against Competing Needs

* **Priority Level:** High (foundational lab infrastructure supporting 4 active/upcoming researchers: P'Harn, Meng, Gem, Pizza, and Aon).
* **Comparison Against Competing Lab Needs:** `[INFO NEEDED: How does this rank against other lab equipment/research priorities in terms of funding and engineering hours?]`

---

## 4. Preliminary Life Cycle & Operational Concepts

* **Major Stakeholder Groups (Preliminary):** Lab PI / System Owner, Internal Researchers (P'Harn, Meng, Gem, Aon), External VISTEC Collaborators (Pizza / MSE), Developers/Maintainers, Lab Safety Officer.
* **Preliminary Life Cycle Concepts:**
  * *Acquisition Concept:* In-house engineering and assembly using COTS mechanical/actuator/sensor parts combined with outsourced PCB fabrication/assembly (`[INFO NEEDED: e.g., JLCPCB/PCBWay]`) and in-house 3D printing.
  * *Deployment Concept:* Benchtop installation in BRAIN Robotics Lab; shared workstation PC or user-laptop USB connection; standard lab AC power.
  * *Operational Concept (High-Level Modes):* Idle/Standby, Homing/Calibration, Manual Jog/Setup, Automated 2D/3D Force-Displacement Sweep, Automated Thermal-Cycled Adhesive Test, Fault/E-Stop.
  * *Support Concept:* Maintained by designated lab engineer/student; spare fuses, load cells, and modular 3D-printed fixtures kept on hand; versioned CAD/ECAD/software in GitHub.
  * *Retirement Concept:* Disassembly into reusable aluminum profiles, motors, and sensors; e-waste disposal of PCBs per VISTEC environmental/safety guidelines.
* **Preliminary Hazards & Vulnerabilities:** Mechanical pinch/crush hazards from motorized stages; thermal burn/fire hazard from heated adhesive stage; electrical short/overcurrent; data loss or corrupted calibration files during long runs.

---

## 5. Solution Space & Alternative Solution Class Evaluation

### 5.1 Candidate Solution Classes

* **<a id="bma-sol-01"></a>`BMA-SOL-01` (Operational Procedure Only):** Keep existing breadboard/jumper prototype and enforce strict handling SOPs and pre-run checklists.
* **<a id="bma-sol-02"></a>`BMA-SOL-02` (Commercial Off-the-Shelf System):** Procure a commercial multi-axis universal testing machine (e.g., Instron/Mark-10 + multi-axis motorized stages + environmental chamber).
* **<a id="bma-sol-03"></a>`BMA-SOL-03` (Targeted Evolution / Hardening of Existing Prototype):** Retain the proven modular aluminum profile frame, 3D-printed fixture ecosystem, single-axis load cell strategy, and Dynamixel/linear stages, while replacing loose wiring/breakouts and external UTD2 with dedicated integrated PCB(s) and standardized connectors/enclosure.
* **<a id="bma-sol-04"></a>`BMA-SOL-04` (Clean-Sheet Industrial Redesign):** Design an entirely new enclosed CNC-machined 3-axis force testing machine with industrial servo drives, PLC, and 6-axis F/T sensor.

### 5.2 Trade-Off Evaluation Matrix

| Criterion | Weight | [`BMA-SOL-01`](#bma-sol-01) (SOP Only) | [`BMA-SOL-02`](#bma-sol-02) (COTS UTM) | [`BMA-SOL-03`](#bma-sol-03) (Custom PCB + Modular Frame) | [`BMA-SOL-04`](#bma-sol-04) (Clean-Sheet Industrial) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Affordability (Cost) | 30% | 5 (Very Low Cost) | 1 (Very High Cost) | 4 (Low-Moderate Cost) | 2 (High Cost) |
| Reliability & Repeatability | 25% | 1 (Fragile jumpers) | 5 (Industrial grade) | 4 (Dedicated PCB/connectors) | 5 (Industrial grade) |
| Modularity / Reconfigurability | 20% | 3 (Frame ok, wiring fragile) | 2 (Rigid fixtures) | 5 (Alu frame + 3D print + expansion) | 3 (Less rapid to modify) |
| Development Lead Time | 15% | 5 (Immediate) | 3 (Procurement lead time) | 4 (Fast PCB/mech iteration) | 1 (Long redesign) |
| Technical Feasibility (In-House) | 10% | 5 (Trivial) | 4 (Vendor support) | 5 (Matches lab skills) | 2 (High effort) |
| **Weighted Score (out of 5.0)** | **100%** | **3.50 (Fails reliability)** | **2.75 (Fails cost/modularity)** | **4.35 (Preferred)** | **2.85 (Over-engineered)** |

### 5.3 Preferred Solution Class Selection

* **Selected Solution Class (<a id="bma-dec-01"></a>`BMA-DEC-01`):** **[`BMA-SOL-03`](#bma-sol-03) — Targeted Evolution / Hardening of Existing Prototype** (dedicated PCB(s) integrating motor bus interface, sensor conditioning, and thermal control + modular aluminum extrusion frame + 3D-printed custom fixtures).
* **Rationale:** Maximizes reuse of validated lab assets and kinematic architecture, eliminates the root causes of unreliability (loose jumpers, breakout boards, external UTD2), preserves rapid customizability for diverse research projects, and stays within academic lab budget constraints.

### 5.4 Feedback to Strategic Life Cycle Concepts

* Update preliminary acquisition and support concepts to include PCB fabrication/testing, connector standardization, firmware/software version control, and a documented fixture-interface standard so future researchers (e.g., Aon and soft robotics users) can design compatible attachments independently.

---

## 6. Governance, Decisions & Traceability

* **Key Decision Record:** * [`BMA-DEC-01`](#bma-dec-01): Selected [`BMA-SOL-03`](#bma-sol-03) over [`BMA-SOL-01`](#bma-sol-01) (unacceptable reliability), [`BMA-SOL-02`](#bma-sol-02) (prohibitive cost and poor customizability), and [`BMA-SOL-04`](#bma-sol-04) (excessive lead time and cost). Recorded in this worksheet and GitHub repository.
* **Traceability:** * [`BMA-PROB-01`](#bma-prob-01), [`BMA-OPP-01`](#bma-opp-01) → [`BMA-SOL-03`](#bma-sol-03) ([`BMA-DEC-01`](#bma-dec-01)) → traced forward to Stakeholder Needs ([`STN-01`](StRS.md#stn-01)..[`STN-08`](StRS.md#stn-08)) in Clause 6.4.2.
* **Baseline Artefacts:** * Baseline Candidate Artefacts: (1) Problem/Opportunity Statement, (2) Preliminary Life Cycle Concepts, (3) Solution Class Trade-Off Matrix & Selection Record ([`BMA-DEC-01`](#bma-dec-01)), stored under Git version control (`[INFO NEEDED: Define Git tag/baseline naming convention, e.g., v0.1-BMA-Baseline]`).
* **Next Downstream Document:** [Stakeholder Requirements Specification (StRS)](StRS.md) · [Traceability Matrix (RTM)](RTM.md)