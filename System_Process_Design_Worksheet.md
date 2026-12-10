# System Process Design Worksheet

> **Notice:** This worksheet contains system process design material adapted from ISO/IEC/IEEE 15288:2023 with exact text intended for practical exercise. Due to copyright restrictions, this document is strictly for internal use and must not be published.

| Field | Value |
| :--- | :--- |
| **Document ID** | `CFB-SE-WKS-001` |
| **System of Interest (SoI)** | Configurable Force Bench (CFB) |
| **Organization** | BRAIN Robotics Lab, School of Information Science and Technology (IST), VISTEC |
| **Revision** | `Rev 0.4` (`v0.4.0-sad-pdr`) |
| **Baseline Status** | PDR Baseline Candidate (BRS, StRS, SyRS & ISO 42010 SAD Complete) |
| **Author(s)** | Dhamdhawach Horsuwan (PhD Student, Project Owner) |
| **Date** | 2026-12-11 |
| **Applicable Standards** | ISO/IEC/IEEE 15288:2023 (Clauses 6.4.1–6.4.5); ISO/IEC/IEEE 29148:2018; ISO/IEC/IEEE 42010:2022 |

### Revision History

| Revision | Date | Author(s) | Baseline / Status | Summary of Changes |
| :--- | :--- | :--- | :--- | :--- |
| `Rev 0.1` | 2026-12-03 | Dhamdhawach Horsuwan | Working Draft | Initial ISO/IEC/IEEE 15288:2023 worksheet draft from System Introduction; established traceability scheme and `[INFO NEEDED]` placeholders; enabled linked BRS/StRS/SyRS generation. |
| `Rev 0.2` | 2026-12-05 | Dhamdhawach Horsuwan | Pre-PDR Draft | Integrated Round 1 stakeholder & engineering answers (`Q-01`–`Q-21`): governance (`Prof. Poramate Manoonpong`), `10,000 THB/set` budget target, 1-wk PDR / 1-mo build schedule, portable `2060` frame (`≤ 400×400×400 mm`, `M3`/`M5`), `150 mm` (`1 mm/rev`) linear & `±180°` rotary specs, `12 V` dual `TTL`/`RS-485` Dynamixel 2.0 bus (with `STM32` `TLV` magnetic SUT), `≥ 100 Hz` flexible load-cell architecture (`2` internal + `2` external channels), `30 W` PCB heater, `ESP32-S3` + `JST` + `EasyEDA`/`Onshape`/`JLCPCB` stack, and multi-persona host software (Python API, Python GUI, Zero-Install Web UI). |
| `Rev 0.3` | 2026-12-06 | Dhamdhawach Horsuwan | PDR Baseline Candidate | Integrated Round 2 clarifications (`Q-22`–`Q-27`) & thermal/AFE updates: confirmed `10,000 THB/set` budget, `20–40 °C` ambient operating range, Pizza's (MSE PhD student) `Ambient–120 °C` (`≤ 30 W`, `12 V`) PCB heater stage, `XT30` `12 V` (`5 A` nom.) inlet, `≤ 10 mm/s` linear speed, `2` onboard + `2` external load-cell amplifier channels of identical capability (`≥ HX711`-equivalent `10 Hz` minimum baseline, `≥ 100 Hz` target), `3× A4988` StepStick sockets + `3×` axis limit channels, `WebSerial` + `WebBLE` UI, and `≤ 24-hour` autonomous repetitive fatigue mode with onboard `microSD` logging. |
| `Rev 0.4` | 2026-12-11 | Dhamdhawach Horsuwan | PDR Baseline Candidate (SAD) | Integrated all 24 SAD & Design questionnaire inputs (`SAD-Q01`–`SAD-Q24`) per ISO/IEC/IEEE 42010:2022 & 15288:2023 (§6.4.4–6.4.5): formalized 6 stakeholder perspectives (`PERSP-01`–`06`), 6 concerns (`CONC-01`–`06`), 7 aspects (`ASP-01`–`07`), 6 viewpoints & views (`VP-01`–`06` / `VIEW-01`–`06`), 5 correspondence methods (`CM-01`–`05`), and 6 full Architecture Decision Records (`ADR-01`–`06`); generated `docs/SAD.md`, `sad.html`, and `pdf/04-sad-rev0.1.pdf`. |

### Linked Generated Specifications (Single Source of Truth)

This worksheet acts as the **master generator source** via [`scripts/generate_specs.py`](scripts/generate_specs.py). Generated specifications exclude copyrighted verbatim ISO text so they can be safely published to GitHub Pages (`docs/`):

| Spec ID | Document | ISO Reference | Generated File |
| :--- | :--- | :--- | :--- |
| `CFB-BRS-001` | Business Requirements Specification (BRS) | ISO 15288 §6.4.1 / ISO 29148 §9.2 | [docs/BRS.md](docs/BRS.md) |
| `CFB-StRS-001` | Stakeholder Requirements Specification (StRS) | ISO 15288 §6.4.2 / ISO 29148 §9.3 | [docs/StRS.md](docs/StRS.md) |
| `CFB-SyRS-001` | System Requirements Specification (SyRS / SYS) | ISO 15288 §6.4.3 / ISO 29148 §9.4 | [docs/SyRS.md](docs/SyRS.md) |
| `CFB-SAD-001` | System Architecture Description (SAD) | ISO 15288 §6.4.4–6.4.5 / ISO 42010:2022 | [docs/SAD.md](docs/SAD.md) |
| `CFB-ADR-001` | Architecture Decision Records (ADR) Log | ISO 15288 §6.4.4e / ISO 42010 §6.10 | [docs/ADR.md](docs/ADR.md) |
| `CFB-RTM-001` | Requirements Traceability Matrix & Open Items | ISO 15288 §6.4.1–6.4.5 | [docs/RTM.md](docs/RTM.md) |

---

## How to Use This Draft & Traceability Convention

* **ISO 15288 Strictness:** Every Purpose, Outcome, Activity, Task, and Note from Clauses 6.4.1–6.4.5 is preserved verbatim. Each task is followed by a **Draft Entry** tailored to the Configurable Force Bench.
* **Missing Information Markers:** Items marked with `**[INFO NEEDED: ...]**` indicate quantitative parameters, lab policies, design choices, or stakeholder inputs we need to fill in together.
* **Bi-Directional Traceability IDs:**
  * `BMA-PROB-xx` / `BMA-OPP-xx` / `BMA-SOL-xx` / `BMA-DEC-xx` — Business or Mission Analysis (6.4.1)
  * `STK-xx` / `STN-xx` / `STR-xx` / `MOE-xx` — Stakeholder Needs & Requirements (6.4.2)
  * `SYS-FUNC-xx` / `SYS-PERF-xx` / `SYS-INT-xx` / `SYS-QUAL-xx` / `SYS-CONST-xx` / `TPM-xx` — System Requirements (6.4.3)
  * `ARCH-ENT-xx` / `VP-xx` / `VIEW-xx` / `CM-xx` / `ADR-xx` — System Architecture Definition (6.4.4 & ISO 42010:2022)
  * `DES-ELM-xx` / `DES-ICD-xx` / `DES-DEC-xx` — Design Definition (6.4.5)

---

## System Introduction

Our laboratory frequently conducts force and displacement measurements across various research initiatives, including the characterization of compliant mechanisms. The platform supports several current users and scheduled applications:

* **Sensor Calibration:** P'Harn (Postdoc), Meng (Master's student), and Gem (Intern) employ the bench to calibrate non-linear compliant force sensors using a 3-axis magnetic sensor.
* **Adhesive Evaluation:** Pizza (PhD student at VISTEC's School of Materials Science and Engineering — MSE) uses the apparatus to test heat-activated adhesives up to `120 °C`.
* **Upcoming Projects:** The system is planned for Aon’s 3-axis magnetic force sensor characterization and offers strong potential for soft robotics testing.

The demonstrated reusability of this apparatus across various projects underscores its broad utility. While specific applications demand base-module modifications—such as P’Harn’s custom fixture for evaluating the 3-axis rotational stiffness of a double spiral mechanism—the core functional requirements remain consistent:

* **Kinematic Mapping:** Integrating two linear motor-driven translation stages facilitates 2D force profiling. Introducing a rotational axis turns the 2D measurement plane, enabling complete 3D characterization of 3-axis force sensors.
* **Cost-Effective Architecture:** This motion strategy simplifies 3-axis force sensor construction by incorporating economical, single-axis load cells without sacrificing structural rigidity.
* **Automated Environmental Cycling:** Applications such as Pizza's adhesive testing require automated repetitive measurements synchronized with programmable temperature control.

As an early-stage working prototype, the physical system currently relies on off-the-shelf breakout boards and loose jumper connections. Furthermore, communicating with the Dynamixel motors necessitates an external UTD2 interface, which introduces operational complexity and compromises system reliability. The primary goal of this project is to address these operational constraints by designing and fabricating dedicated PCBs while maintaining the modularity offered by the aluminum profile frame and 3D-printed custom fixtures to accommodate various workpieces and measurement modes.

---

# 6.4.1 Business or Mission Analysis Process

> **6.4.1.1 Purpose**  
> The purpose of the business or mission analysis process is to define the overall strategic problem or opportunity, characterize the solution space, and determine potential solution class(es) that can address a problem or take advantage of an opportunity.

> **6.4.1.2 Outcomes**  
> As a result of the successful performance of the business or mission analysis process:  
> a) the problem or opportunity space is defined;  
> b) the solution space is characterized;  
> c) preliminary operational concepts and other concepts in the life cycle stages are defined;  
> d) alternative solution classes are analysed;  
> e) the preferred alternative solution class(es) are selected;  
> f) enabling systems or services needed for business or mission analysis are available;  
> g) traceability of strategic problems and opportunities and the preferred alternative solution classes is established.

## a) Prepare for business or mission analysis. This activity consists of the following tasks.

### 1) Review changes to the organization strategy and concept of operations to identify potential problems and opportunities with respect to desired organization mission(s), vision, goals, and objectives.
*NOTE 1 This includes identified deficiencies or gaps in existing capabilities, systems, products, or services.*

* **Draft Entry:**
  * **Organizational Mission & Vision:** BRAIN Robotics Lab (IST, VISTEC), led by Prof. Poramate Manoonpong, conducts experimental robotics research—including compliant mechanisms, soft robotics, and tactile/force sensing—and collaborates across VISTEC schools (e.g., School of Materials Science and Engineering). While no formal standalone lab mission statement is defined specifically for support instrumentation, the Configurable Force Bench serves as shared, cross-project research infrastructure.
  * **Identified Capability Gaps:**
    1. Current force-displacement characterization relies on an ad-hoc prototype using loose jumper wires, breakout boards, and an external Dynamixel U2D2 (UTD2) adapter, causing intermittent failures, setup friction, and low repeatability across users.
    2. Multiple concurrent and upcoming research projects (sensor calibration, heat-activated adhesive testing, 3-axis magnetic sensor characterization, soft robotics) need reliable, shared, reconfigurable mechanical testing without buying separate single-purpose commercial machines.

### 2) Define the business or mission analysis strategy.
*NOTE 2 This includes the approach to be used to identify and define the problem space, characterize the solution space, and select a solution class.*

* **Draft Entry:**
  * **Approach:** Conduct an internal capability-gap review and SWOT/trade-space analysis based on active and planned VISTEC research use cases. Characterize life cycle concepts (acquisition, deployment, operation, support, retirement), enumerate candidate solution classes (commercial purchase, prototype hardening/redesign, external testing service, etc.), and evaluate them using a weighted multi-criteria decision matrix (cost, modularity, reliability, lead time, multi-user usability).
  * **Governance / Approval:** Project owned and led by **Dhamdhawach Horsuwan** (PhD Student); business analysis, budget target, and milestone baselines reviewed and approved by BRAIN Robotics Lab PI **Prof. Poramate Manoonpong**.

### 3) Identify and plan for the necessary enabling systems or services needed to support business or mission analysis.
*NOTE 3 This includes identification of requirements and interfaces for enabling systems. Enabling systems for business or mission analysis include the business systems and repositories of the Organization.*

