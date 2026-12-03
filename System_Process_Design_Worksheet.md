# System Process Design Worksheet

> **Notice:** This worksheet contains system process design material adapted from ISO/IEC/IEEE 15288:2023 with exact text intended for practical exercise. Due to copyright restrictions, this document is strictly for internal use and must not be published.

| Field | Value |
| :--- | :--- |
| **Document ID** | `CFB-SE-WKS-001` |
| **System of Interest (SoI)** | Configurable Force Bench (CFB) |
| **Organization** | BRAIN Robotics Lab, School of Information Science and Technology (IST), VISTEC |
| **Revision** | `Rev 0.1` (`v0.1.0-draft`) |
| **Baseline Status** | Working Draft (Pre-Baseline) |
| **Author(s)** | `[INFO NEEDED: Author name(s) and role(s)]` |
| **Date** | 2026-12-03 |
| **Applicable Standards** | ISO/IEC/IEEE 15288:2023 (Clauses 6.4.1–6.4.5); ISO/IEC/IEEE 29148:2018 |

### Revision History

| Revision | Date | Author(s) | Baseline / Status | Summary of Changes |
| :--- | :--- | :--- | :--- | :--- |
| `Rev 0.1` | 2026-12-03 | `[INFO NEEDED: Author]` | Working Draft | Initial ISO/IEC/IEEE 15288:2023 worksheet draft from System Introduction; established traceability scheme and `[INFO NEEDED]` placeholders; enabled linked BRS/StRS/SyRS generation. |

### Linked Generated Specifications (Single Source of Truth)

This worksheet acts as the **master generator source** via [`scripts/generate_specs.py`](scripts/generate_specs.py). Generated specifications exclude copyrighted verbatim ISO text so they can be safely published to GitHub Pages (`docs/`):

| Spec ID | Document | ISO Reference | Generated File |
| :--- | :--- | :--- | :--- |
| `CFB-BRS-001` | Business Requirements Specification (BRS) | ISO 15288 §6.4.1 / ISO 29148 §9.2 | [docs/BRS.md](docs/BRS.md) |
| `CFB-StRS-001` | Stakeholder Requirements Specification (StRS) | ISO 15288 §6.4.2 / ISO 29148 §9.3 | [docs/StRS.md](docs/StRS.md) |
| `CFB-SyRS-001` | System Requirements Specification (SyRS / SYS) | ISO 15288 §6.4.3 / ISO 29148 §9.4 | [docs/SyRS.md](docs/SyRS.md) |
| `CFB-RTM-001` | Requirements Traceability Matrix & Open Items | ISO 15288 §6.4.1–6.4.5 | [docs/RTM.md](docs/RTM.md) |

---

## How to Use This Draft & Traceability Convention

* **ISO 15288 Strictness:** Every Purpose, Outcome, Activity, Task, and Note from Clauses 6.4.1–6.4.5 is preserved verbatim. Each task is followed by a **Draft Entry** tailored to the Configurable Force Bench.
* **Missing Information Markers:** Items marked with `**[INFO NEEDED: ...]**` indicate quantitative parameters, lab policies, design choices, or stakeholder inputs we need to fill in together.
* **Bi-Directional Traceability IDs:**
  * `BMA-PROB-xx` / `BMA-OPP-xx` / `BMA-SOL-xx` / `BMA-DEC-xx` — Business or Mission Analysis (6.4.1)
  * `STK-xx` / `STN-xx` / `STR-xx` / `MOE-xx` — Stakeholder Needs & Requirements (6.4.2)
  * `SYS-FUNC-xx` / `SYS-PERF-xx` / `SYS-INT-xx` / `SYS-QUAL-xx` / `SYS-CONST-xx` / `TPM-xx` — System Requirements (6.4.3)
  * `ARCH-ENT-xx` / `ARCH-DEC-xx` — System Architecture Definition (6.4.4)
  * `DES-ELM-xx` / `DES-ICD-xx` / `DES-DEC-xx` — Design Definition (6.4.5)

---

## System Introduction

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
  * **Organizational Mission & Vision:** BRAIN Robotics Lab (IST, VISTEC) conducts experimental robotics research—including compliant mechanisms, soft robotics, and tactile/force sensing—and collaborates across VISTEC schools (e.g., School of Materials Science and Engineering). `[INFO NEEDED: Confirm official lab mission statement or grant/project strategic goals]`
  * **Identified Capability Gaps:**
    1. Current force-displacement characterization relies on an ad-hoc prototype using loose jumper wires, breakout boards, and an external Dynamixel U2D2 (UTD2) adapter, causing intermittent failures, setup friction, and low repeatability across users.
    2. Multiple concurrent and upcoming research projects (sensor calibration, heat-activated adhesive testing, 3-axis magnetic sensor characterization, soft robotics) need reliable, shared, reconfigurable mechanical testing without buying separate single-purpose commercial machines.

### 2) Define the business or mission analysis strategy.
*NOTE 2 This includes the approach to be used to identify and define the problem space, characterize the solution space, and select a solution class.*

* **Draft Entry:**
  * **Approach:** Conduct an internal capability-gap review and SWOT/trade-space analysis based on active and planned VISTEC research use cases. Characterize life cycle concepts (acquisition, deployment, operation, support, retirement), enumerate candidate solution classes (commercial purchase, prototype hardening/redesign, external testing service, etc.), and evaluate them using a weighted multi-criteria decision matrix (cost, modularity, reliability, lead time, multi-user usability).
  * **Governance / Approval:** `[INFO NEEDED: Who approves the business analysis and budget? e.g., Lab PI / Advisor]`

### 3) Identify and plan for the necessary enabling systems or services needed to support business or mission analysis.
*NOTE 3 This includes identification of requirements and interfaces for enabling systems. Enabling systems for business or mission analysis include the business systems and repositories of the Organization.*