* **Draft Entry:**
  * GitHub repository (`Configurable-Force-Bench`) for version-controlled engineering documents, generated HTML/PDF specifications, and decision records.
  * Local interactive Question Sheet & To-Do web tool (`scripts/question_server.py`) and direct stakeholder feedback consultations (P'Harn, Meng, Gem, Pizza, Aon, Lian) — no separate external project-management portal required.

### 4) Obtain or acquire access to the enabling systems or services to be used.
*NOTE 4 The validation process is used to objectively confirm that the enabling system achieves its intended use for its enabling functions.*

* **Draft Entry:**
  * GitHub repository initialized and direct stakeholder feedback channels active across BRAIN Robotics Lab (IST) and MSE collaborators.

---

## b) Define the problem or opportunity space. This activity consists of the following tasks.

### 1) Analyse the problems and opportunities in the context of relevant trade-space factors.
*NOTE 5 This analysis is focused on understanding the scope, basis, or drivers of the problems or opportunities, as opposed to the synthesis that is the focus of system analysis and decision management needed for trade-off studies. The focus here includes changes in mission requirements, business needs and opportunities, capabilities, performance improvement, or lack of existing systems, security and safety improvement, factors such as cost and effectiveness, regulation changes, user dissatisfaction, and PESTEL (political, economic, social, technological, environmental, and legal) factors. This can be accomplished through external, internal, or SWOT (strengths, weaknesses, opportunities, and threats) analyses.*  
*NOTE 6 The outputs of the analysis are considered as part of the portfolio management Decisions.*

* **Draft Entry (SWOT Analysis):**
  * **Strengths:** Existing working prototype validates the 2D linear + 1D rotational kinematic concept and single-axis load cell cost-saving strategy; `2060` aluminum extrusion frame and 3D-printed fixtures already prove mechanical modularity; strong in-house robotics/electronics expertise.
  * **Weaknesses:** Fragile wiring (loose jumpers and breakout boards), external UTD2/U2D2 dependency, lack of standardized documentation/UI for cross-disciplinary users, unverified thermal/electrical safety during unattended automated temperature cycling.
  * **Opportunities:** Serve as a compact, portable (`≤ 400 × 400 × 400 mm`), replicable multi-school VISTEC characterization asset (IST + MSE); accelerate publications for 4+ ongoing/planned projects at low unit cost (`~10,000 THB/set`).
  * **Threats:** Downtime delaying thesis/paper deadlines; component lead times; mechanical/electrical overload hazards if limit interlocks and power connectors are not engineered properly.
  * **Trade-Space Drivers (Cost, Effectiveness, Safety, Usability):** Confirmed incremental hardware/PCB/enclosure budget target of **`10,000 THB` per bench set**; rapid delivery milestones (**PDR: 1 week**, **CDR: +1 week**, **Working Bench: 1 month**, **4+ Project Adoption: within 6 months**).

### 2) Define the mission, business, or operational problem or opportunity to be addressed by a solution.
*NOTE 7 This definition includes the context, any key parameters, and critical business success measures without regard to a specific solution, since the solution can be an operational change, a change to an existing product or service, or a new system.*

* **Draft Entry (Solution-Agnostic Statement):**
  * **`BMA-PROB-01` (Operational Problem):** Researchers across BRAIN Robotics Lab and collaborating VISTEC groups lack a reliable, safe, portable, and easily reconfigurable benchtop capability for automated multi-axis (2D/3D) force-displacement and long-duration (up to `24-hour`) temperature-cycled characterization. Existing prototype hardware suffers from electrical unreliability, complex setup, and maintenance overhead that impede repeatable experimental data collection.
  * **`BMA-OPP-01` (Strategic Opportunity):** Establish a cost-effective, modular, multi-user characterization capability that accommodates diverse specimen geometries and environmental conditions (including `20–40 °C` ambient operation and autonomous `Ambient–120 °C` repetitive heat/cool-to-failure cycling), reducing per-project test-rig engineering time and enabling higher-throughput experimental research.
  * **Critical Business Success Measures:**
    1. Reduction in experiment setup and custom fixture swap time per user to **`≤ 15 min`**.
    2. Continuous standalone reliability and non-volatile data retention across **up to `24-hour`** repetitive automated test runs (fault diagnosis/recovery **`≤ 30 min`**).
    3. Total acquisition/development cost targeting **`≤ 10,000 THB per bench set`**—orders of magnitude below commercial multi-axis testing machines.
    4. Adoption by **at least 4 distinct research projects within 6 months**.

### 3) Prioritise the potential problem or opportunity against other business needs.
*NOTE 8 This task attempts to develop an understanding of the relative importance of addressing this new business need (the problem or opportunity) versus other business needs that are not part of the new solution. This is especially important when there is a limited amount of resources available.*

* **Draft Entry:**
  * **Priority Level:** **Medium (Shared Research Support Tool)** — supports 5+ active/upcoming researchers (P'Harn, Meng, Gem, Pizza, Aon, Lian) across IST and MSE.
  * **Comparison Against Competing Lab Needs:** Positioned as an enabling laboratory support tool rather than a primary core-research grant deliverable; therefore, engineering scope prioritizes lean cost (`~10,000 THB/set`), fast turnaround (`1 month` to working bench), and COTS/JLCPCB manufacturability without diverting excessive resources from primary robotics research.

---

## c) Characterize the solution space. This activity consists of the following tasks.

### 1) Define preliminary operational concepts and other life cycle concepts.
*NOTE 9 This involves the identification of major stakeholder groups such as customers, users, administrations, regulators, and system owners that are defined in the stakeholder needs and requirements definition process.*  
*NOTE 10 Preliminary life cycle concepts include preliminary acquisition concepts, preliminary deployment concepts, preliminary operational concepts, preliminary support concepts, and preliminary retirement concepts. Operational concepts include high level operational modes or states, operational scenarios, potential use cases, or usage within a proposed business strategy. These concepts enable feasibility analysis and evaluation of alternatives. These concepts are further refined within the stakeholder needs and requirements definition process.*  
*NOTE 11 The operating environment can have vulnerabilities associated with specific security threats and safety hazards. These vulnerabilities are reviewed in association with the product under development. The system and human interfaces are an element of the system assurance context and related vulnerabilities are examined in the context of mission critical threads.*

* **Draft Entry:**
  * **Major Stakeholder Groups (Preliminary):** Lab PI / System Owner (Prof. Poramate Manoonpong), Internal Researchers (P'Harn, Meng, Gem, Aon, Lian), External VISTEC Collaborators (Pizza — PhD Student, MSE), Project Owner / Developer / Maintainer (Dhamdhawach Horsuwan), Lab Safety Officer.
  * **Preliminary Life Cycle Concepts:**
    * *Acquisition Concept:* In-house ECAD (`EasyEDA`) and MCAD (`Onshape`) design combined with outsourced PCB fabrication/assembly via **`JLCPCB`**, COTS mechanical/actuator/sensor parts, and in-house 3D printing.
    * *Deployment Concept:* Portable **`≤ 400 × 400 × 400 mm`** benchtop unit operating in `20–40 °C` lab ambient conditions; powered via **`XT30` `12 V DC` (`5 A` nom.)** inlet; single USB-C / BLE browser connection to user laptop or lab PC.
    * *Operational Concept (High-Level Modes):* Idle/Standby, Homing/Calibration, Manual Jog/Setup, Automated 2D/3D Force-Displacement Sweep, Autonomous Thermal-Cycled Adhesive Fatigue Test (`Ambient–120 °C`, `≤ 24 h`), Fault/E-Stop.
    * *Support Concept:* Maintained by Dhamdhawach Horsuwan and lab contributors; hand-crimpable **`JST`** harnesses, socketed `A4988` stepper drivers, spare fuses, interchangeable load cells, and modular 3D-printed fixtures (`M3`/`M5`) kept on hand; versioned CAD/ECAD/software in GitHub.
    * *Retirement Concept:* Disassembly into reusable `2060` aluminum profiles, motors, and sensors; e-waste disposal of PCBs per VISTEC environmental/safety guidelines.
  * **Preliminary Hazards & Vulnerabilities:** Mechanical pinch/crush or load-cell overload hazards from motorized stages; **`120 °C` hot-surface contact burn, thermal runaway, or adjacent 3D-printed fixture softening** from the `30 W` PCB heater; electrical short/overcurrent; data loss during `24-hour` unattended runs.

### 2) Identify alternative solution classes that span the potential solution space.
*NOTE 12 These classes can range from simple operational changes to various system developments or modifications. The solution space can include the identification of existing assets, systems, and software products suitable for reuse, and changes in services that can address the need for operational or functional modifications. This includes deducing what potential expected services will be needed. The solution space characterization often invokes the system architecture definition process for a user architecture viewpoint resulting in architecture views (e.g. capability views, programme views, operational views, and user or human views) as proposed by ISO/IEC/IEEE 42010.*

* **Draft Entry (Candidate Solution Classes):**
  * **`BMA-SOL-01` (Operational Procedure Only):** Keep existing breadboard/jumper prototype and enforce strict handling SOPs and pre-run checklists.
  * **`BMA-SOL-02` (Commercial Off-the-Shelf System):** Procure a commercial multi-axis universal testing machine (e.g., Instron/Mark-10 + multi-axis motorized stages + environmental chamber).
  * **`BMA-SOL-03` (Targeted Evolution / Hardening of Existing Prototype):** Retain the proven modular aluminum profile frame, 3D-printed fixture ecosystem, single-axis load cell strategy, and Dynamixel/linear stages, while replacing loose wiring/breakouts and external UTD2 with dedicated integrated PCB(s) and standardized connectors/enclosure.
  * **`BMA-SOL-04` (Clean-Sheet Industrial Redesign):** Design an entirely new enclosed CNC-machined 3-axis force testing machine with industrial servo drives, PLC, and 6-axis F/T sensor.

---

## d) Evaluate alternative solution classes. This activity consists of the following tasks.

*NOTE 13 If no single system solution alternative exists from evaluation results, an SoS solution can be alternatively identified and evaluated as an alternative solution class. Further information of SoS can be found in 5.4, ISO/IEC/IEEE 21840, and ISO/IEC/IEEE 21841.*

### 1) Assess each alternative solution class.
*NOTE 14 A solution class refers to the means of achieving a solution, such as a new system, adapting or modifying an existing system, linking system elements from various systems, exercising operational considerations. Solution classes look at different approaches to providing a solution.*  
*NOTE 15 Each alternative solution class is assessed against defined criteria that are established based on the organization's strategy. Feasibility of the solution class and its capability to meet the strategic needs and requirements are key decision criteria. The portfolio management process provides some criteria to be considered.*  
*NOTE 16 The system analysis process is used to assess the value of each criterion for each alternative solution class. Structured affordability trade-offs are recommended. Including cost as a criterion aids affordability decisions. The assessment of alternatives can include modelling, simulation, analytical techniques, or expert judgement to understand the risks, feasibility, and value of the alternative solution classes.*

* **Draft Entry (Trade-Off Matrix — `[INFO NEEDED: Finalize solution-class trade-off weights at PDR; provisional weights retained]`):**

| Criterion | Weight | `BMA-SOL-01` (SOP Only) | `BMA-SOL-02` (COTS UTM) | `BMA-SOL-03` (Custom PCB + Modular Frame) | `BMA-SOL-04` (Clean-Sheet Industrial) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Affordability (Cost) | 30% | 5 (Very Low Cost) | 1 (Very High Cost) | 4 (Low-Moderate Cost) | 2 (High Cost) |
| Reliability & Repeatability | 25% | 1 (Fragile jumpers) | 5 (Industrial grade) | 4 (Dedicated PCB/connectors) | 5 (Industrial grade) |
| Modularity / Reconfigurability | 20% | 3 (Frame ok, wiring fragile) | 2 (Rigid fixtures) | 5 (Alu frame + 3D print + expansion) | 3 (Less rapid to modify) |
| Development Lead Time | 15% | 5 (Immediate) | 3 (Procurement lead time) | 4 (Fast PCB/mech iteration) | 1 (Long redesign) |
| Technical Feasibility (In-House) | 10% | 5 (Trivial) | 4 (Vendor support) | 5 (Matches lab skills) | 2 (High effort) |
| **Weighted Score (out of 5.0)** | **100%** | **3.50 (Fails reliability)** | **2.75 (Fails cost/modularity)** | **4.35 (Preferred)** | **2.85 (Over-engineered)** |

### 2) Select the preferred alternative solution class(es).
*NOTE 17 The decision management process is used to evaluate alternatives and to guide selection. Selected alternatives are validated in the context of the organization's strategy. Feedback on risks, feasibility, market factors, and alternatives is provided for use in updating the organization's Strategy.*

* **Draft Entry:**
  * **Selected Solution Class (`BMA-DEC-01`):** **`BMA-SOL-03` — Targeted Evolution / Hardening of Existing Prototype** (dedicated PCB(s) integrating motor bus interface, sensor conditioning, and thermal control + modular aluminum extrusion frame + 3D-printed custom fixtures).
  * **Rationale:** Maximizes reuse of validated lab assets and kinematic architecture, eliminates the root causes of unreliability (loose jumpers, breakout boards, external UTD2), preserves rapid customizability for diverse research projects, and stays within academic lab budget constraints.

### 3) Provide feedback to strategic level life cycle concepts to reflect the selected solution class(es).

* **Draft Entry:**
  * Update preliminary acquisition and support concepts to include PCB fabrication/testing, connector standardization, firmware/software version control, and a documented fixture-interface standard so future researchers (e.g., Aon and soft robotics users) can design compatible attachments independently.

---

## e) Manage the business or mission analysis. This activity consists of the following tasks.

### 1) Record key business or mission analysis decisions and the rationale.
*NOTE 18 Rationale includes information about major alternatives and enablers.*

* **Draft Entry:**
  * `BMA-DEC-01`: Selected `BMA-SOL-03` over `BMA-SOL-01` (unacceptable reliability), `BMA-SOL-02` (prohibitive cost and poor customizability), and `BMA-SOL-04` (excessive lead time and cost). Recorded in this worksheet and GitHub repository.

### 2) Maintain traceability of business or mission analysis and the alternative solution class(es).
*NOTE 19 Through the life cycle, bi-directional traceability is maintained between the business or mission problems and opportunities, and the preferred alternative solution classes with the organizational strategy, stakeholder needs and requirements, and system analysis results supporting decisions.*

* **Draft Entry:**
  * `BMA-PROB-01`, `BMA-OPP-01` → `BMA-SOL-03` (`BMA-DEC-01`) → traced forward to Stakeholder Needs (`STN-01`..`STN-08`) in Clause 6.4.2.

### 3) Provide key artefacts that have been selected for baselines.
*NOTE 20 The configuration management process is used to establish and maintain configuration items and baselines. The business or mission analysis process identifies candidates for the baseline, and then provides the artefacts to configuration management.*

* **Draft Entry:**
  * Baseline Candidate Artefacts: (1) Problem/Opportunity Statement, (2) Preliminary Life Cycle Concepts, (3) Solution Class Trade-Off Matrix & Selection Record (`BMA-DEC-01`), stored under Git version control using semantic revision tags (`v0.2.0-draft`, `v0.3.0-pdr`, `v1.0.0-cdr`).

---

# 6.4.2 Stakeholder Needs and Requirements Definition Process

> **6.4.2.1 Purpose**  
> The purpose of the stakeholder needs and requirements definition process is to define the stakeholder needs and requirements for a system that can provide the capabilities needed by users and other stakeholders in a defined environment. It identifies stakeholders, or stakeholder classes, involved with the system throughout its life cycle, and their needs. It analyses and transforms these needs into a common set of stakeholder requirements that express the intended interaction the system will have with its operational environment and that are the reference against which each resulting operational capability is validated. The stakeholder requirements are defined considering the context of the SoI, which includes the interoperating systems and enabling systems. This also includes consideration of laws and regulations, environmental restrictions, and ethical values.

> **6.4.2.2 Outcomes**  
> As a result of the successful performance of the stakeholder needs and requirements definition process:  
> a) stakeholders of the system are identified;  
> b) required characteristics, context of use of capabilities, operational concepts, and other life cycle concepts are defined;  
> c) constraints on a system are identified;  
> d) stakeholder needs are defined;  
> e) prioritised stakeholder needs are transformed into stakeholder requirements;  
> f) critical performance measures and quality characteristics are defined;  
> g) stakeholder agreement that their needs and expectations are reflected adequately in the requirements is achieved;  
> h) enabling systems or services needed for stakeholder needs and requirements are available;  
> i) traceability of stakeholder requirements to stakeholders and their needs is established.

## a) Prepare for stakeholder needs and requirements definition. This activity consists of the following tasks.

### 1) Identify the stakeholders who have an interest in the solution throughout its life cycle.
*NOTE 1 This includes individuals and classes of stakeholders who are users, operators, supporters, developers, producers, trainers, maintainers, disposers, acquirer and supplier organizations, parties responsible for external interfacing entities, regulatory bodies, and others who have a legitimate interest in the system solution. Where direct communication is not practicable (e.g. for consumer products and services), representatives or designated proxy stakeholders are selected.*

* **Draft Entry (Stakeholder Register):**

| ID | Stakeholder / Class | Specific Representative(s) | Life Cycle Role(s) | Primary Interest |
| :--- | :--- | :--- | :--- | :--- |
| `STK-01` | Primary Users (Sensor Calibration) | P'Harn (Postdoc), Meng (MS), Gem (Intern) | Operator, End User | Accurate 2D/3D force & rotational stiffness calibration; custom fixture mounting |
| `STK-02` | Collaborating User (Materials/Adhesives) | Pizza (PhD Student, VISTEC MSE) | Operator, End User | Autonomous `≤ 24h` repetitive adhesive measurements synchronized with `Ambient–120 °C` temperature control via zero-install Web UI |
| `STK-03` | Upcoming & Additional Lab Users | Aon, Lian, Soft Robotics Researchers | End User | 3-axis magnetic force sensor (`TLV`/`STM32`) & soft actuator characterization; Python API (Aon) & Python GUI (Lian) |
| `STK-04` | System Owner / Acquirer | Prof. Poramate Manoonpong (BRAIN Robotics Lab PI) | Acquirer, Sponsor | Budget compliance (`~10,000 THB/set`), research output, lab asset longevity, safety |
| `STK-05` | Project Owner, Developer & Maintainer | Dhamdhawach Horsuwan (PhD Student) | Project Owner, Developer, Producer, Maintainer, Trainer | Clean `EasyEDA`/`Onshape` design, `JST` hand-crimp serviceability, fast 1-month build, documentation |
| `STK-06` | Lab Safety & Facilities | VISTEC Lab Safety Officer / Admin | Regulator, Disposer | Electrical/thermal/mechanical safety compliance; e-waste disposal |
| `STK-07` | External Suppliers | `JLCPCB` (PCB fab), Dynamixel & sensor vendors | Supplier | Standard manufacturable designs (DFM), COTS availability |

### 2) Define the stakeholder needs and requirements definition strategy.
*NOTE 2 Some stakeholders have interests that oppose the system or oppose each other. When the stakeholder interests oppose each other, but do not oppose the system, this process is intended to gain consensus among the stakeholder classes to establish a common set of acceptable requirements. The intent or desires of those that oppose the system, or detractors of the system, are addressed through the risk management process, threat analyses of the system analysis process, or the system requirements for security, adaptability, or resilience. In this case, the stakeholder needs are not satisfied, but rather addressed in a manner to help ensure system assurance and integrity if actions from the detractors are encountered.*

* **Draft Entry:**
  * **Elicitation Methods:** Direct stakeholder consultations and structured Q&A with `STK-01`–`STK-05`, observation of existing prototype test runs, and review of past experimental friction (loose jumper disconnects, UTD2 setup overhead, software setup preferences).
  * **Conflict Resolution:** Prioritize shared core capabilities (kinematics, flexible force sensing, electrical reliability) over single-user-only hardware; accommodate specialized needs (rotational stiffness fixture, `30 W` PCB heating module, Python API vs. Python GUI vs. zero-install Web UI) via modular hardware interfaces and a multi-tier software stack.
  * **Validation Approach:** Joint stakeholder walkthrough of scenarios, requirements, and generated web/PDF specifications prior to PDR baseline sign-off.

### 3) Identify and plan for the necessary enabling systems or services needed to support stakeholder needs and requirements definition.
*NOTE 3 This includes identification of requirements and interfaces for the enabling systems. Enabling systems for stakeholder needs and requirements definition include tools for facilitation and requirements Management.*

* **Draft Entry:**
  * Markdown/GitHub-based requirements repository (`System_Process_Design_Worksheet.md`), automated specification portal (`BRS`, `StRS`, `SyRS`, `RTM`), and local Question Sheet web server (`scripts/question_server.py`) for direct stakeholder feedback.

### 4) Obtain or acquire access to the enabling systems or services to be used.
*NOTE 4 The validation process is used to objectively confirm that the enabling system achieves its intended use for its enabling functions.*

* **Draft Entry:**
  * Repository, web documentation portal, and direct stakeholder feedback workflow active and accessible to all participating lab members.

---

## b) Develop the operational concept and other life cycle concepts. This activity consists of the following tasks.

*NOTE 5 Other life cycle concepts can include acquisition concepts, deployment concepts, support concepts, security concepts, and retirement concepts. In this activity, the preliminary life cycle concepts defined within the business or mission analysis process are further developed in the context of specific stakeholder needs, as associated scenarios and interactions are defined. More information on operational concepts can be found in ISO/IEC/IEEE 29148:2018, Clauses 5 and 6; and an annotated outline for a system operational concept is provided in ISO/IEC/IEEE 29148:2018, Annex A.*

### 1) Define context of use within the concept of operations, the preliminary life cycle concepts, and the preferred solution class(es).
*NOTE 6 Context of use is often captured using a context of use description (ISO/IEC 25063). Preliminary life cycle concepts and preferred alternative solution class(es) are developed by the business or mission analysis process.*

* **Draft Entry:**
  * The Configurable Force Bench (`BMA-SOL-03`) operates as a compact, portable (`≤ 400 × 400 × 400 mm`) benchtop laboratory instrument in an indoor, climate-controlled university research laboratory (BRAIN Robotics Lab, VISTEC). Users mount a specimen or sensor under test (SUT) using standard or 3D-printed fixtures (`M3`/`M5` fasteners) onto the `2060` aluminum profile frame, connect the bench to a host computer via USB-C (or browser Web UI, eliminating the external UTD2), execute manual or scripted multi-axis force/displacement/temperature profiles via Python API, Python GUI, or Web UI, and export time-synchronized data for offline analysis.

### 2) Define the context of use and a set of scenarios (or use cases) to identify all required capabilities that correspond to anticipated operational concepts and other life cycle concepts.
*NOTE 7 Scenarios are used to analyse the operation of the system in its intended environment to identify additional needs or requirements that possibly have not been explicitly identified by any of the stakeholders, e.g. legal, regulatory, and social obligations. The context of use of the system is identified and analysed, including the activities that users perform to achieve system objectives, the relevant characteristics of the end users of the system (e.g. expected training, degree of fatigue), the physical environment (e.g. available light, temperature), and any equipment to be used (e.g. protective or communication equipment).*  
*NOTE 8 These scenarios often motivate updates to the operational or other life cycle concepts. Abuse and failure scenarios highlight the need for additional functional requirements (or more specific derived requirements) to mitigate risks that are identified in the abuse or failure scenarios.*

* **Draft Entry (Operational, Support, and Failure/Abuse Scenarios):**
  * **SC-01 (Normal — 2D/3D Force Sensor Calibration):** Operator (`STK-01` / `STK-03`) mounts an `STM32`-based `TLV` 3-axis magnetic force sensor (connected via `Dynamixel 2.0` `TTL` or `RS-485`) and probe fixture, homes the 2 linear stages (`150 mm`, `≤ 10 mm/s`) and 1 rotational axis (`±180°`) via the 3 dedicated limit-switch channels, runs an automated 3D grid indentation/loading script, and logs synchronized position, angle, reference load cell force (`10–100 Hz`), and SUT readings to CSV/file.
  * **SC-02 (Normal — Rotational Stiffness Testing):** Operator (`STK-01`, P'Harn) swaps in a custom 3D-printed double-spiral fixture (`≤ 15 min` swap using `M3`/`M5` mounts) onto the `2060` aluminum profile base, runs controlled displacement/rotation sweeps (via `12 V` Dynamixel or `A4988` StepStick stepper stage), and records force-displacement curves.
  * **SC-03 (Normal — Autonomous 24-Hour Repetitive Thermal-Adhesive Fatigue Test):** Operator (`STK-02`, Pizza — PhD student, MSE) attaches the `≤ 30 W` PCB heating module and adhesive specimen, connects via the zero-install **WebSerial (USB-C) or WebBLE** browser UI, configures a repetitive heat-up (**`Ambient (20–40 °C) to 120 °C`**), cool-down, and pull/shear loading cycle **until adhesive failure (up to `24 hours` per sample)**, and starts autonomous execution on the `ESP32-S3` with continuous non-volatile cycle logging to onboard `microSD`/flash.
  * **SC-04 (Support — Fixture Reconfiguration & Calibration):** Operator swaps an interchangeable single-axis load cell (on any of the 2 onboard or 2 external load-cell amplifier channels) or 3D-printed fixture and performs software zero/tare and known-weight calibration check.
  * **SC-05 (Failure/Abuse — Over-Force / Collision):** Misconfigured script commands stage beyond mechanical limit or reaches `100%` of the configured load cell rated capacity → system detects one of the 3 axis limit switches or force threshold, immediately halts motion, and protects load cell and specimen.
  * **SC-06 (Failure/Abuse — Thermal Runaway / Sensor Disconnect):** Thermistor/active-thermistor detaches or exceeds the **`> 125–135 °C` over-temperature safety threshold** during `120 °C` adhesive heating → system detects out-of-range temperature or open sensor, cuts `30 W` PCB heater power immediately, illuminates fault/hot warning, and raises an alert.
  * **SC-07 (Failure/Abuse — Host PC Disconnect / Power Loss During Long Run):** If a browser tab closes or USB/BLE disconnects mid-way through a `24-hour` autonomous repetitive test, `ESP32-S3` continues safe autonomous execution and logs to onboard `microSD`/flash; if `12 V` power is lost or interactive jog connection drops, actuators stop safely, heater defaults OFF, and all previously completed cycle logs remain preserved in non-volatile storage.

### 3) Characterize the operational environment and the intended users.

* **Draft Entry:**
  * **Physical Environment:** Indoor/tropical university laboratory benchtop with an **ambient operating temperature range of `20–40 °C`** and relative humidity ~40–70% (non-condensing); lab mains (`220–240 VAC, 50 Hz`) stepped down externally to `12 V DC` (`5 A` nominal) via **`XT30`** inlet (with optional barrel-jack adapter). The `TLV` 3-axis magnetic sensor SUT communicates digitally via `STM32` over `Dynamixel 2.0` (`TTL`/`RS-485`) with no special external EMI/magnetic shielding clearance mandated beyond standard fixture separation.
  * **Intended Users:** PhD/Master's students, postdocs, and interns across IST and MSE (including Pizza, PhD student in MSE). Workflow preferences span Python scripting (`STK-03` Aon), Python desktop GUI (`STK-03` Lian), and zero-install **WebSerial / WebBLE** browser UI with unattended `≤ 24-hour` repetitive test operation (`STK-02` Pizza).

### 4) Identify interactions between users and the system and the factors affecting the interactions.
*NOTE 9 Usability requirements take into account human capabilities and skills limitations. Where possible, applicable standards, e.g. ISO 9241-210, and accepted professional practices are used to define: a) physical, mental, and learned capabilities; b) workplace, environment, and facilities, including other equipment in the context of use; c) normal, unusual, and emergency conditions; d) operator and user recruitment, training, and culture.*  
*NOTE 10 If usability is important, usability requirements are planned, specified, and implemented through the life cycle processes. Further information on human-system issues can be found in ISO TS 18152 and information on usability in ISO/IEC TR 25060.*

* **Draft Entry:**
  * **Physical Interactions:** Relocating the portable `≤ 400 × 400 × 400 mm` bench; mounting/unmounting 3D-printed fixtures (`M3`/`M5` fasteners, `≤ 15 min` swap); plugging `12 V` power into the polarized **`XT30`** inlet; plugging/unplugging keyed, hand-crimpable `JST` sensor, stepper/Dynamixel actuator, 3-axis limit-switch, and `30 W` (`120 °C`) heater cables; inserting/removing `microSD` card or syncing logs; pressing the physical Emergency Stop (E-Stop) button; observing status LEDs (Power, Ready, **Hot Surface `> 50 °C`**, Fault).
  * **Software/Cognitive Interactions:** Multi-modal host access tailored to each researcher persona: (1) **Python API** for custom scripted experiments (Aon), (2) **Python Desktop GUI** for interactive bench operation and plotting (Lian), and (3) **Zero-Install Browser Web UI over WebSerial (USB-C) or WebBLE** supporting start/monitor/download of `≤ 24-hour` autonomous repetitive tests (Pizza).

### 5) Identify all interface boundaries across which the SoI interacts with external systems.
*NOTE 11 Identifying the interactions between the SoI and the interfacing, enabling, and interoperating systems is helpful for identifying interface boundaries (also see 5.2.3).*

* **Draft Entry (External Interface Boundaries):**
  1. **Electrical Power Boundary:** `12 V DC` (`5 A` nominal) input via polarized **`XT30`** connector (with optional `XT30`-to-barrel-jack adapter) supplying logic, `12 V` Dynamixel/stepper actuators, and `≤ 30 W` PCB heater.
  2. **Host Computer / Client Data Boundary:** Single USB-C cable (`USB-CDC` / `WebSerial`) and **`ESP32-S3` Bluetooth Low Energy (`WebBLE`)** wireless link between CFB Controller PCB and Host PC/browser.
  3. **Specimen / Sensor Under Test (SUT) Boundary:**
     * *Mechanical:* Standardized `M3` / `M5` mounting pattern on the `2060` aluminum extrusion frame and stage carriages.
     * *Electrical/Data:* Onboard **dual `TTL` and `RS-485` Dynamixel 2.0 buses** directly interface with `STM32`-based `TLV` 3-axis magnetic sensor SUTs alongside actuators, supplemented by **2 external load-cell amplifier module ports** matching the 2 onboard channels.
  4. **Human-Machine Interface (HMI) Boundary:** Physical E-Stop, status/hot-surface indicators, `microSD` non-volatile log media, and multi-persona Host Software (Python API, Python GUI, Zero-Install WebSerial/WebBLE UI).
  5. **Thermal / Environmental Boundary:** **`20–40 °C` ambient operating range**; localized **`Ambient–120 °C` (`≤ 30 W`)** conductive heating and ambient cool-down cycles at Pizza's adhesive test stage over up to `24 hours` per sample.

### 6) Identify the constraints on a system solution.
*NOTE 12 These result from: — instances or areas of stakeholder-defined solution; — implementation decisions made elsewhere in the system structure; — required use of defined enabling, legacy, or interfacing systems or system elements, resources and staff; or — stakeholder defined affordability objectives. Include those that are unavoidable consequences of existing agreements, management decisions, and technical decisions.*

* **Draft Entry (Constraints):**
  * `CON-01`: Must retain a modular **`2060` aluminum extrusion** frame and support 3D-printed custom fixtures using **`M3` and `M5`** fasteners.
  * `CON-02`: Must support **both `12 V` Dynamixel** actuators (**`Half-Duplex TTL` and `RS-485`**, eliminating external UTD2) **and `3-channel` stepper motors** (**`3× A4988`-compatible StepStick sockets**) plus **`3` dedicated limit-switch channels (1 per axis)** on the custom PCB.
  * `CON-03`: Must use interchangeable single-axis load cells across **2 onboard and 2 external load-cell amplifier channels** of identical specification (**at least `HX711`-equivalent `≥ 10 Hz` minimum baseline, aiming for `≥ 100 Hz`**) rather than expensive commercial 6-axis F/T sensors.
  * `CON-04`: Must replace loose jumper wires and off-the-shelf breakout boards with dedicated custom PCB(s) (`EasyEDA` / `JLCPCB`), **`XT30`** `12 V` power inlet, and hand-crimpable **`JST`** signal/motor connectors.
  * `CON-05`: Budget constraint: Confirmed target **`≤ 10,000 THB per bench set`** for custom PCB fabrication, electronics, connectors, and enclosure.
  * `CON-06`: Schedule constraint: **PDR in 1 week**, **CDR in +1 week (Week 2)**, **working bench in 1 month**, and **adoption across 4+ projects within 6 months**.
  * `CON-07`: Portability & footprint constraint: Maximum overall dimensions **`≤ 400 × 400 × 400 mm` (`40 × 40 × 40 cm` cube)** optimized for benchtop portability.

---

## c) Define stakeholder needs. This activity consists of the following tasks.

### 1) Identify stakeholder needs within the constraints imposed by the life cycle concepts.
*NOTE 13 Identification of stakeholder needs includes elicitation of needs, wants, desires, expectations, and perceived constraints of identified stakeholders; identification of implicit stakeholder needs based on domain knowledge and context understanding; and documented gaps from previous activities. Needs often include measures of effectiveness (further information can be found in ISO/IEC/IEEE 24748-2) and identification of critical operational issues. Functional analysis is often used to aid the elicitation of needs. Quality characteristics of the quality model in ISO/IEC 25010 and quality model application to requirements analysis in ISO/IEC 25030 are also useful to elicit and identify quality characteristics requirements, which are often implicit stakeholder needs. Additionally, the needs can also include considerations for the SoI to interact with other systems as it participates in a system of systems (further information can be found in ISO/IEC/IEEE 21839).*  
*NOTE 14 Based on analysis of the impact of adverse or hostile stakeholders, constraints are derived that can mitigate risk.*