* **Draft Entry:**
  * GitHub repository (`Configurable Force Bench`) for version-controlled engineering documents and decision records.
  * Lab project tracking / budget records (`[INFO NEEDED: e.g., VISTEC procurement portal, lab Notion/Google Drive, vendor catalogs]`).
  * Stakeholder interview/meeting channels (lab meetings, direct consultations with P'Harn, Meng, Gem, Pizza, Aon).

### 4) Obtain or acquire access to the enabling systems or services to be used.
*NOTE 4 The validation process is used to objectively confirm that the enabling system achieves its intended use for its enabling functions.*

* **Draft Entry:**
  * GitHub repository initialized and accessible to the project team.
  * `[INFO NEEDED: Confirm access to lab budget/procurement records and stakeholder scheduling]`

---

## b) Define the problem or opportunity space. This activity consists of the following tasks.

### 1) Analyse the problems and opportunities in the context of relevant trade-space factors.
*NOTE 5 This analysis is focused on understanding the scope, basis, or drivers of the problems or opportunities, as opposed to the synthesis that is the focus of system analysis and decision management needed for trade-off studies. The focus here includes changes in mission requirements, business needs and opportunities, capabilities, performance improvement, or lack of existing systems, security and safety improvement, factors such as cost and effectiveness, regulation changes, user dissatisfaction, and PESTEL (political, economic, social, technological, environmental, and legal) factors. This can be accomplished through external, internal, or SWOT (strengths, weaknesses, opportunities, and threats) analyses.*  
*NOTE 6 The outputs of the analysis are considered as part of the portfolio management Decisions.*

* **Draft Entry (SWOT Analysis):**
  * **Strengths:** Existing working prototype validates the 2D linear + 1D rotational kinematic concept and single-axis load cell cost-saving strategy; aluminum extrusion frame and 3D-printed fixtures already prove mechanical modularity; strong in-house robotics/electronics expertise.
  * **Weaknesses:** Fragile wiring (loose jumpers and breakout boards), external UTD2/U2D2 dependency, lack of standardized documentation/UI for cross-disciplinary users, unverified thermal/electrical safety during unattended automated temperature cycling.
  * **Opportunities:** Serve as a shared multi-school VISTEC characterization asset (IST + MSE); accelerate publications for 4+ ongoing/planned projects; potential open-source hardware publication or replication for other labs.
  * **Threats:** Downtime delaying thesis/paper deadlines; component obsolescence or long procurement lead times; safety hazards (pinch points, thermal burns/fire from heated adhesive stage) if not engineered properly.
  * **Trade-Space Drivers (Cost, Effectiveness, Safety, Usability):** `[INFO NEEDED: Target budget cap in THB/USD and target completion date/semester]`

### 2) Define the mission, business, or operational problem or opportunity to be addressed by a solution.
*NOTE 7 This definition includes the context, any key parameters, and critical business success measures without regard to a specific solution, since the solution can be an operational change, a change to an existing product or service, or a new system.*

* **Draft Entry (Solution-Agnostic Statement):**
  * **`BMA-PROB-01` (Operational Problem):** Researchers across BRAIN Robotics Lab and collaborating VISTEC groups lack a reliable, safe, and easily reconfigurable benchtop capability for automated multi-axis (2D/3D) force-displacement and temperature-cycled characterization. Existing prototype hardware suffers from electrical unreliability, complex setup, and maintenance overhead that impede repeatable experimental data collection.
  * **`BMA-OPP-01` (Strategic Opportunity):** Establish a cost-effective, modular, multi-user characterization capability that accommodates diverse specimen geometries and environmental conditions (including automated thermal cycling), reducing per-project test-rig engineering time and enabling higher-throughput experimental research.
  * **Critical Business Success Measures:**
    1. Reduction in experiment setup/troubleshooting time per user (`[INFO NEEDED: target metric, e.g., < 15 min fixture swap]`).
    2. Hardware/electrical uptime during automated test runs (`[INFO NEEDED: e.g., > 99% run completion without connection drop]`).
    3. Total acquisition/development cost significantly lower than commercial 3-axis testing systems (`[INFO NEEDED: budget target]`).
    4. Adoption by at least 4 distinct research projects within `[INFO NEEDED: timeframe, e.g., 6 months]`.

### 3) Prioritise the potential problem or opportunity against other business needs.
*NOTE 8 This task attempts to develop an understanding of the relative importance of addressing this new business need (the problem or opportunity) versus other business needs that are not part of the new solution. This is especially important when there is a limited amount of resources available.*

* **Draft Entry:**
  * **Priority Level:** High (foundational lab infrastructure supporting 4 active/upcoming researchers: P'Harn, Meng, Gem, Pizza, and Aon).
  * **Comparison Against Competing Lab Needs:** `[INFO NEEDED: How does this rank against other lab equipment/research priorities in terms of funding and engineering hours?]`

---

## c) Characterize the solution space. This activity consists of the following tasks.

### 1) Define preliminary operational concepts and other life cycle concepts.
*NOTE 9 This involves the identification of major stakeholder groups such as customers, users, administrations, regulators, and system owners that are defined in the stakeholder needs and requirements definition process.*  
*NOTE 10 Preliminary life cycle concepts include preliminary acquisition concepts, preliminary deployment concepts, preliminary operational concepts, preliminary support concepts, and preliminary retirement concepts. Operational concepts include high level operational modes or states, operational scenarios, potential use cases, or usage within a proposed business strategy. These concepts enable feasibility analysis and evaluation of alternatives. These concepts are further refined within the stakeholder needs and requirements definition process.*  
*NOTE 11 The operating environment can have vulnerabilities associated with specific security threats and safety hazards. These vulnerabilities are reviewed in association with the product under development. The system and human interfaces are an element of the system assurance context and related vulnerabilities are examined in the context of mission critical threads.*

* **Draft Entry:**
  * **Major Stakeholder Groups (Preliminary):** Lab PI / System Owner, Internal Researchers (P'Harn, Meng, Gem, Aon), External VISTEC Collaborators (Pizza / MSE), Developers/Maintainers, Lab Safety Officer.
  * **Preliminary Life Cycle Concepts:**
    * *Acquisition Concept:* In-house engineering and assembly using COTS mechanical/actuator/sensor parts combined with outsourced PCB fabrication/assembly (`[INFO NEEDED: e.g., JLCPCB/PCBWay]`) and in-house 3D printing.
    * *Deployment Concept:* Benchtop installation in BRAIN Robotics Lab; shared workstation PC or user-laptop USB connection; standard lab AC power.
    * *Operational Concept (High-Level Modes):* Idle/Standby, Homing/Calibration, Manual Jog/Setup, Automated 2D/3D Force-Displacement Sweep, Automated Thermal-Cycled Adhesive Test, Fault/E-Stop.
    * *Support Concept:* Maintained by designated lab engineer/student; spare fuses, load cells, and modular 3D-printed fixtures kept on hand; versioned CAD/ECAD/software in GitHub.
    * *Retirement Concept:* Disassembly into reusable aluminum profiles, motors, and sensors; e-waste disposal of PCBs per VISTEC environmental/safety guidelines.
  * **Preliminary Hazards & Vulnerabilities:** Mechanical pinch/crush hazards from motorized stages; thermal burn/fire hazard from heated adhesive stage; electrical short/overcurrent; data loss or corrupted calibration files during long runs.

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

* **Draft Entry (Trade-Off Matrix — `[INFO NEEDED: Confirm weights & refine scores]`):**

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
  * Baseline Candidate Artefacts: (1) Problem/Opportunity Statement, (2) Preliminary Life Cycle Concepts, (3) Solution Class Trade-Off Matrix & Selection Record (`BMA-DEC-01`), stored under Git version control (`[INFO NEEDED: Define Git tag/baseline naming convention, e.g., v0.1-BMA-Baseline]`).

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
| `STK-02` | Collaborating User (Materials/Adhesives) | Pizza (VISTEC MSE) | Operator, End User | Automated repetitive measurements synchronized with programmable temperature control |
| `STK-03` | Upcoming Users | Aon, Soft Robotics Researchers | Future End User | 3-axis magnetic force sensor & soft actuator characterization; easy onboarding |
| `STK-04` | System Owner / Acquirer | BRAIN Robotics Lab PI (`[INFO NEEDED: Name]`) | Acquirer, Sponsor | Budget compliance, research output, lab asset longevity, safety |
| `STK-05` | Developers & Maintainers | `[INFO NEEDED: Engineer/Student name(s)]` | Developer, Producer, Maintainer, Trainer | Clean PCB/CAD design, easy debugging, spare-parts availability, documentation |
| `STK-06` | Lab Safety & Facilities | VISTEC Lab Safety Officer / Admin | Regulator, Disposer | Electrical/thermal/mechanical safety compliance; e-waste disposal |
| `STK-07` | External Suppliers | PCB fab house, Dynamixel/sensor vendors | Supplier | Standard manufacturable designs (DFM), COTS availability |

### 2) Define the stakeholder needs and requirements definition strategy.
*NOTE 2 Some stakeholders have interests that oppose the system or oppose each other. When the stakeholder interests oppose each other, but do not oppose the system, this process is intended to gain consensus among the stakeholder classes to establish a common set of acceptable requirements. The intent or desires of those that oppose the system, or detractors of the system, are addressed through the risk management process, threat analyses of the system analysis process, or the system requirements for security, adaptability, or resilience. In this case, the stakeholder needs are not satisfied, but rather addressed in a manner to help ensure system assurance and integrity if actions from the detractors are encountered.*

* **Draft Entry:**
  * **Elicitation Methods:** Structured interviews with `STK-01`–`STK-04`, observation of existing prototype test runs, and review of past experimental failures (wiring disconnects, UTD2 setup issues, thermal drift).
  * **Conflict Resolution:** Prioritize shared core capabilities (kinematics, force sensing, reliability) over single-user-only features; accommodate specialized needs (rotational stiffness fixture, heating module) via modular mechanical and electrical expansion interfaces.
  * **Validation Approach:** Joint stakeholder review walkthrough of scenarios and requirements table prior to baseline sign-off.

### 3) Identify and plan for the necessary enabling systems or services needed to support stakeholder needs and requirements definition.
*NOTE 3 This includes identification of requirements and interfaces for the enabling systems. Enabling systems for stakeholder needs and requirements definition include tools for facilitation and requirements Management.*

* **Draft Entry:**
  * Markdown/GitHub-based requirements repository (this worksheet + version control).
  * `[INFO NEEDED: Any additional tools, e.g., Google Forms for user survey, spreadsheets for RTM]`

### 4) Obtain or acquire access to the enabling systems or services to be used.
*NOTE 4 The validation process is used to objectively confirm that the enabling system achieves its intended use for its enabling functions.*

* **Draft Entry:**
  * Repository and documentation templates established; `[INFO NEEDED: Confirm stakeholder access to review drafts]`.

---

## b) Develop the operational concept and other life cycle concepts. This activity consists of the following tasks.

*NOTE 5 Other life cycle concepts can include acquisition concepts, deployment concepts, support concepts, security concepts, and retirement concepts. In this activity, the preliminary life cycle concepts defined within the business or mission analysis process are further developed in the context of specific stakeholder needs, as associated scenarios and interactions are defined. More information on operational concepts can be found in ISO/IEC/IEEE 29148:2018, Clauses 5 and 6; and an annotated outline for a system operational concept is provided in ISO/IEC/IEEE 29148:2018, Annex A.*

### 1) Define context of use within the concept of operations, the preliminary life cycle concepts, and the preferred solution class(es).
*NOTE 6 Context of use is often captured using a context of use description (ISO/IEC 25063). Preliminary life cycle concepts and preferred alternative solution class(es) are developed by the business or mission analysis process.*

* **Draft Entry:**
  * The Configurable Force Bench (`BMA-SOL-03`) operates as a benchtop laboratory instrument in an indoor, climate-controlled university research laboratory (BRAIN Robotics Lab, VISTEC). Users mount a specimen or sensor under test (SUT) using either standard or 3D-printed fixtures onto the aluminum profile frame, connect the bench to a host computer via a single data interface (eliminating the external UTD2), execute manual or scripted multi-axis force/displacement/temperature profiles, and export time-synchronized data for offline analysis.

### 2) Define the context of use and a set of scenarios (or use cases) to identify all required capabilities that correspond to anticipated operational concepts and other life cycle concepts.
*NOTE 7 Scenarios are used to analyse the operation of the system in its intended environment to identify additional needs or requirements that possibly have not been explicitly identified by any of the stakeholders, e.g. legal, regulatory, and social obligations. The context of use of the system is identified and analysed, including the activities that users perform to achieve system objectives, the relevant characteristics of the end users of the system (e.g. expected training, degree of fatigue), the physical environment (e.g. available light, temperature), and any equipment to be used (e.g. protective or communication equipment).*  
*NOTE 8 These scenarios often motivate updates to the operational or other life cycle concepts. Abuse and failure scenarios highlight the need for additional functional requirements (or more specific derived requirements) to mitigate risks that are identified in the abuse or failure scenarios.*

* **Draft Entry (Operational, Support, and Failure/Abuse Scenarios):**
  * **SC-01 (Normal — 2D/3D Force Sensor Calibration):** Operator (`STK-01` / `STK-03`) mounts a 3-axis magnetic force sensor and probe fixture, homes the 2 linear stages and 1 rotational axis, runs an automated 3D grid indentation/loading script, and logs synchronized position, angle, reference load cell force, and SUT readings to CSV/file.
  * **SC-02 (Normal — Rotational Stiffness Testing):** Operator (`STK-01`, P'Harn) swaps in a custom 3D-printed double-spiral fixture onto the aluminum profile base, runs controlled displacement/rotation sweeps, and records force-displacement curves.
  * **SC-03 (Normal — Automated Thermal-Cycled Adhesive Evaluation):** Operator (`STK-02`, Pizza) attaches the heating module and adhesive sample, configures a programmable temperature profile + repetitive pull/shear measurement cycles, and runs the test automatically over an extended period (`[INFO NEEDED: typical test duration, e.g., 1–8 hours]`).
  * **SC-04 (Support — Fixture Reconfiguration & Calibration):** Operator swaps load cell or 3D-printed fixture and performs zero/tare and known-weight calibration check.
  * **SC-05 (Failure/Abuse — Over-Force / Collision):** Misconfigured script commands stage beyond mechanical limit or exceeds load cell rated capacity → system must detect limit switch / force threshold, immediately halt motion, and protect load cell and specimen.
  * **SC-06 (Failure/Abuse — Thermal Runaway / Sensor Disconnect):** Thermocouple/thermistor detaches during adhesive heating → system must detect out-of-range temperature or open sensor, cut heater power immediately, and raise an alert.
  * **SC-07 (Failure/Abuse — Host PC Disconnect / Power Loss):** USB cable unplugged or power lost mid-run → actuators stop safely, heater defaults OFF, and partial data logged up to failure is preserved.

### 3) Characterize the operational environment and the intended users.

* **Draft Entry:**
  * **Physical Environment:** Indoor robotics lab benchtop; ambient temperature ~20–28 °C, relative humidity ~40–70% (non-condensing); standard lab power (`220–240 VAC, 50 Hz` in Thailand); potential EMI from nearby motors/power supplies; magnetic sensor testing requires minimizing stray ferromagnetic/EMI interference near the SUT (`[INFO NEEDED: confirm magnetic shielding/clearance needs for 3-axis magnetic sensors]`).
  * **Intended Users:** Graduate students, postdocs, interns, and collaborating materials-science researchers. Technical skill varies from robotics/embedded experts (`STK-01`) to non-electrical materials researchers (`STK-02`). Fatigue/unattended operation applies during long thermal cycling runs.

### 4) Identify interactions between users and the system and the factors affecting the interactions.
*NOTE 9 Usability requirements take into account human capabilities and skills limitations. Where possible, applicable standards, e.g. ISO 9241-210, and accepted professional practices are used to define: a) physical, mental, and learned capabilities; b) workplace, environment, and facilities, including other equipment in the context of use; c) normal, unusual, and emergency conditions; d) operator and user recruitment, training, and culture.*  
*NOTE 10 If usability is important, usability requirements are planned, specified, and implemented through the life cycle processes. Further information on human-system issues can be found in ISO TS 18152 and information on usability in ISO/IEC TR 25060.*

* **Draft Entry:**
  * **Physical Interactions:** Mounting/unmounting 3D-printed fixtures (tool-accessible fasteners, clear mounting datum), plugging/unplugging keyed/locking sensor and heater cables (mistake-proofing / Poka-Yoke), pressing Emergency Stop (E-Stop) button, observing status LEDs (Power, Ready, Heating/Hot, Fault).
  * **Software/Cognitive Interactions:** Single-cable PC connection, intuitive GUI or documented Python API for scripting custom trajectories/thermal profiles, clear live plots and error messages, minimal onboarding time (`[INFO NEEDED: preferred host software interface — Python library, GUI, ROS2, MATLAB?]`).

### 5) Identify all interface boundaries across which the SoI interacts with external systems.
*NOTE 11 Identifying the interactions between the SoI and the interfacing, enabling, and interoperating systems is helpful for identifying interface boundaries (also see 5.2.3).*

* **Draft Entry (External Interface Boundaries):**
  1. **Electrical Power Boundary:** Lab AC mains (`220 VAC, 50 Hz`) → external/internal DC PSU(s) supplying logic, motors, and heater.
  2. **Host Computer Data Boundary:** Single USB (or Ethernet) interface between CFB Controller PCB and Host PC.
  3. **Specimen / Sensor Under Test (SUT) Boundary:**
     * *Mechanical:* Standardized mounting interface on aluminum frame / stage carriage for 3D-printed fixtures.
     * *Electrical/Data (Optional):* Auxiliary I2C/SPI/ADC or sync-trigger port for reading/synchronizing external SUTs (e.g., 3-axis magnetic sensor). `[INFO NEEDED: Does the CFB PCB read the 3-axis magnetic sensor directly, or does the SUT connect separately to the host PC?]`
  4. **Human-Machine Interface (HMI) Boundary:** Physical E-Stop, status indicators, and Host PC control software.
  5. **Thermal / Environmental Boundary:** Heat dissipation to lab ambient air; localized thermal contact with adhesive test specimen.

### 6) Identify the constraints on a system solution.
*NOTE 12 These result from: — instances or areas of stakeholder-defined solution; — implementation decisions made elsewhere in the system structure; — required use of defined enabling, legacy, or interfacing systems or system elements, resources and staff; or — stakeholder defined affordability objectives. Include those that are unavoidable consequences of existing agreements, management decisions, and technical decisions.*

* **Draft Entry (Constraints):**
  * `CON-01`: Must retain the modular aluminum extrusion frame and support 3D-printed custom fixtures.
  * `CON-02`: Must support existing Dynamixel motors **without** requiring an external UTD2/U2D2 dongle (bus transceiver integrated onto dedicated PCB). `[INFO NEEDED: Specify exact Dynamixel model(s) and protocol — TTL vs. RS-485, Protocol 1.0 vs. 2.0, voltage 12V vs. 24V]`
  * `CON-03`: Must use cost-effective single-axis load cell(s) rather than expensive commercial 6-axis F/T sensors. `[INFO NEEDED: Specify load cell capacity/model(s) currently used]`
  * `CON-04`: Must replace loose jumper wires and off-the-shelf breakout boards with dedicated custom PCB(s) and reliable connectors.
  * `CON-05`: Budget constraint: `[INFO NEEDED: Maximum total BOM + PCB fabrication budget]`.
  * `CON-06`: Schedule constraint: `[INFO NEEDED: Target delivery date / milestone dates]`.
  * `CON-07`: Benchtop footprint constraint: `[INFO NEEDED: Maximum bench dimensions / weight]`.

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
| `STR-01` | Operational / Kinematic | The system shall provide programmable 2-axis linear translation and 1-axis rotational positioning to enable 2D and 3D force-displacement characterization. | Core measurement kinematics | `STN-01` |
| `STR-02` | Force Measurement | The system shall measure applied force using an interchangeable single-axis load cell within `[INFO NEEDED: force range, e.g., 0–50 N]` and accuracy `[INFO NEEDED: e.g., ±0.5% FS]`. | Cost-effective sensing | `STN-02`, `CON-03` |
| `STR-03` | Thermal Cycling | The system shall support a modular, programmable temperature-controlled stage synchronized with automated repetitive force-displacement cycles over `[INFO NEEDED: temp range, e.g., Ambient–150 °C]` with stability `[INFO NEEDED: ±X °C]`. | Adhesive testing | `STN-05`, `SC-03` |
| `STR-04` | Modularity | The system shall preserve an aluminum-profile structural frame with standardized mounting interfaces allowing users to swap 3D-printed custom fixtures in under `[INFO NEEDED: e.g., 15 minutes]`. | Multi-project adaptability | `STN-04`, `CON-01` |
| `STR-05` | Reliability & Integration | The system shall integrate motor communication (eliminating external UTD2), sensor acquisition, and control electronics onto dedicated PCB(s) using secure, keyed connectors. | Eliminates prototype fragility | `STN-03`, `CON-02`, `CON-04` |
| `STR-06` | Safety (Mechanical) | The system shall prevent stage over-travel and load-cell overload through hardware/software limits and provide a readily accessible physical Emergency Stop that immediately removes actuator power. | Critical Quality: Safety | `STN-06`, `SC-05` |
| `STR-07` | Safety (Thermal/Electrical) | The system shall automatically de-energize the heating element upon over-temperature, temperature-sensor fault, or controller disconnect, and provide overcurrent protection on all power rails. | Critical Quality: Safety/Health | `STN-06`, `SC-06`, `SC-07` |
| `STR-08` | Usability & Data | The system shall provide a single-cable host interface, intuitive experiment configuration/scripting, and time-synchronized export of position, angle, force, temperature, and optional SUT data. | Critical Quality: Usability | `STN-07`, `SC-01`–`SC-03` |
| `STR-09` | Maintainability | The system shall be accompanied by complete assembly instructions, schematics, wiring diagrams, calibration SOP, and source code under version control. | Critical Quality: Supportability | `STN-08` |
| `STR-10` | Affordability | The total incremental cost for PCB fabrication, electronics, and enclosure upgrades shall not exceed `[INFO NEEDED: budget limit]`. | Stakeholder constraint | `STK-04`, `CON-05` |