### 2) Prioritise and down-select needs.
*NOTE 15 The decision management process is typically used to support prioritization. The system analysis process is used to analyse needs for feasibility or other factors.*

### 3) Record the stakeholder needs and rationale.
*NOTE 16 Needs concentrate on system purpose and behaviour, and are described in the context of the operational environment and conditions. It is useful to trace needs to their sources and rationale.*  
*NOTE 17 It is good practice to review needs for format and quality.*

* **Draft Entry (Combined Stakeholder Needs Table — Tasks c.1, c.2, c.3):**

| Need ID | Priority | Source | Stakeholder Need Statement | Rationale | Trace to 6.4.1 |
| :--- | :---: | :--- | :--- | :--- | :--- |
| `STN-01` | Must | `STK-01`, `STK-03` | Conduct repeatable 2D linear force-displacement mapping and 3D multi-axis characterization via an added rotational axis. | Core capability for compliant mechanisms, 3-axis magnetic sensors, and soft robotics. | `BMA-OPP-01` |
| `STN-02` | Must | `STK-01`, `STK-04` | Measure multi-axis force profiles accurately using economical single-axis load cell(s) with high structural rigidity. | Controls cost while preserving measurement fidelity. | `BMA-SOL-03` |
| `STN-03` | Must | `STK-01`–`STK-05` | Operate reliably without loose wiring, breakout-board disconnects, or external UTD2 adapters. | Eliminates primary root cause of downtime and setup friction in current prototype. | `BMA-PROB-01` |
| `STN-04` | Must | `STK-01`, `STK-02`, `STK-03` | Rapidly reconfigure fixtures and modules on the aluminum frame for diverse specimens (e.g., double spiral, adhesives, soft actuators). | Enables multi-project sharing across IST and MSE. | `BMA-OPP-01` |
| `STN-05` | Must | `STK-02` | Automate repetitive force measurements synchronized with programmable temperature control for heat-activated adhesives. | Essential for Pizza's MSE adhesive characterization. | `BMA-OPP-01` |
| `STN-06` | Must | `STK-04`, `STK-06` | Ensure mechanical, electrical, and thermal safety during both attended and unattended automated tests. | Prevents user injury, lab fire hazards, and load-cell/specimen damage. | `BMA-PROB-01` |
| `STN-07` | Should | `STK-01`–`STK-03` | Provide clean, time-synchronized data logging and an accessible control/scripting interface for non-robotics users. | Reduces onboarding effort and data post-processing errors. | `BMA-OPP-01` |
| `STN-08` | Should | `STK-05` | Be easy to assemble, troubleshoot, calibrate, and maintain with documented schematics, BOM, and spare parts. | Ensures long-term lab sustainability as students graduate. | `BMA-SOL-03` |

---

## d) Transform stakeholder needs into stakeholder requirements. This activity consists of the following tasks.

### 1) Identify the stakeholder requirements and functions that relate to critical quality characteristics, such as assurance, safety, security, environment, or health.
*NOTE 18–21: ISO/IEC/IEEE 15026 (assurance), IEC 61508 (safety), security, ISO/IEC 25030 (quality in use).*

### 2) Define stakeholder requirements, consistent with life cycle concepts, scenarios, interactions, constraints, critical quality characteristics, and SoS considerations.
*NOTE 22–25: ISO/IEC/IEEE 29148:2018 Clauses 5, 6, 8, 9; baseline & traceability.*

* **Draft Entry (Stakeholder Requirements Specification — Tasks d.1 & d.2):**

| Req ID | Category | Stakeholder Requirement ("The system shall...") | Rationale / Critical Quality | Traces To |
| :--- | :--- | :--- | :--- | :--- |
| `STR-01` | Operational / Kinematic | The system shall provide programmable 2-axis linear translation (`150 mm` per axis, `≤ 10 mm/s`) and 1-axis rotational positioning (`±180°`) supporting `12 V` Dynamixel and `3-axis` stepper actuation with 3 dedicated limit-switch channels. | Core measurement kinematics | `STN-01`, `CON-02` |
| `STR-02` | Force Measurement | The system shall measure applied force using interchangeable, user-calibrated single-axis load cells across **2 onboard and 2 external load-cell amplifier channels** of identical capability, providing **at least `HX711`-equivalent (`≥ 10 Hz`) baseline performance** and targeting **`≥ 100 Hz` sampling** on all channels. | Cost-effective, modular sensing | `STN-02`, `CON-03` |
| `STR-03` | Thermal & Fatigue Cycling | The system shall support a modular **`Ambient (20–40 °C) to 120 °C`** (`≤ 30 W` PCB heater + high-temperature thermistor) stage synchronized with autonomous repetitive heat/cool/force-displacement cycles **up to `24 hours` per sample until adhesive failure**. | Adhesive fatigue testing (Pizza, MSE) | `STN-05`, `SC-03` |
| `STR-04` | Modularity & Portability | The system shall preserve a portable `2060` aluminum-profile structural frame (`≤ 400 × 400 × 400 mm`) with standardized `M3`/`M5` mounting interfaces allowing users to swap 3D-printed custom fixtures in `≤ 15 minutes`. | Multi-project adaptability | `STN-04`, `CON-01`, `CON-07` |
| `STR-05` | Reliability & Integration | The system shall integrate `12 V` (`XT30`) power, dual `TTL`/`RS-485` Dynamixel 2.0, `3×` StepStick (`A4988`) sockets, `2×` onboard load-cell AFEs, and `ESP32-S3` control electronics onto dedicated PCB(s) with hand-crimpable `JST` connectors. | Eliminates prototype fragility | `STN-03`, `CON-02`, `CON-04` |
| `STR-06` | Safety (Mechanical) | The system shall prevent stage over-travel (via 3 axis limit switches) and load-cell overload (`100%` of configured rated capacity) and provide a physical Emergency Stop that immediately removes actuator power. | Critical Quality: Safety | `STN-06`, `SC-05` |
| `STR-07` | Safety (Thermal/Electrical) | The system shall automatically de-energize the `30 W` (`120 °C`) PCB heating element upon over-temperature (`> 125–135 °C` safety cutoff), sensor fault, or power fault, provide hot-surface warning (`> 50 °C`), and protect all power rails against overcurrent. | Critical Quality: Safety/Health | `STN-06`, `SC-06`, `SC-07` |
| `STR-08` | Usability & Data Persistence | The system shall provide Python API (Aon), Python Desktop GUI (Lian), and zero-install **WebSerial / WebBLE** Web UI (Pizza), plus onboard non-volatile logging (`microSD`/flash) ensuring zero data loss across `≤ 24-hour` repetitive runs. | Critical Quality: Usability & Reliability | `STN-07`, `SC-01`–`SC-03`, `SC-07` |
| `STR-09` | Maintainability | The system shall be accompanied by complete assembly instructions, `EasyEDA` schematics, `Onshape` CAD templates, `JST`/`XT30` wiring diagrams, calibration SOP, and source code under version control, enabling fault recovery in `≤ 30 minutes`. | Critical Quality: Supportability | `STN-08` |
| `STR-10` | Affordability | The total incremental cost per bench set for PCB fabrication (`JLCPCB`), electronics, connectors, and enclosure upgrades shall not exceed **`10,000 THB`**. | Stakeholder constraint | `STK-04`, `CON-05` |

---

## e) Analyse stakeholder needs and requirements. This activity consists of the following tasks.

### 1) Analyse the complete set of stakeholder requirements.
*NOTE 26–27: Check ISO/IEC/IEEE 29148 individual characteristics (necessary, implementation-independent, unambiguous, complete, singular, achievable, verifiable, conforming) and set characteristics (complete, consistent, feasible/affordable, bounded).*

* **Draft Entry (Quality Audit):**
  * *Completeness / Ambiguity Check:* All 10 stakeholder requirements (`STR-01`–`STR-10`) are fully quantified and bounded in `Rev 0.3` (`20–40 °C` ambient operating range, `150 mm` / `≤ 10 mm/s` / `±180°` kinematics, `3×` limit switches, `2` onboard + `2` external uniform load-cell AFE channels with `≥ HX711` `10 Hz` baseline and `≥ 100 Hz` target, `Ambient–120 °C` `30 W` heater up to `24 h` per sample, `≤ 15 min` fixture swap, `≤ 30 min` fault recovery, `10,000 THB/set` budget).
  * *Implementation Independence:* `STR-05`, `STR-08`, and `STR-09` capture explicit stakeholder-imposed platform constraints (`ESP32-S3`, `TTL`/`RS-485` + `A4988` sockets, `XT30`/`JST`, `WebSerial`/`WebBLE`) traced to `CON-02`–`CON-04`.
  * *Thermal & Mechanical Consistency Check:* Because Pizza's PCB heater reaches **`120 °C`** (`STR-03`), standard 3D-printed **`PLA` (`T_g ≈ 60 °C`) and `PETG` (`T_g ≈ 80 °C`)** fixtures (`STR-04`) would soften if directly contacting the heater, and heat conduction would cause load-cell zero-drift (`STR-02`). **Mandatory Design Allocation:** `DES-ELM-03` must use high-temperature thermal-insulating standoffs (`PEEK`, `PTFE`, `FR-4` fiberglass, ceramic, or mica) between the `120 °C` PCB heater and any 3D-printed mounts or load cells, plus a `≥ 150 °C`-rated temperature sensor.

### 2) Define critical performance measures and quality characteristics that enable the assessment of technical achievement.
*NOTE 28: Measures of Effectiveness (MOEs) and Measures of Suitability (MOSs); ISO/IEC/IEEE 15939, INCOSE-TP-2003-020-01, ISO/IEC 25000.*

* **Draft Entry (MOEs & MOSs):**

| Measure ID | Type | Metric | Target Value | Linked Req |
| :--- | :---: | :--- | :--- | :--- |
| `MOE-01` | MOE | Multi-axis force calibration repeatability (RMSE across repeated runs) | Sensor-dependent (calibrated to installed load cell & SUT) | `STR-01`, `STR-02` |
| `MOE-02` | MOE | Autonomous `Ambient–120 °C` repetitive adhesive test completion & data retention (`≤ 24 h`/sample) | `100%` cycle-log retention over `≤ 24 h` continuous heat/cool-to-failure runs | `STR-03`, `STR-05`, `STR-08` |
| `MOS-01` | MOS | Mean time to reconfigure 3D-printed fixture & start new test | `≤ 15 min` | `STR-04`, `STR-08` |
| `MOS-02` | MOS | Mean time to diagnose/recover from a hardware/sensor/connector fault | `≤ 30 min` | `STR-09` |
| `MOS-03` | MOS | Safety trip response (E-Stop / `> 125–135 °C` over-temp / `100%` load-cell overload / 3-axis limits) | 100% pass on all fault injection tests | `STR-06`, `STR-07` |

### 3) Feed back the analysed requirements to applicable stakeholders to validate that their needs and expectations have been adequately captured and expressed.

* **Draft Entry:**
  * Rounds 1 & 2 stakeholder and engineering inputs (`Q-01`–`Q-27`) completed (`2026-12-06`); `[INFO NEEDED: Conduct PDR walkthrough with Prof. Poramate, P'Harn, Pizza, Aon, and Lian to baseline StRS Rev 0.3]`.

### 4) Resolve stakeholder requirements issues.
*NOTE 29: Resolve requirements violating individual or set characteristics.*

* **Draft Entry:**
  * *All Technical Issues Resolved (`Rev 0.3`):* Clarified `20–40 °C` ambient operating range vs. `Ambient–120 °C` (`≤ 30 W`) PCB heater for Pizza (MSE PhD student), `2` onboard + `2` external identical-capability load-cell amplifier channels (`≥ HX711` `10 Hz` baseline, `≥ 100 Hz` target; `Q-22`, `Q-25`), `3× A4988` StepStick sockets + `3×` axis limit channels (`Q-22`), `≤ 10 mm/s` linear speed (`Q-23`), `XT30` `12 V` (`5 A` nom.) inlet (`Q-24`), `WebSerial` + `WebBLE` + `≤ 24 h` autonomous `microSD` logging (`Q-26`), and `10,000 THB` budget (`Q-27`).

---

## f) Manage the stakeholder needs and requirements definition. This activity consists of the following tasks.

### 1) Obtain explicit agreement on the stakeholder requirements.
*NOTE 30: Confirm requirements meet needs, are comprehensible, and conflict resolution preserved intent.*

* **Draft Entry:** `[INFO NEEDED: PDR Sign-off — Dhamdhawach Horsuwan (Project Owner) & Prof. Poramate Manoonpong (Lab PI)]`

### 2) Record key stakeholder requirements decisions and the rationale.
*NOTE 31: Rationale includes major alternatives and enablers.*

* **Draft Entry:**
  * `STR-DEC-01`: Heating capability is specified as a *modular* subsystem (`STR-03`) rather than permanently heated bed, so non-thermal users (`STK-01`, `STK-03`) are not encumbered by thermal hardware or magnetic interference.

### 3) Maintain traceability of stakeholder needs and requirements.
*NOTE 32: Bi-directional traceability between stakeholders, organizational strategy, BMA problems/opportunities, stakeholder needs, and stakeholder requirements.*

* **Draft Entry:** Maintained via IDs `BMA-*` ↔ `STK-*` ↔ `STN-*` ↔ `STR-*` in this document (to be consolidated in a Requirements Traceability Matrix once finalized).

### 4) Provide key artefacts that have been selected for baselines.
*NOTE 33: Typical baselined artefacts: stakeholder needs, stakeholder requirements, and operational concept.*

* **Draft Entry:** Baseline Candidates: (1) Stakeholder Register, (2) Operational Concept & Scenarios (`SC-01`–`SC-07`), (3) Prioritized Stakeholder Needs (`STN-*`), (4) Stakeholder Requirements Specification (`STR-*`) & MOEs/MOSs.

---

# 6.4.3 System Requirements Definition Process

> **6.4.3.1 Purpose**  
> The purpose of the system requirements definition process is to transform the stakeholder, user oriented view of desired capabilities into a technical view of a solution that meets the operational needs of the user. This process creates a set of measurable system requirements that specify, from the supplier’s perspective, what characteristics, attributes, and functional and performance requirements the system is to possess, to satisfy stakeholder requirements. As far as constraints permit, the requirements should not imply any specific implementation.

> **6.4.3.2 Outcomes**  
> As a result of the successful performance of the system requirements definition process:  
> a) the system description, including system external interfaces, functions, and boundaries, for a system solution is defined;  
> b) system requirements (functional, performance, process, quality, and interface) and design constraints are defined;  
> c) critical performance measures are defined;  
> d) the system requirements are analysed;  
> e) enabling systems or services needed for system requirements definition are available;  
> f) traceability of system requirements to stakeholder requirements is developed.

## a) Prepare for system requirements definition. This activity consists of the following tasks.