---

## e) Analyse stakeholder needs and requirements. This activity consists of the following tasks.

### 1) Analyse the complete set of stakeholder requirements.
*NOTE 26–27: Check ISO/IEC/IEEE 29148 individual characteristics (necessary, implementation-independent, unambiguous, complete, singular, achievable, verifiable, conforming) and set characteristics (complete, consistent, feasible/affordable, bounded).*

* **Draft Entry (Quality Audit):**
  * *Completeness / Ambiguity Check:* `STR-02`, `STR-03`, `STR-04`, and `STR-10` currently contain `[INFO NEEDED]` placeholders; these must be quantified before baselining to satisfy *unambiguous* and *verifiable* criteria.
  * *Implementation Independence:* `STR-05` references dedicated PCBs and elimination of UTD2 as explicit stakeholder-imposed constraints (`CON-02`, `CON-04`); this is acceptable under ISO 15288 when traced to documented constraints.
  * *Consistency Check:* Verify that the thermal stage (`STR-03`) does not violate the thermal limits of adjacent 3D-printed PLA/PETG fixtures (`STR-04`) or load cell temperature drift (`STR-02`) — requires thermal isolation design.

### 2) Define critical performance measures and quality characteristics that enable the assessment of technical achievement.
*NOTE 28: Measures of Effectiveness (MOEs) and Measures of Suitability (MOSs); ISO/IEC/IEEE 15939, INCOSE-TP-2003-020-01, ISO/IEC 25000.*

* **Draft Entry (MOEs & MOSs):**

| Measure ID | Type | Metric | Target Value | Linked Req |
| :--- | :---: | :--- | :--- | :--- |
| `MOE-01` | MOE | Multi-axis force calibration repeatability (CV or RMSE across repeated runs) | `[INFO NEEDED: e.g., < 1% FS]` | `STR-01`, `STR-02` |
| `MOE-02` | MOE | Automated thermal-cycled test completion rate (unattended runs without fault) | `[INFO NEEDED: e.g., ≥ 99% over N cycles]` | `STR-03`, `STR-05` |
| `MOS-01` | MOS | Mean time to reconfigure fixture & start new test | `[INFO NEEDED: e.g., ≤ 15 min]` | `STR-04`, `STR-08` |
| `MOS-02` | MOS | Mean time to diagnose/recover from a hardware/sensor fault | `[INFO NEEDED: e.g., ≤ 30 min]` | `STR-09` |
| `MOS-03` | MOS | Safety trip response (E-Stop / over-temp / over-force) | 100% pass on all fault injection tests | `STR-06`, `STR-07` |

### 3) Feed back the analysed requirements to applicable stakeholders to validate that their needs and expectations have been adequately captured and expressed.

* **Draft Entry:**
  * `[INFO NEEDED: Schedule review meeting with P'Harn, Meng, Gem, Pizza, Aon, and Lab PI to confirm quantitative targets in STR-01 through STR-10]`

### 4) Resolve stakeholder requirements issues.
*NOTE 29: Resolve requirements violating individual or set characteristics.*

* **Draft Entry:**
  * Open Issue #1: Quantify force range/resolution, stage travel/resolution, temperature range, and budget (`STR-02`, `STR-03`, `STR-10`).
  * Open Issue #2: Clarify whether 3-axis magnetic sensor (`STK-01`/`STK-03`) data acquisition is integrated into the CFB PCB or synced via trigger/PC software (`STR-08`).

---

## f) Manage the stakeholder needs and requirements definition. This activity consists of the following tasks.

### 1) Obtain explicit agreement on the stakeholder requirements.
*NOTE 30: Confirm requirements meet needs, are comprehensible, and conflict resolution preserved intent.*

* **Draft Entry:** `[INFO NEEDED: Sign-off table — Stakeholder Name, Role, Date, Status (Pending/Approved)]`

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
  * **Inside SoI (Configurable Force Bench):** Mechanical frame (aluminum profiles), 2-axis linear stages + 1-axis rotational stage (actuators + limit switches), single-axis load cell assembly, modular heating/temperature stage, custom integrated Controller/Power/AFE PCB(s), enclosure, E-Stop, internal harnesses, firmware, and host control/logging software package.
  * **Outside SoI (External Entities):** Lab AC wall outlet, Host PC hardware/OS, Specimen / Sensor Under Test (SUT), user-specific 3D-printed custom fixtures (interface defined by SoI), human operator.
  * **Boundary Flows:**
    * *Electrical:* `220 VAC 50 Hz` input (or regulated DC brick input `[INFO NEEDED: internal vs external PSU]`).
    * *Data:* USB (or Ethernet) bidirectional command/telemetry stream with Host PC; optional digital sync/I2C/SPI port to SUT.
    * *Mechanical:* Standardized bolted mounting pattern on stage carriage and baseplate; reaction forces absorbed by frame.
    * *Thermal:* Controlled conductive/convective heat transfer at adhesive test surface; passive/active heat dissipation to lab ambient.
    * *Procedural:* Homing, tare/calibration, test profile execution, fault reset.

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
  * **F1 — Multi-Axis Motion Control:** Home, jog, and execute coordinated 2-axis linear (`X`, `Z` or `X`, `Y`) and 1-axis rotational (`θ`) trajectories in Manual and Automated modes.
  * **F2 — Force Acquisition & Conditioning:** Excite, amplify, digitize, filter, tare, and calibrate single-axis load cell output.
  * **F3 — Thermal Control (Modular):** Measure stage temperature and regulate heater power via closed-loop control to follow programmable setpoints/ramps/soaks.
  * **F4 — Time-Synchronized Logging & Host Comms:** Stream/log timestamped position, angle, force, temperature, and optional SUT sync signals over a single host link.
  * **F5 — Safety Monitoring & Interlock:** Continuously monitor E-Stop, travel limit switches, force overload threshold, over-temperature, and watchdog heartbeat; transition to Safe/Fault state immediately upon violation.
  * **F6 — Diagnostics & Calibration (Enabling Function):** Report subsystem health, bus status, and allow zeroing/scale-factor calibration.

### 2) Define necessary implementation constraints.
*NOTE 10: Allocation from higher levels, stakeholder requirements, or solution limitations.*

* **Draft Entry:**
  * `SYS-CONST-01`: Actuator communication bus shall natively interface with Dynamixel servos (`[INFO NEEDED: TTL 5V half-duplex or RS-485, baud rate]`) on the custom PCB without external UTD2 hardware.
  * `SYS-CONST-02`: Structural frame shall use standard aluminum extrusion (`[INFO NEEDED: profile size, e.g., 2020 or 3030]`) with documented mounting hole spacing for 3D-printed fixtures.
  * `SYS-CONST-03`: Load cell interface shall support standard 4-wire/6-wire Wheatstone bridge single-axis load cells.

### 3) Identify system requirements that relate to risks, criticality of the system, or critical quality characteristics.
*NOTE 11: Safety (IEC 61508, ISO 14001), security, external quality factors (ISO/IEC 25030), human-factors/ergonomics (ISO 9241-210).*

### 4) Define system requirements and rationale.
*NOTE 12–14: ISO/IEC/IEEE 29148:2018; baseline, rationale, verification/validation.*

* **Draft Entry (System Requirements Table — Tasks b.1–b.4):**