### 1) Define the functional boundary of the system in terms of the behaviour and properties to be provided.
*NOTE 1–2: Mechanical, electrical, mass, thermal, data, and procedural flows at the SoI boundary; evaluation of alternative boundaries.*

* **Draft Entry (SoI Boundary Definition):**
  * **Inside SoI (Configurable Force Bench):** Portable `2060` aluminum extrusion frame (`≤ 400 × 400 × 400 mm`), 2-axis linear leadscrew stages (`150 mm`, `1 mm/rev`, `≤ 10 mm/s`) + 1-axis rotational stage (`±180°`) + 3 axis limit switches, interchangeable single-axis load cell assembly (`2` onboard + `2` external load-cell amplifier channels of identical `≥ HX711`-equivalent capability), modular **`Ambient–120 °C` (`≤ 30 W`)** PCB heating stage with thermal standoffs, custom `ESP32-S3` Controller PCB (`XT30` `12 V` inlet, dual `TTL`/`RS-485`, `3× A4988` StepStick sockets, onboard `microSD` logger), enclosure, E-Stop, `JST` harnesses, firmware, and multi-persona host suite (Python API, Python GUI, Zero-Install WebSerial/WebBLE UI).
  * **Outside SoI (External Entities):** External `12 V DC` (`5 A` nominal) adapter / SMPSU (connected to `220 VAC 50 Hz` mains), Host PC / browser client, Specimen / Sensor Under Test (e.g., `STM32`-based `TLV` 3-axis magnetic sensor), user-specific 3D-printed custom fixtures (`M3`/`M5` interface defined by SoI), human operator (`20–40 °C` ambient lab environment).
  * **Boundary Flows:**
    * *Electrical:* Regulated `12 V DC` (`5 A` nominal) input via polarized **`XT30`** power connector (with optional `XT30`-to-DC-barrel-jack adapter cable).
    * *Data:* USB-C (`USB-CDC` / `WebSerial`) and **`ESP32-S3` BLE (`WebBLE`)** command/telemetry/log-download link with Host PC/browser; native `12 V` `TTL` and `RS-485` `Dynamixel 2.0` bus interfacing with external `STM32`-based SUTs (`TLV` sensor); 2 external module expansion ports; removable `microSD` CSV log media.
    * *Mechanical:* Standardized `M3` and `M5` bolted mounting pattern on `2060` frame and stage carriages within a `400 × 400 × 400 mm` envelope; reaction forces absorbed by frame.
    * *Thermal:* `20–40 °C` ambient operating environment; controlled **`Ambient–120 °C` (`≤ 30 W`)** conductive heat-up and passive ambient cool-down cycles at Pizza's PCB heater stage over up to `24 hours` per sample.
    * *Procedural:* Homing (3 axis limits), tare/calibration, manual/scripted sweep or `≤ 24 h` autonomous repetitive run, fault reset (`≤ 30 min` fault recovery).

### 2) Define the system requirements definition strategy.
*NOTE 3: Approach to identify, define, and manage system requirements through the life cycle.*

* **Draft Entry:**
  * Derive technical requirements top-down from `STR-01`–`STR-10` and `SC-01`–`SC-07`, categorized into Functional (`SYS-FUNC`), Performance (`SYS-PERF`), Interface (`SYS-INT`), Quality/Safety (`SYS-QUAL`), and Constraints (`SYS-CONST`).
  * Assign a Verification Method (`I` = Inspection, `A` = Analysis, `D` = Demonstration, `T` = Test) to every requirement at definition time.

### 3) Identify and plan for the necessary enabling systems or services needed to support system requirements definition.
*NOTE 4: Tools for facilitation and requirements management.*

* **Draft Entry:** GitHub repository, Markdown/CSV Requirements Traceability Matrix (RTM), engineering calculators/spreadsheets for structural stiffness, force/resolution, and thermal power budgets.

### 4) Obtain or acquire access to the enabling systems or services to be used.
*NOTE 5: Validation of enabling systems.*

* **Draft Entry:** Available via local workstation and GitHub workspace.

---

## b) Define system requirements. This activity consists of the following tasks.

### 1) Define each function that the system is required to perform.
*NOTE 6–9: How well, under what conditions/states/modes (Idle, Homing, Ready, Manual, Auto-2D/3D, Auto-Thermal, Fault/E-Stop), enabling functions, and evaluation of alternatives.*

* **Draft Entry (Core System Functions & Modes):**
  * **F1 — Multi-Axis Motion Control:** Home (via 3 dedicated limit-switch channels), jog, and execute coordinated 2-axis linear (`150 mm`, `≤ 10 mm/s`) and 1-axis rotational (`±180°`) trajectories across `12 V` Dynamixel (`TTL`/`RS-485`) or `3-ch` stepper (`A4988` StepStick) actuators.
  * **F2 — Force Acquisition & Conditioning:** Excite, amplify, digitize, tare, and scale interchangeable single-axis load cells across 2 onboard and 2 external load-cell amplifier channels of identical capability (`≥ HX711`-equivalent `10 Hz` baseline, targeting `≥ 100 Hz`), including adhesive pull-off/failure detection.
  * **F3 — Thermal & Repetitive Fatigue Control (Modular):** Regulate Pizza's `≤ 30 W` PCB heater from **ambient (`20–40 °C`) up to `120 °C`** and execute autonomous multi-hour (`≤ 24 h`) heat-up / cool-down / mechanical loading cycles until specimen failure.
  * **F4 — Non-Volatile Logging & Multi-Modal Comms:** Stream live telemetry over USB-C (`USB-CDC` / `WebSerial`) and BLE (`WebBLE`), while logging timestamped cycle data to onboard `microSD`/flash so `24-hour` runs survive host disconnects.
  * **F5 — Safety Monitoring & Interlock:** Continuously monitor hardware E-Stop, 3 axis travel limit switches, `100%` load-cell overload threshold, `> 125–135 °C` over-temperature/open thermistor, and watchdog; transition to Safe/Fault state immediately upon violation.
  * **F6 — Diagnostics & Calibration (Enabling Function):** Report subsystem health, bus/storage status, and allow zeroing/scale-factor calibration.

### 2) Define necessary implementation constraints.
*NOTE 10: Allocation from higher levels, stakeholder requirements, or solution limitations.*

* **Draft Entry:**
  * `SYS-CONST-01`: Custom PCB shall natively integrate `12 V` Dynamixel Protocol 2.0/1.0 (**both `Half-Duplex TTL` and `RS-485`** without external UTD2), **`3×` StepStick (`A4988`-compatible) stepper driver sockets**, and **`3` dedicated limit-switch input channels** (1 per axis).
  * `SYS-CONST-02`: Structural frame shall use **`2060` aluminum extrusion** within a portable **`≤ 400 × 400 × 400 mm`** cube footprint, with documented **`M3` and `M5`** mounting interfaces for 3D-printed custom fixtures.
  * `SYS-CONST-03`: Load cell conditioning architecture shall provide **2 onboard and 2 external load-cell amplifier channels with identical specification** — meeting at least **`HX711`-equivalent (`≥ 10 Hz`) baseline capability** and targeting **`≥ 100 Hz`** sampling across all 4 channels.

### 3) Identify system requirements that relate to risks, criticality of the system, or critical quality characteristics.
*NOTE 11: Safety (IEC 61508, ISO 14001), security, external quality factors (ISO/IEC 25030), human-factors/ergonomics (ISO 9241-210).*

### 4) Define system requirements and rationale.
*NOTE 12–14: ISO/IEC/IEEE 29148:2018; baseline, rationale, verification/validation.*

* **Draft Entry (System Requirements Table — Tasks b.1–b.4):**

| Sys Req ID | Category | System Requirement ("The system shall...") | Verif. | Traces To |
| :--- | :--- | :--- | :---: | :--- |
| `SYS-FUNC-01` | Functional | The system shall perform automated homing of all 3 axes (2 linear + 1 rotary) upon user command using 3 dedicated hardware limit-switch channels (1 per axis). | D | `STR-01`, `STR-06` |
| `SYS-FUNC-02` | Functional | The system shall execute scripted multi-axis trajectories and standalone autonomous repetitive test cycles (up to `24 hours` per sample until specimen failure) synchronized with force, temperature, and SUT acquisition. | D, T | `STR-01`, `STR-03`, `STR-08` |
| `SYS-FUNC-03` | Functional | The system shall provide software tare (zero-offset) and user-configurable linear calibration scaling for interchangeable single-axis load cells. | D, T | `STR-02` |
| `SYS-FUNC-04` | Functional | When Pizza's PCB heater module is attached, the system shall execute closed-loop `Ambient (20–40 °C) to 120 °C` heating and passive ambient cool-down cycles coordinated with repetitive force loading until adhesive failure or cycle completion. | T | `STR-03` |
| `SYS-PERF-01` | Performance | Each linear translation stage shall provide a usable travel range of `150 mm` via a `1 mm/rev` leadscrew at configurable speeds up to `10 mm/s` (or the installed actuator's speed limit), with actuator-governed positioning resolution. | T | `STR-01` |
| `SYS-PERF-02` | Performance | The rotational stage shall provide an angular range of `±180°` with angular resolution and repeatability governed by the installed actuator (`12 V` Dynamixel servo or stepper motor). | T | `STR-01` |
| `SYS-PERF-03` | Performance | The force measurement subsystem shall provide **2 onboard and 2 external load-cell amplifier channels** of identical capability, each delivering **at least `HX711`-equivalent (`≥ 10 Hz`) baseline performance** and targeting **`≥ 100 Hz` sampling** with user-calibrated full-scale scaling. | T | `STR-02` |
| `SYS-PERF-04` | Performance | The structural frame shall be constructed from `2060` aluminum extrusion within a portable `≤ 400 × 400 × 400 mm` envelope providing rigid `M3`/`M5` fixture mounting interfaces across a `20–40 °C` ambient operating range. | I, A | `STR-02`, `STR-04` |
| `SYS-PERF-05` | Performance | The thermal module shall regulate a `≤ 30 W` (`12 V DC`) custom PCB heater from ambient (`20–40 °C`) up to `120 °C` using `≥ 150 °C`-rated NTC thermistor or active thermistor IC feedback. | T | `STR-03` |
| `SYS-INT-01` | Interface | The `ESP32-S3` controller PCB shall provide USB-C (`USB-CDC` / `WebSerial`) and Bluetooth Low Energy (`WebBLE`) host interfaces supporting Python API, Python GUI, and zero-install Web UI clients. | I, D | `STR-05`, `STR-08` |
| `SYS-INT-02` | Interface | The controller PCB shall integrate dual `TTL` and `RS-485` `12 V` Dynamixel headers, `3×` StepStick (`A4988`-compatible) stepper driver sockets with `JST` motor headers, and `3×` `JST` axis limit-switch headers directly on-board. | I, T | `STR-01`, `STR-05`, `SYS-CONST-01` |
| `SYS-INT-03` | Interface | Power input shall use a polarized **`XT30`** `12 V DC` (`5 A` nominal) connector (with optional DC barrel-jack adapter), and all external sensors/actuators shall use keyed, hand-crimpable `JST` connectors. | I | `STR-05` |
| `SYS-INT-04` | Interface | The system shall communicate natively with `STM32`-based external SUTs (such as the `TLV` 3-axis magnetic sensor) via `Dynamixel 2.0` (`TTL` and `RS-485`) and expose 2 external module expansion ports. | I, D | `STR-08`, `STK-01`, `STK-03` |
| `SYS-QUAL-01` | Safety | Pressing the physical E-Stop shall hardware-disconnect `12 V` Dynamixel/stepper actuator and `30 W` heater power within `≤ 100 ms` without relying on firmware execution. | T | `STR-06`, `STR-07` |
| `SYS-QUAL-02` | Safety | The controller shall halt motion within `≤ 50 ms` if any of the 3 axis limit switches is triggered or measured force reaches `≥ 100%` of the configured load cell rated capacity. | T | `STR-06` |
| `SYS-QUAL-03` | Safety | The thermal subsystem shall include hardware over-temperature protection (`~135–150 °C` cutoff), hot-surface indication (`> 50 °C`), and firmware over-temp (`> 125 °C`)/open-sensor/watchdog fault logic that defaults the `30 W` PCB heater OFF upon any fault. | I, T | `STR-07` |
| `SYS-QUAL-04` | Safety/Elec | All `12 V`, `5 V`, and `3.3 V` power rails shall include overcurrent protection (fuses/eFuses) and reverse-polarity protection, and the PCB shall be housed in a finger-safe enclosure (IP20 minimum). | I | `STR-07` |
| `SYS-QUAL-05` | Reliability | The system shall execute continuous autonomous repetitive tests lasting **up to `24 hours` per sample**, persisting timestamped cycle data to onboard non-volatile storage (`microSD` / flash) with zero data loss across host sleep or reconnects. | T | `STR-03`, `STR-05`, `STR-08` |

---

## c) Analyse system requirements. This activity consists of the following tasks.

### 1) Analyse the complete set of system requirements.
*NOTE 15–16: Check ISO/IEC/IEEE 29148 quality attributes; identify conflicts/deficiencies.*

* **Draft Entry:**
  * *Power & Noise Coupling Check:* High mechanical reduction keeps actuator current within a `12 V, 5 A` (`60 W`) nominal supply alongside the `≤ 30 W` (`2.5 A`) PCB heater; using an **`XT30`** power inlet (`≥ 15 A` rated) eliminates DC barrel-jack contact heating while allowing a passive barrel-jack adapter when needed. Analog ground partitioning protects the 2 onboard load-cell amplifiers from stepper/`RS-485`/heater switching noise, while the 2 identical-capability external load-cell amplifier modules allow placing the AFE right beside remote stage load cells.
  * *Long-Duration Reliability Check:* Running `24-hour` heat/cool adhesive fatigue tests (`SYS-QUAL-05`) purely over browser `WebSerial`/`WebBLE` would be vulnerable to laptop sleep; executing the repetitive state machine natively on `ESP32-S3` with onboard `microSD`/flash CSV logging decouples test survival from host PC uptime.

### 2) Define critical performance measures that enable the assessment of technical achievement.
*NOTE 17: Measures of Performance (MOPs) and Technical Performance Measures (TPMs).*

* **Draft Entry (TPMs / MOPs):**

| TPM ID | Parameter | Target | Current Prototype Baseline | Linked Sys Req |
| :--- | :--- | :--- | :--- | :--- |
| `TPM-01` | Load cell AFE capability (`2` Onboard + `2` External, identical) | `≥ HX711`-equiv. (`≥ 10 Hz` min baseline); `≥ 100 Hz` target | Unshielded breakout | `SYS-PERF-03` |
| `TPM-02` | Autonomous repetitive run endurance | `≥ 24 hours` continuous w/ `microSD` non-volatile log | Host-tethered only | `SYS-FUNC-02`, `SYS-QUAL-05` |
| `TPM-03` | Portable envelope & linear speed | `≤ 400 × 400 × 400 mm` (`2060`); `150 mm` @ `≤ 10 mm/s` | Unbounded prototype | `SYS-PERF-01`, `SYS-PERF-04` |
| `TPM-04` | Heater range, ambient & power | `Ambient (20–40 °C) to 120 °C`, `≤ 30 W` (`12 V` via `XT30` `5 A` rail) | Ad-hoc / manual | `SYS-PERF-05` |
| `TPM-05` | E-Stop cut-off latency | `≤ 100 ms` | N/A (not present) | `SYS-QUAL-01` |

### 3) Feed back the analysed requirements to applicable stakeholders for review.
*NOTE 18: Validation that system requirements are necessary and sufficient.*

* **Draft Entry:** All Round 1 & Round 2 technical parameters (`Q-01`–`Q-27`) integrated and verified (`2026-12-06`).

### 4) Resolve system requirements issues.
*NOTE 19: Resolve violations of requirement characteristics.*

* **Draft Entry:** All technical requirement ambiguities resolved in `Rev 0.3` (linear speed `≤ 10 mm/s`, `XT30` `12 V` `5 A` inlet, `2` onboard + `2` external identical-capability load-cell amplifiers with `≥ HX711` `10 Hz` baseline / `≥ 100 Hz` target, `3× A4988` sockets + `3×` limit switches, `WebSerial`/`WebBLE` + `24 h` `microSD` logging).

---

## d) Manage system requirements. This activity consists of the following tasks.

### 1) Obtain explicit agreement on the system requirements.
* **Draft Entry:** `[INFO NEEDED: SyRS PDR approval sign-off by Dhamdhawach Horsuwan & Prof. Poramate Manoonpong]`

### 2) Record key system requirements decisions and the rationale.
* **Draft Entry:**
  * `SYS-DEC-01`: Hardware-enforced E-Stop (`SYS-QUAL-01`) chosen over software-only stop to ensure safety even if MCU or Host PC hangs.
  * `SYS-DEC-02`: Single USB host connection (`SYS-INT-01`) required to eliminate multi-cable clutter and external UTD2 adapter.

### 3) Maintain traceability of the system requirements.
* **Draft Entry:** Bi-directional links `STR-*` ↔ `SYS-*` maintained in the tables above; forward traceability to `ARCH-*` established in Clause 6.4.4.

### 4) Provide key artefacts that have been selected for baselines.
* **Draft Entry:** Baseline Candidates: (1) System Functional Boundary Description, (2) System Requirements Specification (`SYS-*`), (3) TPM List, (4) Verification Matrix.

---

# 6.4.4 System Architecture Definition Process

> **6.4.4.1 Purpose**  
> The purpose of the system architecture definition process is to generate system architecture alternatives, select one or more alternative(s) that address stakeholder concerns and system requirements, and express this in consistent views and models. The system architecture definition activities define a solution based on principles, concepts, and properties logically related to and consistent with each other. The solution architecture has features, properties, and characteristics which satisfy, as far as possible, the problem or opportunity expressed by a set of system requirements (traceable to mission, business and stakeholder requirements) and life cycle concepts (e.g. operational, support).

> **6.4.4.2 Outcomes**  
> As a result of the successful performance of the system architecture definition process:  
> a) problem space is refined with respect to key stakeholder concerns, context, and perspectives;  
> b) alignment of the architecture with applicable policies, directives, objectives, and constraints is achieved;  
> c) concepts, properties, characteristics, behaviours, functions, or constraints that are significant to architecture decisions of the system are allocated to architectural entities;  
> d) identified stakeholder concerns are addressed by the system architecture;  
> e) traceability of system architecture elements to key architecturally-relevant stakeholder and system requirements is established;  
> f) architecture views and models of the system are developed;  
> g) system elements including their interfaces with each other are defined;  
> h) enabling systems or services needed for system architecture definition are available.

## a) Prepare for system architecture definition. This activity consists of the following tasks.

### 1) Identify key milestones and decisions to be informed by the system architecture effort.
* **Draft Entry:**
  * Milestone 1: Architecture Selection & Preliminary Design Review (PDR) — **1 week (`~2026-12-12`)**.
  * Milestone 2: Critical Design Review (CDR) & `JLCPCB` Order — **+1 week (`~2026-12-19`)**.
  * Milestone 3: Assembled & Verified Working Bench — **1 month (`~2027-01-05`)**.
  * Key Decisions: (a) Hybrid Mainboard + Expansion electronics architecture (`2` internal + `2` external channels), (b) `ESP32-S3` real-time control + multi-persona host software stack, (c) `12 V` power & hardware E-Stop interlock topology, (d) Dual `TTL`/`RS-485` Dynamixel 2.0 bus unifying actuators and `STM32` `TLV` SUTs.

### 2) Define the strategy for system architecture definition.
* **Draft Entry:** Follow ISO/IEC/IEEE 42010/42020 principles: define stakeholder-driven viewpoints (Context, Functional, Physical/Subsystem, Interface/Power-Safety), formulate candidate architectures, synthesize the hybrid architecture (`2` internal + `2` external channels), and elaborate it into traceable system elements.

### 3) Prepare for and plan the support to architecture governance and architecture management efforts of the organization.
* **Draft Entry:** Architecture reviews conducted by Dhamdhawach Horsuwan with Prof. Poramate Manoonpong and participating researchers; changes to architectural interfaces require updating this worksheet and regenerating linked specifications.

### 4) Identify and plan for the necessary enabling systems or services needed to support system architecture definition efforts.
* **Draft Entry:** Mermaid diagramming tools (Markdown-native), **`EasyEDA`** for ECAD schematic/layout architecture, and **`Onshape`** for 3D MCAD envelope (`≤ 400 × 400 × 400 mm` `2060` frame) and `M3`/`M5` fixture verification.

### 5) Obtain or acquire access to the enabling systems or services to be used in the system architecture definition efforts.
* **Draft Entry:** `EasyEDA`, `Onshape`, `JLCPCB` fabrication account, and GitHub documentation pipeline confirmed active and accessible.

---

## b) Conceptualise the system architecture. This activity consists of the following tasks.

### 1) Characterize the problem space.
* **Draft Entry:** The architecture must reconcile four competing concerns: (1) flexible, low-noise analog load-cell sensing (`≥ 100 Hz`), (2) `12 V` actuator (`TTL` + `RS-485`) and `30 W` PCB heater switching, (3) compact portability (`≤ 400 × 400 × 400 mm`) with plug-and-play modularity for custom fixtures and `STM32` `TLV` SUTs, and (4) `≤ 10,000 THB/set` cost with `JST` hand-crimp serviceability.

### 2) Establish architecture objectives and critical success criteria.
* **Draft Entry:**
  * Minimize external wiring and eliminate external UTD2 dongle via onboard `TTL` + `RS-485` Dynamixel 2.0 transceivers.
  * Support **both** integrated onboard channels (**2 internal**) and remote/modular expansion ports (**2 external**).
  * Serve three distinct host user workflows: Python API (Aon), Python GUI (Lian), and Zero-Install Web UI (Pizza).
  * Guarantee hardware-level safety (E-Stop, `100%` load limit, `> 125–135 °C` thermal cutoff) independent of host software.

### 3) Synthesize potential solution(s) in the solution space.
### 4) Characterize solutions and the trade space.
### 5) Formulate candidate architecture(s).
### 6) Capture architecture concepts and properties.
* **Draft Entry (Candidate Architectures — Tasks b.3–b.6):**
  * **`ARCH-CAND-01` (Single-Board All-in-One Controller PCB + Host PC):** One custom `ESP32-S3` PCB integrates USB-C, dual `TTL`/`RS-485` Dynamixel bus, onboard load-cell AFEs, limit-switch inputs, `30 W` PCB heater MOSFET driver + thermistor input, and E-Stop relay.
  * **`ARCH-CAND-02` (Partitioned Mainboard + Remote Expansion Daughterboards):** Core `ESP32-S3` Mainboard handles USB-C, dual `TTL`/`RS-485` Dynamixel bus, limit switches, E-Stop, and power distribution, while external daughterboards handle remote Load-Cell AFEs and modular thermal stages.
  * **`ARCH-CAND-03` (Embedded SBC / Raspberry Pi + Custom HAT):** Runs Linux locally on an embedded SBC with a custom HAT; higher cost and OS maintenance overhead.
  * **`ARCH-HYB-01` (Selected Hybrid Synthesis of `CAND-01` + `CAND-02`):** Core `ESP32-S3` Mainboard integrates **2 onboard load-cell amplifiers**, **3× StepStick (`A4988`-compatible) stepper driver sockets**, **3× axis limit-switch inputs**, **onboard `microSD` non-volatile logger** (for `≤ 24 h` autonomous runs), **`XT30` `12 V` (`5 A` nom.) inlet**, `30 W` heater driver, and dual `TTL`/`RS-485` Dynamixel 2.0 buses, while exposing **2 identical-capability external load-cell amplifier module ports** (all 4 channels meeting `≥ HX711`-equivalent `10 Hz` baseline, targeting `≥ 100 Hz`).

### 7) Relate the architecture to other architectures and to relevant affected entities to help ensure consistency.
* **Draft Entry:** Directly compatible with Dynamixel Protocol 2.0 (`TTL` and `RS-485`) used by both actuators and the lab's `STM32`-based `TLV` 3-axis magnetic sensor, standard `A4988`/StepStick 3-axis stepper stages, `Onshape` `M3`/`M5` fixture CAD templates, and multi-persona host software (`Python API` for Aon, `Python GUI` for Lian, and zero-install **`WebSerial` (USB-C) + `WebBLE`** browser UI for Pizza).

### 8) Coordinate use of architecture by intended users.
* **Draft Entry:** Share `2060` frame `M3`/`M5` mounting templates, `XT30`/`JST` pinouts, and `Dynamixel 2.0` register/bus conventions with `STK-01`–`STK-03`.

---

## c) Evaluate the system architecture. This activity consists of the following tasks.

### 1) Determine evaluation objectives and criteria.
### 2) Determine evaluation methods and integrate with evaluation objectives and criteria.
### 3) Collect and review evaluation-related information.
### 4) Analyse architecture concepts and properties and assess the value of the architecture.
### 5) Combine the analyses and assessments into an overall evaluation to select a preferred system architecture solution.

* **Draft Entry (Architecture Trade-Off Evaluation — Tasks c.1–c.5):**

| Evaluation Criterion | Weight | `ARCH-CAND-01` (Internal Only) | `ARCH-CAND-02` (External Only) | `ARCH-HYB-01` (Hybrid: 2 Onboard + 2 External Uniform AFEs) | `ARCH-CAND-03` (SBC + HAT) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Analog Signal Integrity (Noise Immunity) | 25% | 3 (Long analog wires) | 5 (Remote AFE near sensor) | 5 (Isolated onboard AFEs + 2 identical remote AFE modules) | 3 (SBC noise) |
| Modularity & Maintainability | 25% | 3 (Fixed onboard channels) | 4 (Requires daughterboards always) | 5 (Dynamixel + `3× A4988` + 2 Int + 2 Ext AFEs) | 4 (Complex OS maintenance) |
| Development Effort & Simplicity | 20% | 5 (1 PCB) | 4 (Multiple PCBs) | 4 (Same AFE circuit replicated onboard & on remote module) | 2 (Linux + HAT) |
| Reliability & Deterministic Safety | 20% | 4 (`ESP32-S3` RT loop) | 4 (`ESP32-S3` RT loop) | 5 (`ESP32-S3` `24h` standalone + `microSD` + HW E-Stop) | 3 (Non-RT OS risks) |
| Cost (`≤ 10,000 THB/set`) | 10% | 5 (Lowest) | 4 (Extra cables/boards) | 5 (Fits `10,000 THB` `JLCPCB` budget) | 3 (SBC adds cost) |
| **Weighted Score (out of 5.0)** | **100%** | **3.80** | **4.30** | **4.80 (Selected)** | **3.05** |

### 6) Characterize architecture(s) based on assessment results.
### 7) Formulate findings and recommendations.
### 8) Capture and communicate evaluation results.
* **Draft Entry (Tasks c.6–c.8):**
  * **Selected Architecture (`ARCH-DEC-01`):** **`ARCH-HYB-01` — Hybrid `ESP32-S3` Mainboard Architecture** integrating **2 onboard and 2 external load-cell amplifier channels of identical capability** (`≥ HX711`-equivalent `10 Hz` baseline, targeting `≥ 100 Hz`), **dual `TTL`/`RS-485` `12 V` Dynamixel 2.0 buses**, **`3×` StepStick (`A4988`) stepper sockets**, **`3×` axis limit-switch inputs**, **`XT30` `12 V` inlet**, and **onboard `microSD` autonomous `24-hour` logging**.

---

## d) Elaborate the system architecture. This activity consists of the following tasks.

### 1) Identify or develop architecture viewpoints and model kinds and legends that are governed by these architecture viewpoints.
* **Draft Entry (ISO/IEC/IEEE 42010:2022 Viewpoints, ADLs & Correspondences — Elaborated in `CFB-SAD-001`):**
  1. `VP-01` **Context & Boundary Viewpoint** (`VIEW-01`) — external entities, `XT30` `12 V` `5 A` power, safety boundaries, `400³ mm` portable envelope.
  2. `VP-02` **Functional & Behavioural Viewpoint** (`VIEW-02`) — operational state machine, `≤ 24 h` autonomous repetitive fatigue cycle, ESP32-S3 vs. Host PC control-loop partitioning.
  3. `VP-03` **Logical & Subsystem Decomposition Viewpoint** (`VIEW-03`) — `ARCH-ENT-01`–`07` decomposition and 100% `SyRS` requirement allocation.
  4. `VP-04` **Electrical, Power & Safety Interlock Viewpoint** (`VIEW-04`) — `XT30` `12 V` `5 A` power tree, hardware E-Stop (`≤ 100 ms`), thermal cutoff (`~135–150 °C`), and analog/digital ground partitioning.
  5. `VP-05` **Physical, Mechanical & Thermal Spatial Viewpoint** (`VIEW-05`) — `2060` `400 mm` cube, `M3`/`M5` fixture datum, and `120 °C` `PEEK`/`PTFE`/`FR-4` thermal isolation standoffs.
  6. `VP-06` **Interface & Data Protocol Viewpoint** (`VIEW-06`) — `USB-C`/`WebSerial`, `WebBLE`, `Dynamixel 2.0` (`TTL`/`RS-485`), `3× A4988`, `JST` harnesses, `microSD` CSV schema, and 9 ICDs (`DES-ICD-01`–`09`).
  * **ADLs & Model Kinds:** `Mermaid` (Flowchart/Block, State, Sequence) + structured Markdown tables + `EasyEDA` / `Onshape` reference views.
  * **Correspondence Methods (`CM-01`–`CM-05`):** Enforces 100% concern-to-viewpoint framing, 100% `SYS-*`-to-`ARCH-ENT-*` allocation, boundary-to-ICD consistency, safety-to-hardware-barrier mapping, and architecture-to-design element mapping.

### 2) Develop models and views of the architecture(s).
*NOTE 7–9: Models of elements, interfaces, allocations, harmonization.*

* **Draft Entry (Logical/Physical Architecture View):**