| Sys Req ID | Category | System Requirement ("The system shall...") | Verif. | Traces To |
| :--- | :--- | :--- | :---: | :--- |
| `SYS-FUNC-01` | Functional | The system shall perform automated homing of both linear axes and the rotational axis upon user command using hardware limit/home sensors. | D | `STR-01` |
| `SYS-FUNC-02` | Functional | The system shall execute scripted multi-axis trajectories (position/velocity waypoints) synchronized with force and temperature acquisition. | D, T | `STR-01`, `STR-03`, `STR-08` |
| `SYS-FUNC-03` | Functional | The system shall provide software tare (zero-offset) and linear calibration scaling for interchangeable single-axis load cells. | D, T | `STR-02` |
| `SYS-FUNC-04` | Functional | When the thermal module is attached, the system shall execute closed-loop temperature control following programmable ramp, soak, and cool-down profiles. | T | `STR-03` |
| `SYS-PERF-01` | Performance | The linear translation stages shall provide a travel range of `[INFO NEEDED: e.g., ≥ 100 mm]`, positioning repeatability of `[INFO NEEDED: e.g., ±0.05 mm]`, and speed range `[INFO NEEDED: mm/s]`. | T | `STR-01` |
| `SYS-PERF-02` | Performance | The rotational stage shall provide an angular range of `[INFO NEEDED: e.g., 0–360° or ±180°]` and angular repeatability of `[INFO NEEDED: e.g., ±0.2°]`. | T | `STR-01` |
| `SYS-PERF-03` | Performance | The force measurement subsystem shall sample at `≥ [INFO NEEDED: e.g., 80 Hz or 500 Hz]` with effective resolution `≤ [INFO NEEDED: e.g., 0.01 N]` and full-scale error `≤ [INFO NEEDED: e.g., ±0.5% FS]`. | T | `STR-02` |
| `SYS-PERF-04` | Performance | The structural frame deflection under maximum rated load (`[INFO NEEDED: e.g., 50 N]`) shall not exceed `[INFO NEEDED: e.g., 0.1 mm]`. | A, T | `STR-02`, `STR-04` |
| `SYS-PERF-05` | Performance | The thermal module shall control specimen temperature from ambient to `[INFO NEEDED: e.g., 150 °C]` within `± [INFO NEEDED: e.g., 1.0 °C]` steady-state error. | T | `STR-03` |
| `SYS-INT-01` | Interface | The controller PCB shall provide a single USB-C (or USB-B) interface to the Host PC for all motion, force, thermal, and diagnostic communications. | I, D | `STR-05`, `STR-08` |
| `SYS-INT-02` | Interface | The controller PCB shall integrate a Dynamixel bus transceiver (`[INFO NEEDED: TTL/RS-485]`) with keyed locking connectors (e.g., Molex/JST) directly on-board. | I, T | `STR-05`, `SYS-CONST-01` |
| `SYS-INT-03` | Interface | All external sensors (load cell, limit switches, temperature sensor) and actuators (motors, heater) shall connect via keyed, strain-relieved connectors preventing reverse/mismated insertion. | I | `STR-05` |
| `SYS-INT-04` | Interface | The system shall expose an auxiliary sync/expansion header (`[INFO NEEDED: e.g., 3.3V/5V I2C/SPI + digital trigger]`) for external SUTs such as 3-axis magnetic sensors. | I, D | `STR-08`, `STK-01`, `STK-03` |
| `SYS-QUAL-01` | Safety | Pressing the physical E-Stop shall hardware-disconnect actuator and heater power within `≤ 100 ms` without relying on firmware execution. | T | `STR-06`, `STR-07` |
| `SYS-QUAL-02` | Safety | The controller shall halt motion within `≤ 50 ms` if any travel limit switch is triggered or measured force exceeds `[INFO NEEDED: e.g., 110% of configured load cell limit]`. | T | `STR-06` |
| `SYS-QUAL-03` | Safety | The thermal subsystem shall include a hardware thermal cutoff (or independent comparator/fuse) and firmware open-sensor/watchdog fault logic that defaults the heater OFF upon any fault or host disconnect. | I, T | `STR-07` |
| `SYS-QUAL-04` | Safety/Elec | All power rails shall include overcurrent protection (fuses/eFuses) and reverse-polarity protection, and the PCB shall be housed in a finger-safe enclosure (IP20 minimum). | I | `STR-07` |
| `SYS-QUAL-05` | Reliability | The system shall complete continuous `[INFO NEEDED: e.g., 8-hour]` automated cycling tests with zero communication drops or corrupted data packets. | T | `STR-05` |

---

## c) Analyse system requirements. This activity consists of the following tasks.

### 1) Analyse the complete set of system requirements.
*NOTE 15–16: Check ISO/IEC/IEEE 29148 quality attributes; identify conflicts/deficiencies.*

* **Draft Entry:**
  * *Conflict / Coupling Check:* High-current heater PWM switching (`SYS-FUNC-04`) can inject electrical noise into microvolt-level load cell bridge measurements (`SYS-PERF-03`) and magnetic SUTs (`SYS-INT-04`). **Action:** Allocate analog/digital ground partitioning, shielding, and low-frequency/zero-crossing heater switching to Architecture & Design.
  * *Completeness Check:* Quantitative targets marked `[INFO NEEDED]` in `SYS-PERF-01`–`05` and `SYS-QUAL-05` must be finalized with stakeholders before architecture lock.

### 2) Define critical performance measures that enable the assessment of technical achievement.
*NOTE 17: Measures of Performance (MOPs) and Technical Performance Measures (TPMs).*

* **Draft Entry (TPMs / MOPs):**

| TPM ID | Parameter | Target | Current Prototype Baseline | Linked Sys Req |
| :--- | :--- | :--- | :--- | :--- |
| `TPM-01` | Load cell noise floor (RMS) | `[INFO NEEDED: e.g., ≤ 0.005 N]` | `[INFO NEEDED: measure current]` | `SYS-PERF-03` |
| `TPM-02` | Force-position timestamp skew | `[INFO NEEDED: e.g., ≤ 5 ms]` | `[INFO NEEDED]` | `SYS-FUNC-02` |
| `TPM-03` | Frame structural stiffness (N/mm) | `[INFO NEEDED: e.g., ≥ 500 N/mm]` | `[INFO NEEDED]` | `SYS-PERF-04` |
| `TPM-04` | Thermal steady-state ripple | `[INFO NEEDED: e.g., ±1.0 °C]` | `[INFO NEEDED]` | `SYS-PERF-05` |
| `TPM-05` | E-Stop cut-off latency | `≤ 100 ms` | N/A (not present) | `SYS-QUAL-01` |

### 3) Feed back the analysed requirements to applicable stakeholders for review.
*NOTE 18: Validation that system requirements are necessary and sufficient.*

* **Draft Entry:** `[INFO NEEDED: Conduct technical review with Lab PI and key users (P'Harn, Pizza) once quantitative values are filled]`

### 4) Resolve system requirements issues.
*NOTE 19: Resolve violations of requirement characteristics.*