```mermaid
flowchart LR
    subgraph External["External Entities"]
        DC["12V 5A DC PSU via XT30\n(+ Barrel Adapter Option)"]
        PC["Host Client\n(Python API / GUI / WebSerial & WebBLE UI)"]
        OP["Human Operator"]
        SUT["Specimen / TLV 3-Axis Mag SUT\n(STM32 · Dynamixel 2.0 TTL/RS-485)"]
    end

    subgraph SoI["Configurable Force Bench (≤ 400×400×400 mm)"]
        PSU["XT30 Power & Hardware E-Stop\n(12V Rail + Fuses + Relay Interlock)"]
        MB["ESP32-S3 Core Mainboard\n(USB-C/BLE + microSD 24h Logger + 3x A4988)"]
        MOT["3-DOF Stages & 3x Limits\n(2x 150mm ≤10mm/s Linear + ±180° Rotary)"]
        AFE["Uniform Load-Cell AFE (2 Int + 2 Ext)\n(≥ HX711-Equiv. 10Hz Min · ≥100Hz Target)"]
        THM["Modular Thermal Fatigue Stage\n(≤ 30W 12V PCB Heater · Amb–120 °C · ≤24h)"]
        MECH["Portable 2060 Alu Frame\n(M3/M5 3D-Printed Fixture Mounts)"]
    end

    DC --> PSU
    OP -->|"E-Stop / ≤15m Swap"| PSU
    OP -->|"API / GUI / Web"| PC
    PC <-->|"USB-C WebSerial / WebBLE"| MB
    PSU -->|"Protected Logic Power"| MB
    PSU -->|"E-Stop Switched 12V"| MOT
    PSU -->|"E-Stop Switched 12V (≤30W)"| THM
    MB <-->|"TTL/RS-485 + 3x Stepper + 3x Limits"| MOT
    MB <-->|"2x Onboard + 2x External Uniform AFEs"| AFE
    MB <-->|"PWM + Thermistor (Heat/Cool Cycles)"| THM
    MB <-->|"Dynamixel 2.0 (TTL & RS-485)"| SUT
    MOT --- MECH
    AFE --- MECH
    THM --- MECH
    MECH ---|"M3/M5 Mechanical Load"| SUT
```

* **Architectural Entities & Requirement Allocation:**

| Entity ID | Architectural Entity | Allocated System Requirements |
| :--- | :--- | :--- |
| `ARCH-ENT-01` | Portable `2060` Aluminum Frame & `M3`/`M5` Fixtures | `SYS-PERF-04`, `SYS-CONST-02` |
| `ARCH-ENT-02` | 3-DOF Kinematic Subsystem (Dynamixel + `3×` Stepper + `3×` Limits) | `SYS-FUNC-01`, `SYS-FUNC-02`, `SYS-PERF-01`, `SYS-PERF-02`, `SYS-CONST-01` |
| `ARCH-ENT-03` | Uniform Force Sensing (`2` Onboard + `2` External Load-Cell AFEs) | `SYS-FUNC-03`, `SYS-PERF-03`, `SYS-CONST-03` |
| `ARCH-ENT-04` | `ESP32-S3` Core PCB, `microSD` Logger & Autonomous Firmware | `SYS-FUNC-01`–`04`, `SYS-INT-01`–`04`, `SYS-QUAL-02`, `SYS-QUAL-05` |
| `ARCH-ENT-05` | Modular `Ambient–120 °C` (`≤ 30 W`) Repetitive Thermal Subsystem | `SYS-FUNC-04`, `SYS-PERF-05`, `SYS-QUAL-03` |
| `ARCH-ENT-06` | `XT30` `12 V` Power Distribution & Hardware E-Stop Interlock | `SYS-INT-03`, `SYS-QUAL-01`, `SYS-QUAL-03`, `SYS-QUAL-04` |
| `ARCH-ENT-07` | Multi-Persona Host Suite (Python API, GUI & `WebSerial`/`WebBLE` UI) | `SYS-FUNC-02`, `SYS-FUNC-03`, `SYS-INT-01`, `SYS-QUAL-05` |

### 3) Relate the architecture to other architectures and to relevant affected entities to help ensure consistency of the elaborated system architecture.
* **Draft Entry:** Interfaces with lab PCs and Chrome/Edge browsers (`USB-CDC`, `WebSerial`, `WebBLE`), `STM32` `Dynamixel 2.0` SUT firmware, `A4988`-pinout stepper drivers, and FDM 3D-printer tolerances (±0.2 mm for `M3`/`M5` fixture holes) verified for consistency.

### 4) Assess the architecture elaboration.
* **Draft Entry:** All 18 system requirements (`SYS-*`) are allocated to architectural entities (`ARCH-ENT-01`–`07`). Safety-critical functions (`SYS-QUAL-01`, `03`, `04`) are enforced in hardware (`ARCH-ENT-06`), and `24-hour` repetitive test endurance (`SYS-QUAL-05`) is backed by autonomous `ESP32-S3` execution + onboard `microSD`/flash storage (`ARCH-ENT-04`).

### 5) Coordinate use of elaborated architecture by intended users.
* **Draft Entry:** Architecture Description (`CFB-SAD-001`) published via the automated CFB Documentation Portal (`sad.html`, `pdf/04-sad-rev0.1.pdf`, and `docs/SAD.md`) for Week-1 PDR stakeholder review.

---

## e) Manage results of system architecture definition. This activity consists of the following tasks.

### 1) Monitor, assess, and control the system architecture definition activities and tasks.
* **Draft Entry:** Tracked via GitHub and the local Question Sheet & To-Do interface against the 1-week PDR target.

### 2) Obtain agreement on the architecture definition.
* **Draft Entry:** `[INFO NEEDED: PDR architecture sign-off by Dhamdhawach Horsuwan & Prof. Poramate Manoonpong]`

### 3) Provide support to organizational architecture governance and architecture management efforts.
* **Draft Entry:** Publish architecture description in lab GitHub repository for reuse across future VISTEC test benches.

### 4) Record key system architecture decisions and the rationale.
* **Draft Entry (Essential Architecture Decision Records — Full ISO 42010 §6.10 ADRs in `docs/SAD.md`):**
  * `ADR-01`: Hybrid PCB Architecture `ARCH-HYB-01` (`2` onboard + `2` external identical-capability load-cell AFEs).
  * `ADR-02`: Native Dual `TTL` + `RS-485` `Dynamixel 2.0` Bus on `ESP32-S3` PCB (eliminating UTD2 & unifying servos + `STM32` `TLV` SUT).
  * `ADR-03`: Hardware-Enforced E-Stop (`≤ 100 ms`) & Thermal Cutoff (`~135–150 °C`) Independent of Firmware/Host PC.
  * `ADR-04`: Dual-Mode Actuation (`12 V` Dynamixel + `3× A4988` StepStick Sockets + `3×` NC Limit Switches).
  * `ADR-05`: Autonomous `≤ 24 h` `ESP32-S3` Repetitive Test Engine with Onboard `microSD` CSV + Multi-Persona Host Suite (`Python API`, `Python GUI`, `WebSerial`/`WebBLE`).
  * `ADR-06`: Polarized `XT30` `12 V` (`5 A` nom.) Power Inlet & Hand-Crimpable `JST` Connector Standard.

### 5) Maintain traceability of the system architecture.
* **Draft Entry:** Bi-directional traceability `SYS-*` ↔ `ARCH-ENT-*` maintained in Section 6.4.4(d.2) and mapped forward to `DES-ELM-*` in Clause 6.4.5.

### 6) Provide key artefacts that have been selected for baselines.
* **Draft Entry:** Baseline Candidates (PDR Architecture Baseline): (1) ISO/IEC/IEEE 42010:2022 System Architecture Description (`CFB-SAD-001` / `docs/SAD.md`), (2) 6 Architecture Views (`VIEW-01`–`06`) & Correspondence Matrix (`CM-01`–`05`), (3) Essential Architecture Decision Records (`ADR-01`–`06`), and (4) Element Allocation Matrix.

---

# 6.4.5 Design Definition Process

> **6.4.5.1 Purpose**  
> The purpose of the design definition process is to provide sufficient detailed data and information about the system and its elements to realise the solution in accordance with the system requirements and architecture. This process transforms architecture and requirements into a design of the system that can be realised. This process results in sufficiently detailed data and information about the system and its elements to enable implementation consistent with architectural entities defined in models and views of the system architecture, in conformance with applicable system requirements, and in alignment with design guidelines and standards adopted by the organization or project.

> **6.4.5.2 Outcomes**  
> As a result of the successful performance of the design definition process:  
> a) design alternatives for system elements are assessed;  
> b) system requirements are allocated to the system design or its elements;  
> c) interfaces between system design elements comprising the system are defined;  
> d) design characteristics of each system element are defined;  
> e) enabling systems or services needed for design definition are available;  
> f) design enablers necessary for design definition efforts are defined;  
> g) system design is evaluated;  
> h) traceability of the design is established.

## a) Prepare for design definition. This activity consists of the following tasks.

### 1) Define the design definition strategy.
* **Draft Entry:** Parallelize detailed design across 4 domains: (1) ECAD/PCB in **`EasyEDA`** for **`JLCPCB`** manufacturing (`XT30` `12 V` inlet, `ESP32-S3`, dual `TTL`/`RS-485`, `3× A4988` StepStick sockets, `3×` limit-switch channels, `2` onboard + `2` external uniform load-cell AFE channels, `30 W` heater MOSFET, `microSD` slot), (2) MCAD in **`Onshape`** (`2060` aluminum frame within `400 × 400 × 400 mm` cube, enclosure, `M3`/`M5` fixture datum templates), (3) Embedded Firmware on **`ESP32-S3`** (autonomous `≤ 24 h` repetitive test engine, `microSD` logger, `Dynamixel 2.0` + stepper pulse generator, safety state machine), and (4) Multi-Persona Host Software (Python API, Python Desktop GUI, and Zero-Install **`WebSerial` / `WebBLE`** Web UI). Conduct CDR within 1 week of PDR prior to `JLCPCB` fabrication order.

### 2) Determine technologies required for each system element comprising the system.
* **Draft Entry:**
  * **MCU, Wireless & Non-Volatile Storage:** **`ESP32-S3`** (native USB-CDC/`WebSerial` + BLE 5.0 `WebBLE` + dual-core 240 MHz) paired with an onboard **`microSD` card slot** (SPI/SDMMC) and internal flash (`LittleFS`) for reliable `≤ 24-hour` standalone cycle logging.
  * **Dual Actuation Interfaces:**
    1. **Dynamixel Bus:** Onboard Half-Duplex `TTL` (`74LVC2G241` / `74HC126`) and `RS-485` (`MAX485` / `THVD1450`) transceivers on a `12 V` rail (eliminating UTD2 and polling `STM32` `TLV` SUTs).
    2. **Stepper Drivers & Homing:** **`3×` StepStick (`A4988`-compatible) sockets** for 3-axis stepper actuation + **`3×` filtered NC limit-switch channels** (1 per axis).
  * **Uniform Load-Cell Conditioning (`2` Onboard + `2` External):** Identical 24-bit bridge PGA/ADC circuit used for **both** the **2 onboard load-cell channels** and the **2 external load-cell amplifier modules** (`CFB-AFE-v1`), with minimum baseline capability **at least equivalent to `HX711` (`≥ 10 Hz`)** and targeting **`≥ 100 Hz`** (e.g., `CS1237` / `ADS1220` or `HX711`-class 24-bit AFE across all 4 channels).
  * **Thermal Control (`Pizza` Module):** `12 V DC` low-side MOSFET PWM driver for **`≤ 30 W` (`2.5 A`) custom PCB heater** (**`Ambient (20–40 °C) to 120 °C`**) + **`≥ 150 °C`-rated NTC thermistor (`100k` glass-bead) or high-temperature active thermistor IC (`MCP9700A` / `TMP235`)** + hardware thermal fuse/cutoff (`~135–150 °C`) + `PEEK`/`PTFE`/`FR-4` thermal-barrier standoffs.
  * **Power, Mechanical & Connectors:** **`XT30`** `12 V` (`5 A` nominal) power inlet (with optional barrel-jack adapter), **`2060` aluminum extrusion** (`≤ 400 × 400 × 400 mm` cube, `20–40 °C` ambient operation), `150 mm` (`1 mm/rev`, `≤ 10 mm/s`) linear stages, `±180°` rotary stage, `M3`/`M5` fixture mounts, and hand-crimpable **`JST`** connectors.

### 3) Determine the necessary categories of system characteristics represented in the design.
*NOTE 1: Affordability, agility, assurance, autonomy, availability, complexity, flexibility, interoperability, maintainability, modularity, reliability, resilience, security, usability.*

* **Draft Entry:** Priority design characteristic categories: **Reliability & Autonomy** (`≤ 24 h` standalone repetitive cycling + `microSD` logging + `XT30`/`JST` connectors), **Modularity & Portability** (`≤ 400³ mm` `2060` frame + Dynamixel/`3× A4988` steppers + `2` onboard / `2` external uniform load-cell AFEs), **Safety/Assurance** (hardware E-Stop, `3×` NC limits, `100%` load & `> 125–135 °C` thermal cutoffs + hot-surface LED), **Maintainability** (socketed `A4988` drivers, hand-crimped `JST`, `≤ 30 min` fault recovery), **Affordability** (`≤ 10,000 THB/set`), **Usability** (`≤ 15 min` fixture swap; Python API, GUI, and `WebSerial`/`WebBLE` UI).

### 4) Define principles for evolution of the design.
*NOTE 2: Periodic assessment, forecasting obsolescence, replacement over life cycle.*

* **Draft Entry:**
  * Use socketed StepStick (`A4988`) headers so stepper drivers can be swapped or upgraded (`TMC2209`, `DRV8825`) in seconds without desoldering.
  * Replicate the exact same load-cell AFE architecture across the 2 onboard channels and 2 external modules (`≥ HX711` `10 Hz` baseline, targeting `≥ 100 Hz`) so firmware drivers, calibration routines, and spare parts are 100% interchangeable.
  * Follow semantic versioning (`vMAJOR.MINOR.PATCH`) across PCB revisions, `ESP32-S3` firmware, and host packages.

### 5) Identify and plan for the necessary enabling systems or services needed to support design definition efforts.
* **Draft Entry:** ECAD (**`EasyEDA`**), MCAD (**`Onshape`**), PCB fabrication/PCBA (**`JLCPCB`**), lab 3D printers, and lab verification equipment (oscilloscope, digital multimeter, and calibration weights).

### 6) Obtain or acquire access to the enabling systems or services to be used in the design definition efforts.
* **Draft Entry:** All design software (`EasyEDA`, `Onshape`), fabrication vendor (`JLCPCB`), and lab test instruments (oscilloscope, multimeter, calibration weights) confirmed available in BRAIN Robotics Lab.

---

## b) Create the system design. This activity consists of the following tasks.

### 1) Allocate system requirements to system elements.
### 2) Transform architectural entities and relationships into design elements.
### 3) Transform architectural characteristics into design characteristics.
*NOTE 4–6: Complete allocation, mapping entities to design elements, and specifying dimensions, materials, margins, data structures.*

* **Draft Entry (Design Element Breakdown — Tasks b.1–b.3):**