* **Draft Entry:** Track open parameter TBDs in the [Information Needed Checklist](#information-needed-checklist) at the end of this document.

---

## d) Manage system requirements. This activity consists of the following tasks.

### 1) Obtain explicit agreement on the system requirements.
* **Draft Entry:** `[INFO NEEDED: Technical Lead & Lab PI approval sign-off]`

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
  * Milestone 1: Architecture Selection & Preliminary Design Review (PDR) — `[INFO NEEDED: Target Date]`.
  * Key Decisions: (a) Centralized vs. Modular Multi-PCB electronics architecture, (b) Host-driven vs. MCU real-time control loop partitioning, (c) Power & safety interlock topology, (d) Modular thermal & SUT expansion bus architecture.

### 2) Define the strategy for system architecture definition.
* **Draft Entry:** Follow ISO/IEC/IEEE 42010/42020 principles: define stakeholder-driven viewpoints (Context, Functional, Physical/Subsystem, Interface/Power-Safety), formulate 3 candidate architectures, evaluate them via weighted decision analysis, and elaborate the selected architecture into traceable system elements.

### 3) Prepare for and plan the support to architecture governance and architecture management efforts of the organization.
* **Draft Entry:** Architecture reviews conducted with BRAIN Robotics Lab PI and senior researchers; changes to architectural interfaces require updating this document and Git pull-request review.

### 4) Identify and plan for the necessary enabling systems or services needed to support system architecture definition efforts.
* **Draft Entry:** Mermaid/SysML diagramming tools (Markdown-native), KiCad / Altium for preliminary block/interface checks, CAD (SolidWorks / Fusion 360) for mechanical envelope verification. `[INFO NEEDED: Confirm lab's preferred ECAD and MCAD tools]`

### 5) Obtain or acquire access to the enabling systems or services to be used in the system architecture definition efforts.
* **Draft Entry:** `[INFO NEEDED: Confirm tool licenses/installations]`

---

## b) Conceptualise the system architecture. This activity consists of the following tasks.

### 1) Characterize the problem space.
* **Draft Entry:** The architecture must reconcile four competing concerns: (1) high-precision low-noise analog load-cell sensing, (2) noisy high-current actuator and thermal switching, (3) plug-and-play modularity for diverse mechanical fixtures and optional heating/SUT modules, and (4) low cost and easy maintainability in a university lab.

### 2) Establish architecture objectives and critical success criteria.
* **Draft Entry:**
  * Minimize external wiring and eliminate external UTD2 dongle.
  * Electrically isolate or cleanly partition analog sensing from motor/heater power.
  * Support optional thermal and SUT modules without modifying the core controller PCB.
  * Guarantee hardware-level safety (E-Stop, over-temp cutoff) independent of software.

### 3) Synthesize potential solution(s) in the solution space.
### 4) Characterize solutions and the trade space.
### 5) Formulate candidate architecture(s).
### 6) Capture architecture concepts and properties.
* **Draft Entry (Candidate Architectures — Tasks b.3–b.6):**
  * **`ARCH-CAND-01` (Single-Board All-in-One Controller PCB + Host PC):** One custom PCB integrates USB-UART/MCU, Dynamixel bus transceiver, load-cell ADC/AFE, limit-switch inputs, heater MOSFET/SSR driver + thermistor/thermocouple interface, E-Stop relay, and auxiliary SUT header. Host PC runs high-level Python/GUI scripts.
  * **`ARCH-CAND-02` (Two-Board Partitioned Architecture: Core Mainboard + Modular Expansion Daughterboards):** A Core Mainboard handles MCU, USB, Dynamixel bus, limit switches, E-Stop, and power distribution; pluggable/cabled daughterboards handle (a) Load Cell AFE (mounted close to load cell to minimize noise) and (b) Optional Thermal Controller Module.
  * **`ARCH-CAND-03` (Embedded SBC / Raspberry Pi + Custom HAT):** Runs Linux/ROS2 locally on an embedded SBC with a custom HAT for Dynamixel, ADC, and heater; users access via network/monitor.

### 7) Relate the architecture to other architectures and to relevant affected entities to help ensure consistency.
* **Draft Entry:** Must align with existing BRAIN Robotics Lab Dynamixel software stacks (`[INFO NEEDED: e.g., Python Dynamixel SDK, ROS2]`), standard VISTEC lab PCs, and existing 3D-printed fixture CAD conventions.

### 8) Coordinate use of architecture by intended users.
* **Draft Entry:** Share interface/mounting definitions with `STK-01`–`STK-03` so custom fixture designers know exact envelope, mounting holes, and electrical connector pinouts.

---

## c) Evaluate the system architecture. This activity consists of the following tasks.

### 1) Determine evaluation objectives and criteria.
### 2) Determine evaluation methods and integrate with evaluation objectives and criteria.
### 3) Collect and review evaluation-related information.
### 4) Analyse architecture concepts and properties and assess the value of the architecture.
### 5) Combine the analyses and assessments into an overall evaluation to select a preferred system architecture solution.

* **Draft Entry (Architecture Trade-Off Evaluation — Tasks c.1–c.5 — `[INFO NEEDED: Review & confirm preferred candidate]`):**

| Evaluation Criterion | Weight | `ARCH-CAND-01` (Single All-in-One PCB) | `ARCH-CAND-02` (Mainboard + Remote AFE / Modular Thermal) | `ARCH-CAND-03` (SBC + HAT) |
| :--- | :---: | :---: | :---: | :---: |
| Analog Signal Integrity (Noise Immunity) | 25% | 3 (Long load-cell wires near motor/heater) | 5 (AFE near load cell; digital bus to mainboard) | 3 (SBC noise + wiring) |
| Modularity & Maintainability | 25% | 3 (Single point of failure/redesign) | 5 (Swap/upgrade thermal or AFE independently) | 4 (Flexible SW, complex OS maintenance) |
| Development Effort & Simplicity | 20% | 5 (1 PCB to design/fab) | 4 (2–3 small simple PCBs) | 2 (Linux/OS + HAT + networking) |
| Reliability & Deterministic Safety | 20% | 4 (MCU real-time loop) | 4 (MCU real-time loop + HW interlocks) | 3 (Non-RT OS risks) |
| Cost | 10% | 5 (Lowest) | 4 (Slightly more connectors/PCBs) | 3 (SBC adds cost) |
| **Weighted Score (out of 5.0)** | **100%** | **3.80** | **4.50 (Tentatively Preferred)** | **3.05** |

### 6) Characterize architecture(s) based on assessment results.
### 7) Formulate findings and recommendations.
### 8) Capture and communicate evaluation results.
* **Draft Entry (Tasks c.6–c.8):**
  * **Tentative Recommendation (`ARCH-DEC-01`):** Select **`ARCH-CAND-02` (Core Mainboard + Remote Load-Cell AFE + Optional Thermal Module)** — *or `ARCH-CAND-01` if short cables and careful PCB layout are sufficient and team prefers a single-PCB build*. `[INFO NEEDED: Confirm whether team prefers ARCH-CAND-01 (1 PCB) or ARCH-CAND-02 (Mainboard + Modular Daughterboards)]`.

---

## d) Elaborate the system architecture. This activity consists of the following tasks.

### 1) Identify or develop architecture viewpoints and model kinds and legends that are governed by these architecture viewpoints.
* **Draft Entry (ISO/IEC/IEEE 42010 Viewpoints):**
  1. **Context & Boundary Viewpoint** — addresses `STK-04`, `STK-06` (external interfaces, power, safety boundaries).
  2. **Logical / Physical Subsystem Viewpoint** — addresses `STK-05` (PCB partitioning, mechanical frame, actuators, sensors).
  3. **Operational / Human Interaction Viewpoint** — addresses `STK-01`–`STK-03` (fixture swap, software workflow, E-Stop).

### 2) Develop models and views of the architecture(s).
*NOTE 7–9: Models of elements, interfaces, allocations, harmonization.*

* **Draft Entry (Logical/Physical Architecture View):**

```mermaid
flowchart LR
    subgraph External["External Entities"]
        AC["Lab Mains (220VAC)"]
        PC["Host PC (Control & Logging SW)"]
        OP["Human Operator"]
        SUT["Specimen / SUT (e.g., 3-Axis Mag Sensor)"]
    end

    subgraph SoI["Configurable Force Bench (SoI)"]
        PSU["Power & Safety Interlock\n(DC PSU + E-Stop + Fuses)"]
        MB["Core Controller PCB\n(MCU + USB + Dynamixel Bus + Interlocks)"]
        MOT["Kinematic Subsystem\n(2x Linear + 1x Rot Dynamixel + Limits)"]
        AFE["Force Sensing Subsystem\n(Single-Axis Load Cell + AFE/ADC)"]
        THM["Modular Thermal Subsystem\n(Heater + Temp Sensor + Cutoff)"]
        MECH["Modular Mechanical Frame\n(Alu Extrusion + 3D-Printed Fixtures)"]
    end

    AC --> PSU
    OP -->|"E-Stop / Setup"| PSU
    OP -->|"Scripts / GUI"| PC
    PC <-->|"USB (Single Cable)"| MB
    PSU -->|"Protected Power"| MB
    PSU -->|"Switched Actuator/Heater Power"| MOT
    PSU -->|"Switched Heater Power"| THM
    MB <-->|"Integrated TTL/RS-485 + Limits"| MOT
    MB <-->|"Digital/Shielded Force Data"| AFE
    MB <-->|"PID Control + Temp Feedback"| THM
    MB <-.->|"Optional Sync/Aux Bus"| SUT
    MOT --- MECH
    AFE --- MECH
    THM --- MECH
    MECH ---|"Mechanical Load & Mounting"| SUT
```

* **Architectural Entities & Requirement Allocation:**

| Entity ID | Architectural Entity | Allocated System Requirements |
| :--- | :--- | :--- |
| `ARCH-ENT-01` | Modular Mechanical Frame & Fixtures | `SYS-PERF-04`, `SYS-CONST-02` |
| `ARCH-ENT-02` | 3-DOF Kinematic Actuation Subsystem | `SYS-FUNC-01`, `SYS-FUNC-02`, `SYS-PERF-01`, `SYS-PERF-02`, `SYS-CONST-01` |
| `ARCH-ENT-03` | Force Sensing & AFE Subsystem | `SYS-FUNC-03`, `SYS-PERF-03`, `SYS-CONST-03` |
| `ARCH-ENT-04` | Core Controller PCB & Firmware | `SYS-FUNC-01`–`04`, `SYS-INT-01`–`04`, `SYS-QUAL-02`, `SYS-QUAL-05` |
| `ARCH-ENT-05` | Modular Thermal Control Subsystem | `SYS-FUNC-04`, `SYS-PERF-05`, `SYS-QUAL-03` |
| `ARCH-ENT-06` | Power Distribution & Hardware Safety Interlock | `SYS-QUAL-01`, `SYS-QUAL-03`, `SYS-QUAL-04` |
| `ARCH-ENT-07` | Host Control & Data Logging Software | `SYS-FUNC-02`, `SYS-FUNC-03`, `SYS-INT-01`, `SYS-QUAL-05` |

### 3) Relate the architecture to other architectures and to relevant affected entities to help ensure consistency of the elaborated system architecture.
* **Draft Entry:** Interfaces with lab PCs (Windows/Linux/macOS USB CDC/Serial) and standard 3D-printer tolerances (FDM ±0.2 mm) verified for consistency.

### 4) Assess the architecture elaboration.
* **Draft Entry:** All 18 system requirements (`SYS-*`) are allocated to at least one architectural entity (`ARCH-ENT-01`–`07`). Safety-critical functions (`SYS-QUAL-01`, `03`, `04`) are allocated to hardware (`ARCH-ENT-06`) rather than solely to software.

### 5) Coordinate use of elaborated architecture by intended users.
* **Draft Entry:** `[INFO NEEDED: Share elaborated block diagram & mounting/connector interfaces with electrical, mechanical, and software contributors]`

---

## e) Manage results of system architecture definition. This activity consists of the following tasks.

### 1) Monitor, assess, and control the system architecture definition activities and tasks.
* **Draft Entry:** Tracked via GitHub issues/milestones against PDR schedule.

### 2) Obtain agreement on the architecture definition.
* **Draft Entry:** `[INFO NEEDED: PDR sign-off by Technical Lead and Lab PI]`

### 3) Provide support to organizational architecture governance and architecture management efforts.
* **Draft Entry:** Publish architecture description in lab GitHub repository for reuse across future VISTEC test benches.

### 4) Record key system architecture decisions and the rationale.
* **Draft Entry:** `ARCH-DEC-01` (Partitioned Mainboard vs. Single-Board trade-off — pending final confirmation); `ARCH-DEC-02` (Hardware E-Stop relay interrupting actuator/heater rails while keeping MCU logic powered for diagnostics/logging).

### 5) Maintain traceability of the system architecture.
* **Draft Entry:** Bi-directional traceability `SYS-*` ↔ `ARCH-ENT-*` maintained in Section 6.4.4(d.2) and mapped forward to `DES-ELM-*` in Clause 6.4.5.

### 6) Provide key artefacts that have been selected for baselines.
* **Draft Entry:** Baseline Candidates: (1) Architecture Trade-Off Report, (2) Architecture Views & Block Diagrams, (3) Element Allocation Matrix.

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
* **Draft Entry:** Parallelize detailed design across 4 domains: (1) ECAD/PCB (schematics, layout, BOM, Gerbers), (2) MCAD (aluminum frame, enclosure, fixture datum plate), (3) Embedded Firmware (MCU real-time control, Dynamixel bridge, safety watchdog), and (4) Host Software (Python API/GUI + CSV/HDF5 logger). Conduct a Critical Design Review (CDR) before ordering PCBs.

### 2) Determine technologies required for each system element comprising the system.
* **Draft Entry (`[INFO NEEDED: Confirm specific part selections]`):**
  * **MCU / USB Controller:** `[INFO NEEDED: e.g., STM32F4/G4, ESP32-S3, RP2040, or Teensy-class MCU + USB-C]`
  * **Dynamixel Interface:** On-board half-duplex TTL transceiver (e.g., `74LVC1G126`/`74HC126` or `SN74LVC2G241`) or RS-485 transceiver (e.g., `MAX485`/`THVD1450`), eliminating UTD2.
  * **Load Cell AFE/ADC:** 24-bit sigma-delta ADC with PGA (e.g., `ADS1256`, `ADS1232`, `NAU7802`, or `HX711` depending on required sampling rate).
  * **Thermal Control:** Low-side MOSFET or Solid-State Relay (SSR) for DC/AC cartridge/silicone heater + RTD (`PT100`/`MAX31865`) or Thermocouple (`MAX31856`) or NTC + hardware thermal fuse/cutoff.
  * **Mechanical:** Standard aluminum extrusion (`2020`/`3030`), linear guides/leadscrews, FDM/SLA 3D-printed custom fixtures (PETG/ABS/PC near heated zones).

### 3) Determine the necessary categories of system characteristics represented in the design.
*NOTE 1: Affordability, agility, assurance, autonomy, availability, complexity, flexibility, interoperability, maintainability, modularity, reliability, resilience, security, usability.*

* **Draft Entry:** Priority design characteristic categories: **Reliability** (PCB + locking connectors), **Modularity** (pluggable sensors/thermal/fixtures), **Safety/Assurance** (hardware E-Stop & thermal cutoff), **Maintainability** (test points, status LEDs, COTS parts), **Affordability** (2- or 4-layer standard PCB, COTS components), **Usability** (single USB cable, keyed connectors).

### 4) Define principles for evolution of the design.
*NOTE 2: Periodic assessment, forecasting obsolescence, replacement over life cycle.*

* **Draft Entry:**
  * Use widely available, multi-sourced COTS components (avoid single-source obscure ICs) to mitigate obsolescence.
  * Reserve spare GPIO/ADC/I2C/CAN pins on a standardized expansion header for future sensors (e.g., soft robotics pneumatic pressure sensors or multi-channel magnetic arrays).
  * Follow semantic versioning (`vMAJOR.MINOR.PATCH`) across PCB revisions, firmware, and host software with compatibility checks on startup.

### 5) Identify and plan for the necessary enabling systems or services needed to support design definition efforts.
* **Draft Entry:** ECAD (`[INFO NEEDED: KiCad / Altium / EasyEDA]`), MCAD (`[INFO NEEDED: SolidWorks / Fusion 360]`), PCB fab & PCBA service (`[INFO NEEDED: JLCPCB / PCBWay]`), 3D printers, lab oscilloscope/multimeter/calibration weights.

### 6) Obtain or acquire access to the enabling systems or services to be used in the design definition efforts.
* **Draft Entry:** `[INFO NEEDED: Confirm software versions, fab accounts, and lab test equipment availability]`

---

## b) Create the system design. This activity consists of the following tasks.

### 1) Allocate system requirements to system elements.
### 2) Transform architectural entities and relationships into design elements.
### 3) Transform architectural characteristics into design characteristics.
*NOTE 4–6: Complete allocation, mapping entities to design elements, and specifying dimensions, materials, margins, data structures.*

* **Draft Entry (Design Element Breakdown — Tasks b.1–b.3):**

| Design ID | Design Element | Parent Arch Entity | Key Design Characteristics & Margins (`[INFO NEEDED]` to be finalized) |
| :--- | :--- | :--- | :--- |
| `DES-ELM-01` | Core Controller PCB (`CFB-MAIN-v1`) | `ARCH-ENT-04`, `06` | 4-layer FR-4 PCB (dedicated GND/PWR planes); USB-C w/ ESD protection; MCU; integrated Dynamixel transceiver; opto/RC-filtered limit switch inputs; E-Stop relay coil circuit; reverse-polarity & fuse protection (≥ 25% current margin). |
| `DES-ELM-02` | Load Cell AFE Module (`CFB-AFE-v1`) | `ARCH-ENT-03` | 24-bit PGA ADC + low-noise LDO excitation reference; differential RC anti-aliasing filter; shielded 4/6-pin aviation or JST-XH locking connector; SPI/I2C digital link to `DES-ELM-01`. |
| `DES-ELM-03` | Modular Thermal Controller (`CFB-THM-v1`) | `ARCH-ENT-05` | Isolated heater driver (MOSFET/SSR rated ≥ 2× max heater current); RTD/thermocouple amplifier; hardware thermal cutoff switch; hot-surface LED indicator; thermal barrier spacer (PEEK/PTFE/mica) isolating frame & load cell. |
| `DES-ELM-04` | Aluminum Frame, Stages & Enclosure | `ARCH-ENT-01`, `02` | Aluminum extrusion frame; 2x linear stages + 1x rotary stage with Dynamixel actuators; optical/mechanical endstops; 3D-printed/laser-cut IP20 electronics enclosure with panel-mount USB-C, power switch, and E-Stop. |
| `DES-ELM-05` | Embedded Firmware (`cfb-fw`) | `ARCH-ENT-04` | Deterministic control/sampling loop; Dynamixel Protocol 2.0/1.0 packet handler; hardware watchdog (timeout `[INFO NEEDED: e.g., 500 ms]`); safety state machine; binary/JSON framed USB protocol. |
| `DES-ELM-06` | Host Software (`cfb-host`) | `ARCH-ENT-07` | Python package + optional GUI; trajectory/thermal profile runner; live plotting; CSV/HDF5 logger with metadata header (calibration factors, timestamp, user, fixture ID). |

### 4) Define the necessary design enablers.
*NOTE 7: Standards, equations, algorithms, design rules, heuristics.*

* **Draft Entry:**
  * **Standards:** IPC-2221 (PCB trace width/clearance for motor & heater currents), ISO 13850 (E-Stop principles), USB-IF ESD/power guidelines.
  * **Analytical Models / Equations:** Beam deflection calculation for aluminum frame stiffness (`δ = FL³ / 3EI`), PID tuning model for thermal stage, ADC effective number of bits (ENOB) & load-cell sensitivity calculation (`ΔV = V_exc · S · F / F_max`).

### 5) Examine design alternatives.
*NOTE 8–9: Trade-offs and NDI/COTS reuse.*

* **Draft Entry (Key Element-Level Trade-Offs — `[INFO NEEDED: Finalize selections]`):**
  * *Load Cell ADC:* `HX711` (low cost, max 80 SPS, limited noise immunity) vs. `ADS1256` / `ADS1232` (higher SPS, better noise/PGA, higher cost).
  * *Dynamixel Bus Bridge:* Dedicated USB-UART bridge IC (`FT232RL`/`CP2102N`) + MCU via USB hub vs. MCU native USB-CDC bridging/controlling Dynamixel directly (eliminates hub IC, enables MCU-side safety interlocks).
  * *Heater Supply:* Low-voltage DC (24V DC cartridge/silicone pad — much safer for lab prototyping) vs. Mains 220 VAC + SSR (higher power, stricter safety/insulation requirements). **Draft Recommendation:** 24V DC heater if thermal power requirement (`[INFO NEEDED: Watts]`) allows.
  * *NDI / COTS Reuse:* Reuse existing aluminum profiles, Dynamixel servos, linear stages, and load cells.

### 6) Refine or define the interfaces between the system elements and with external entities.
*NOTE 10: Detailed Interface Control Definitions (ICDs).*

* **Draft Entry (Preliminary Internal & External ICD Table):**

| ICD ID | Source Element | Target Element | Physical / Connector | Protocol / Signal | Electrical / Mechanical Spec |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DES-ICD-01` | Host PC | `DES-ELM-01` (Main PCB) | Panel-mount USB-C | USB-CDC Serial | 5V logic/VBUS sense; ESD protected |
| `DES-ICD-02` | `DES-ELM-01` | Dynamixel Motors (`DES-ELM-04`) | Keyed Molex/JST 3- or 4-pin | Half-duplex TTL or RS-485 | `[INFO NEEDED: 12V or 24V, max A, baud]` |
| `DES-ICD-03` | `DES-ELM-01` | `DES-ELM-02` (Load Cell AFE) | Shielded keyed 6-pin | SPI / I2C + DRDY | 3.3V/5V low-noise rail |
| `DES-ICD-04` | `DES-ELM-01` | `DES-ELM-03` (Thermal Mod) | Keyed power + signal conn | PWM/Enable + SPI/Analog + Fault | `[INFO NEEDED: 24V DC, max A]` |
| `DES-ICD-05` | Limit Switches | `DES-ELM-01` | Keyed JST-XH 3-pin | Digital NC (Normally Closed) | Fail-safe open-wire detection |
| `DES-ICD-06` | E-Stop Switch | Power Rail (`DES-ELM-01`) | Panel-mount latching NC | Hardwired relay coil interrupt | Cuts motor & heater power directly |
| `DES-ICD-07` | `DES-ELM-01` | External SUT (Aux) | Keyed 6-pin header | I2C/SPI + Sync Trigger | 3.3V logic, ESD protected |
| `DES-ICD-08` | `DES-ELM-04` | Custom 3D-Printed Fixtures | `[INFO NEEDED: M4/M5 bolt grid]` | Mechanical datum | Documented CAD template |

### 7) Establish the design artefacts.
*NOTE 11: Formalized artefacts per technology.*

* **Draft Entry (Planned Design Artefacts):**
  * **Electronics:** KiCad/Altium schematics, PCB layout, Gerber/Drill/CPL files, BOM (with LCSC/DigiKey MPNs), wiring harness diagram.
  * **Mechanics:** CAD assembly (STEP/native), 2D drawings for frame cuts, STL/STEP templates for custom fixture mounting plate, enclosure files.
  * **Firmware & Software:** Git repositories (`firmware/`, `host_sw/`), communication protocol specification, API docs.
  * **Operations:** Assembly guide, Calibration SOP, Safety & Quick-Start guide.

### 8) Capture the design.
*NOTE 12: Sufficient to procure or realise the system elements.*

* **Draft Entry:** All design artefacts above will be committed to the `Configurable Force Bench` repository under structured folders (`/docs`, `/hardware/pcb`, `/hardware/cad`, `/firmware`, `/software`) prior to fabrication.

---

## c) Evaluate the system design. This activity consists of the following tasks.

*NOTE 13–15: Feeds verification; evaluate against expected design properties, requirements, risks, ease of integration, usability, maintainability, disposal.*

### 1) Analyse each system design alternative against criteria developed from expected design properties and characteristics.
### 2) Assess each system design alternative for how well it meets the stakeholder requirements and system requirements.
### 3) Combine the analyses and assessments into an overall evaluation to select a preferred system design solution.

* **Draft Entry (CDR Design Evaluation Plan — Tasks c.1–c.3):**
  * Perform peer Schematic & PCB Design Rule Check (DRC) + Electrical Rule Check (ERC) focusing on power rail current capacity, ground partitioning, and safety interlock fail-safe behavior.
  * Perform mechanical clearance & thermal-isolation review (verify 3D-printed parts do not exceed glass transition temperature `T_g` during adhesive tests).
  * Assess Design for Manufacturability (DFM) and Design for Assembly (DFA) against selected PCB fab capabilities.
  * Conduct risk review (FMEA) covering `SC-05` (over-force), `SC-06` (thermal runaway), and `SC-07` (power/comms loss).
  * `[INFO NEEDED: Record actual CDR evaluation results once schematics/CAD are drafted]`

---

## d) Manage results of design definition. This activity consists of the following tasks.

### 1) Obtain agreement on the design.
* **Draft Entry:** `[INFO NEEDED: CDR Approval Sign-off before PCB fabrication order]`

### 2) Map design characteristics up to the system elements.
*NOTE 16–17: Traceability up to architectural entities and feedback to architecture.*

* **Draft Entry:** Each `DES-ELM-01`–`06` maps directly to `ARCH-ENT-01`–`07` (see Section 6.4.5(b.1–b.3)). Any physical constraints discovered during PCB layout or CAD (e.g., enclosure thermal buildup or connector clearances) will be fed back to update Clause 6.4.4 architecture views.

### 3) Record key design decisions and the rationale.
* **Draft Entry:**
  * `DES-DEC-01`: Use Normally-Closed (NC) limit switches (`DES-ICD-05`) so a broken wire triggers a safe fault rather than silent over-travel.
  * `DES-DEC-02`: `[INFO NEEDED: Record final MCU, ADC, heater voltage, and connector family choices]`

### 4) Maintain traceability of the system design.
* **Draft Entry:** End-to-end bi-directional traceability chain: `BMA-*` ↔ `STK-*` ↔ `STN-*` ↔ `STR-*` ↔ `SYS-*` ↔ `ARCH-ENT-*` ↔ `DES-ELM-*` / `DES-ICD-*`.

### 5) Provide key artefacts that have been selected for baselines.
* **Draft Entry:** Baseline Candidates (Design Baseline / CDR): Schematics, PCB Gerbers & BOM, Mechanical CAD & Fixture Datum Drawing, ICD Table, Firmware/Host Protocol Spec, and Verification Plan.

---

# Information Needed Checklist

To complete this worksheet together and lock the baselines, let's fill in the following details:

1. **Project & Governance (6.4.1 / 6.4.2)**
   * Author name(s), Technical Lead, and Lab PI name.
   * Target budget cap (THB or USD) and target milestone dates (PDR, CDR, prototype build).
2. **Existing Hardware Inventory & Constraints (6.4.2 / 6.4.3)**
   * Exact Dynamixel motor model(s), supply voltage (12V vs. 24V), and bus type (TTL vs. RS-485, Protocol 1.0 vs. 2.0).
   * Current linear stage travel range, leadscrew pitch/resolution, and aluminum extrusion profile size (e.g., 2020 or 3030).
   * Single-axis load cell model(s), rated force capacity (e.g., 5 N, 20 N, 50 N), and required accuracy/sampling rate.
3. **Thermal & Adhesive Testing Specs — Pizza's Use Case (6.4.2 / 6.4.3)**
   * Target temperature range (e.g., Ambient to 150 °C?), accuracy/stability (±°C), ramp rate, heater power (Watts), and typical automated run duration.
4. **SUT & Host Software Integration (6.4.2 / 6.4.3 / 6.4.5)**
   * Does the 3-axis magnetic sensor connect directly to the CFB PCB (I2C/SPI) or separately to the Host PC? Any magnetic-field clearance requirements?
   * Preferred host software stack (Python script/API, GUI, ROS2, MATLAB?).
5. **Architecture & Component Preferences (6.4.4 / 6.4.5)**
   * Preference between `ARCH-CAND-01` (single all-in-one PCB) vs. `ARCH-CAND-02` (core mainboard + remote load-cell AFE + modular thermal board).
   * Preferred MCU family (e.g., STM32, ESP32, RP2040), ECAD tool (KiCad/Altium), and MCAD tool (SolidWorks/Fusion 360).