| Design ID | Design Element | Parent Arch Entity | Key Design Characteristics & Margins |
| :--- | :--- | :--- | :--- |
| `DES-ELM-01` | Core Controller PCB (`CFB-MAIN-v1`) | `ARCH-ENT-04`, `06` | `EasyEDA` 4-layer FR-4 PCB (`JLCPCB`); `ESP32-S3` (USB-C + BLE); `XT30` `12 V` (`5 A` nom.) inlet + E-Stop relay + fuses; dual `TTL`/`RS-485` Dynamixel transceivers; `3× A4988` StepStick sockets + bulk caps; `3×` NC limit inputs; `2×` onboard load-cell AFEs + `2×` external AFE module headers (identical capability); `30 W` (`2.5 A`) heater MOSFET; onboard `microSD` slot; `JST` headers. |
| `DES-ELM-02` | Uniform Load-Cell AFEs (`2 Onboard + 2 External`) | `ARCH-ENT-03` | Identical 24-bit bridge PGA/ADC load-cell amplifier topology on both the 2 onboard channels (`CFB-MAIN-v1`) and 2 external remote modules (`CFB-AFE-v1`), providing **at least `HX711`-equivalent (`≥ 10 Hz`) baseline capability** and targeting **`≥ 100 Hz`** (`CS1237`/`ADS1220`/`HX711`-class) w/ filtered excitation and keyed `JST` headers. |
| `DES-ELM-03` | Modular PCB Heater Stage (`CFB-THM-v1`) | `ARCH-ENT-05` | Pizza's `≤ 30 W` (`12 V DC`) custom PCB heater (**`Ambient–120 °C`** repetitive heat/cool cycles) + `≥ 150 °C` NTC/active thermistor + `~135–150 °C` hardware thermal cutoff + hot-surface LED (`> 50 °C`) + **`PEEK`/`PTFE`/`FR-4` thermal-barrier standoffs** isolating `PLA`/`PETG` fixtures and load cell. |
| `DES-ELM-04` | Portable `2060` Frame, Stages & Enclosure | `ARCH-ENT-01`, `02` | `Onshape` `2060` aluminum extrusion cube (`≤ 400 × 400 × 400 mm`); 2× `150 mm` (`1 mm/rev`, `≤ 10 mm/s`) linear stages + 1× `±180°` rotary stage + 3× axis limit switches; `M3`/`M5` fixture mounts; IP20 enclosure with `XT30`, USB-C, `microSD` access, and E-Stop. |
| `DES-ELM-05` | `ESP32-S3` Autonomous Firmware (`cfb-fw`) | `ARCH-ENT-04` | Dual-core RTOS: Core 1 runs deterministic stepper/Dynamixel trajectory, `3×` limit/force (`100%`) safety halt, and `10–100 Hz` sampling; Core 0 runs `≤ 24 h` autonomous repetitive thermal/fatigue state machine, flushed `microSD` CSV logging, and `USB-CDC` / `WebSerial` / `WebBLE` comms (`500 ms` watchdog). |
| `DES-ELM-06` | Multi-Persona Host Suite (`cfb-host`) | `ARCH-ENT-07` | (1) **Python API** (`cfb` SDK for Aon), (2) **Python Desktop GUI** (for Lian), and (3) **Zero-Install Static Web App** over **`WebSerial` (USB-C) & `WebBLE`** (for Pizza, with live attach/detach & `microSD` log download). |

### 4) Define the necessary design enablers.
*NOTE 7: Standards, equations, algorithms, design rules, heuristics.*

* **Draft Entry:**
  * **Standards:** IPC-2221 (PCB trace width for `XT30` `12 V` rail, `3×` steppers, and `2.5 A` heater), ISO 13850 (E-Stop principles), USB-IF ESD guidelines.
  * **Analytical Models / Equations:** Leadscrew kinematics (`v ≤ 10 mm/s` at `p = 1 mm/rev` ⇒ `≤ 600 RPM`), PI/PID thermal cycling (`Ambient (20–40 °C) to 120 °C`), `HX711` / 24-bit AFE user sensitivity scaling (`ΔV = V_exc · S · F / F_rated`), and `microSD` storage budget (`100 Hz × 64 B/row × 86,400 s ≈ 553 MB / 24 hours`).

### 5) Examine design alternatives.
*NOTE 8–9: Trade-offs and NDI/COTS reuse.*

* **Draft Entry (Key Element-Level Trade-Offs — Finalized in `Rev 0.3`):**
  * *Load Cell ADC (`2` Onboard + `2` External, Uniform Spec):* Both the 2 onboard load-cell amplifiers and the 2 external remote AFE modules share the same specification: **minimum baseline capability at least equivalent to `HX711` (`≥ 10 Hz`)**, aiming for **`≥ 100 Hz`** across all 4 channels (realizable via `≥ 100 SPS` `HX711`-pinout/2-wire 24-bit bridge ADCs such as `CS1237` or SPI `ADS1220`, with `HX711` `10/80 Hz` satisfying the minimum baseline).
  * *Power Connector:* Selected polarized **`XT30`** (`12 V, 5 A` nominal supply; connector rated `≥ 15 A`) with an optional `XT30`-to-barrel-jack adapter cable for lab convenience.
  * *Actuation Flexibility:* Integrated **both** `12 V` `TTL`/`RS-485` Dynamixel 2.0 buses **and** `3×` socketed `A4988` StepStick headers + `3×` axis limit inputs on `CFB-MAIN-v1`.
  * *Zero-Install Web & 24-Hour Endurance:* Selected **`WebSerial` (USB-C) + `WebBLE`** static browser UI backed by **autonomous `ESP32-S3` repetitive test execution and onboard `microSD` CSV logging**.

### 6) Refine or define the interfaces between the system elements and with external entities.
*NOTE 10: Detailed Interface Control Definitions (ICDs).*

* **Draft Entry (Preliminary Internal & External ICD Table):**

| ICD ID | Source Element | Target Element | Physical / Connector | Protocol / Signal | Electrical / Mechanical Spec |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DES-ICD-01` | Host Client | `DES-ELM-01` (`ESP32-S3`) | Panel-mount USB-C & BLE 5.0 | `USB-CDC` / `WebSerial` / `WebBLE` | 5V VBUS ESD protected; attach/detach safe during `24 h` runs |
| `DES-ICD-02` | `DES-ELM-01` | Dynamixel Actuators (`DES-ELM-04`) | Keyed `JST` / Dynamixel 3P & 4P | Dual `Half-Duplex TTL` & `RS-485` (`Dynamixel 2.0`) | `12 V DC` E-Stop switched rail; supports any `12 V` Dynamixel |
| `DES-ICD-03` | `DES-ELM-01` | Onboard & External AFEs (`DES-ELM-02`) | 2× `JST` 4P (Onboard AFE) + 2× `JST` 4/5P (Ext AFE Module) | Uniform 24-bit Load-Cell AFE (`≥ HX711` `10 Hz` min · `≥ 100 Hz` target) | Identical capability across 2 onboard & 2 external channels; filtered excitation |
| `DES-ICD-04` | `DES-ELM-01` | PCB Heater (`DES-ELM-03`) | Keyed `JST` 2P power + 2/3P sensor | Low-side MOSFET PWM + `≥ 150 °C` NTC/Active Thermistor | `12 V DC`, `≤ 30 W` (`2.5 A` max), **`Ambient–120 °C`** repetitive cycling |
| `DES-ICD-05` | 3-Axis Limit Switches | `DES-ELM-01` | 3× Keyed `JST` 3-pin (Axis 1, 2, 3) | Digital NC (Normally Closed) w/ RC filter | 1 channel per axis; fail-safe open-wire halt (`≤ 50 ms`) |
| `DES-ICD-06` | `12 V` PSU & E-Stop | Power Rail (`DES-ELM-01`) | **`XT30`** Inlet (+ Barrel Adapter) & NC E-Stop | Hardwired power relay interrupt | `12 V, 5 A` nominal input; E-Stop cuts motor & heater rails in `≤ 100 ms` |
| `DES-ICD-07` | `DES-ELM-01` | External `TLV` Mag SUT | Keyed `JST` / Dynamixel 3P & 4P | `Dynamixel 2.0` (`TTL` & `RS-485`) | Interfaces directly with `STM32`-based `TLV` 3-axis magnetic sensor |
| `DES-ICD-08` | `DES-ELM-04` (`2060` Frame) | Custom 3D-Printed Fixtures | `M3` & `M5` fastener pattern | Mechanical T-slot / carriage datum | `≤ 400 × 400 × 400 mm` envelope; `≤ 15 min` swap; `Onshape` template |
| `DES-ICD-09` | `DES-ELM-01` (`3× A4988` Sockets) | 3-Axis Stepper Motors (`DES-ELM-04`) | 3× Keyed `JST` 4-pin (`1A, 1B, 2A, 2B`) | Bipolar Stepper Coil Drive (`STEP`/`DIR`/`EN`) | `12 V` VMOT (E-Stop switched) + `100 µF` per-socket bulk decoupling |

### 7) Establish the design artefacts.
*NOTE 11: Formalized artefacts per technology.*

* **Draft Entry (Planned Design Artefacts):**
  * **Electronics (`EasyEDA` / `JLCPCB`):** Schematics, 4-layer PCB layout (`CFB-MAIN-v1`), Gerber/Drill/BOM/CPL files, `XT30` + `JST` harness pinout table.
  * **Mechanics (`Onshape`):** `2060` frame assembly (`≤ 400 × 400 × 400 mm`), `M3`/`M5` custom fixture mounting template (STEP/STL), IP20 controller enclosure with `microSD` & `XT30` cutouts.
  * **Firmware & Software:** `ESP32-S3` firmware (`firmware/`), Python API + Python GUI (`software/python/`), and Zero-Install `WebSerial`/`WebBLE` Web UI (`software/web/`).
  * **Operations:** Assembly guide, user load-cell calibration SOP, `24-hour` repetitive adhesive test guide, Safety & Quick-Start guide.

### 8) Capture the design.
*NOTE 12: Sufficient to procure or realise the system elements.*

* **Draft Entry:** All design artefacts above will be committed to the `Configurable-Force-Bench` repository under structured folders (`/docs`, `/hardware/pcb`, `/hardware/cad`, `/firmware`, `/software`) prior to the Week-2 CDR `JLCPCB` order.

---

## c) Evaluate the system design. This activity consists of the following tasks.

*NOTE 13–15: Feeds verification; evaluate against expected design properties, requirements, risks, ease of integration, usability, maintainability, disposal.*

### 1) Analyse each system design alternative against criteria developed from expected design properties and characteristics.
### 2) Assess each system design alternative for how well it meets the stakeholder requirements and system requirements.
### 3) Combine the analyses and assessments into an overall evaluation to select a preferred system design solution.

* **Draft Entry (CDR Design Evaluation Plan — Tasks c.1–c.3):**
  * Perform `EasyEDA` DRC + ERC focusing on `XT30` `12 V` (`5 A` nom.) rail routing, `3× A4988` VMOT decoupling, `2.5 A` (`30 W`) heater MOSFET thermal copper pour, load-cell AFE analog ground separation, and hardware E-Stop fail-safe behavior.
  * Verify `Onshape` `400 × 400 × 400 mm` envelope clearances, `150 mm` (`≤ 10 mm/s`) linear travel & 3-axis limit switch mounts, and **`PEEK`/`PTFE`/`FR-4` thermal standoff isolation** ensuring 3D-printed `PLA`/`PETG` mounts stay below `T_g` and the load cell is isolated from the **`120 °C`** PCB heater.
  * Check `JLCPCB` DFM/PCBA BOM against the confirmed **`10,000 THB/set`** budget target.
  * Conduct FMEA covering `SC-05` (`100%` load-cell overload / 3-axis limits), `SC-06` (thermistor fault), and `SC-07` (host disconnect or power loss during `24-hour` `microSD`-logged fatigue run).
  * `[INFO NEEDED: Record CDR evaluation results once EasyEDA schematics and Onshape CAD are completed]`

---

## d) Manage results of design definition. This activity consists of the following tasks.

### 1) Obtain agreement on the design.
* **Draft Entry:** `[INFO NEEDED: CDR Approval Sign-off before JLCPCB fabrication order]`

### 2) Map design characteristics up to the system elements.
*NOTE 16–17: Traceability up to architectural entities and feedback to architecture.*

* **Draft Entry:** Each `DES-ELM-01`–`06` maps directly to `ARCH-ENT-01`–`07` (see Section 6.4.5(b.1–b.3)). Any physical constraints discovered during `EasyEDA` layout or `Onshape` CAD will be fed back to update Clause 6.4.4 architecture views.

### 3) Record key design decisions and the rationale.
* **Draft Entry:**
  * `DES-DEC-01`: Use 3 Normally-Closed (NC) axis limit switches (`DES-ICD-05`) with `JST` connectors so a broken wire or unplugged harness triggers an immediate safe halt.
  * `DES-DEC-02`: Selected **`ESP32-S3`** MCU (`WebSerial` + `WebBLE`), **`XT30`** `12 V` (`5 A` nom.) inlet, **dual `TTL` + `RS-485` `12 V` Dynamixel 2.0** transceivers + **`3× A4988` StepStick sockets**, **2 onboard + 2 external load-cell amplifier channels of identical capability** (`≥ HX711`-equivalent `10 Hz` minimum baseline, `≥ 100 Hz` target), **`12 V` / `≤ 30 W` PCB heater** (**`Ambient (20–40 °C) to 120 °C`** with thermal-barrier standoffs), **onboard `microSD` slot** for `≤ 24-hour` autonomous repetitive tests, hand-crimpable **`JST`** connectors, and **`EasyEDA` + `Onshape` + `JLCPCB`** (`≤ 10,000 THB/set`).

### 4) Maintain traceability of the system design.
* **Draft Entry:** End-to-end bi-directional traceability chain: `BMA-*` ↔ `STK-*` ↔ `STN-*` ↔ `STR-*` ↔ `SYS-*` ↔ `ARCH-ENT-*` ↔ `DES-ELM-*` / `DES-ICD-*`.

### 5) Provide key artefacts that have been selected for baselines.
* **Draft Entry:** Baseline Candidates (Design Baseline / CDR): `EasyEDA` Schematics & `JLCPCB` Gerbers/BOM, `Onshape` `2060` Frame & `M3`/`M5` Fixture Template, 9-item ICD Table, `ESP32-S3` Autonomous Firmware & `WebSerial`/`WebBLE`/Python Protocol Spec, and Verification Plan.

---

# Information Needed Checklist

All **27 stakeholder and engineering questions (`Q-01`–`Q-27`)** have been answered and integrated in `Rev 0.3` (`v0.3.0-pdr-candidate`). **Zero blocking technical TBDs remain** — schematic capture (`EasyEDA`), CAD (`Onshape`), and firmware (`ESP32-S3`) can proceed immediately. Only formal review-gate items remain:

1. **PDR Review Gate (Target: Week 1)**
   * Finalize/confirm provisional solution-class trade-off weights (`Q-21`/`Q-27`, currently `30/25/20/15/10%`).
   * Conduct stakeholder walkthrough and record PDR baseline sign-off (`StRS`, `SyRS`, `Architecture`) with **Dhamdhawach Horsuwan** & **Prof. Poramate Manoonpong**.
2. **CDR Review Gate (Target: Week 2, Pre-`JLCPCB` Order)**
   * Complete `EasyEDA` DRC/ERC and `Onshape` `400 × 400 × 400 mm` clearance checks and record CDR approval sign-off.
