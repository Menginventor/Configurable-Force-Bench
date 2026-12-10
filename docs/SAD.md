# System Architecture Description (SAD)

> **Architecture Description (`CFB-SAD-001`):** Prepared in conformance with **ISO/IEC/IEEE 42010:2022** (Clauses 6 & 8) and **ISO/IEC/IEEE 15288:2023** (Clauses 6.4.4 & 6.4.5, Annex C.6), synthesized from `System_Process_Design_Worksheet.md` (`Rev 0.4`) and `sad_design_answers.json`.

| Field | Value |
| :--- | :--- |
| **Document ID** | `CFB-SAD-001` |
| **Entity of Interest (EoI)** | Configurable Force Bench (CFB) |
| **Organization** | BRAIN Robotics Laboratory, School of Information Science and Technology (IST), VISTEC |
| **Revision** | `Rev 0.1` (Aligned with Worksheet `Rev 0.4` / `v0.4.0-sad-pdr`) |
| **Baseline Status** | PDR Baseline Candidate |
| **Architect / Author** | Dhamdhawach Horsuwan (PhD Student, Project Owner) |
| **Approving Authority** | Prof. Poramate Manoonpong (Lab PI) |
| **Reviewers** | P'Harn, Pizza, Aon, Lian |
| **Date** | 2026-12-11 |
| **Standards Conformance** | ISO/IEC/IEEE 42010:2022 (Clause 6 & Clause 8); ISO/IEC/IEEE 15288:2023 (§6.4.4–6.4.5) |
| **Related Specs** | [Portal](../index.html) · [BRS](BRS.md) · [StRS](StRS.md) · [SyRS](SyRS.md) · [SAD](SAD.md) · [ADR](ADR.md) · [RTM](RTM.md) |

## Revision History

| Revision | Date | Author(s) | Status | Summary of Changes |
| :--- | :--- | :--- | :--- | :--- |
| `Rev 0.1` | 2026-12-11 | Dhamdhawach Horsuwan | PDR Baseline Candidate | Initial ISO/IEC/IEEE 42010:2022-conforming System Architecture Description (`CFB-SAD-001`) generated from all 24 SAD & Design questionnaire inputs (`SAD-Q01`–`SAD-Q24`): defines 6 perspectives, 6 concerns, 7 aspects, 6 viewpoints/views (`VP-01`–`06` / `VIEW-01`–`06`), 5 correspondence methods (`CM-01`–`05`), 6 full Architecture Decision Records (`ADR-01`–`06`), and §6.4.5 Design Definition bridge. |

---

## 1. Architecture Description Identification & Overview (ISO 42010 §6.1)

### 1.1 Entity of Interest (EoI) & Scope Boundary

* **Entity of Interest (EoI):** **Configurable Force Bench (CFB)** — a portable, modular, multi-axis force-displacement and thermal-cycled characterization instrument for BRAIN Robotics Lab and collaborating VISTEC research groups.
* **Included Inside EoI:** Portable `2060` aluminum extrusion frame (`≤ 400 × 400 × 400 mm`), 2× linear leadscrew stages (`150 mm` travel, `1 mm/rev`, `≤ 10 mm/s`) + 1× rotary stage (`±180°`), 3× Normally-Closed (NC) axis limit switches, **2 onboard + 2 external identical-capability load-cell amplifier channels** (`≥ HX711`-equivalent `10 Hz` baseline, targeting `≥ 100 Hz`), modular `Ambient (20–40 °C) to 120 °C` (`≤ 30 W`) custom PCB heating stage, custom `ESP32-S3` Controller PCB (`CFB-MAIN-v1`) with polarized `XT30` `12 V` inlet, dual `TTL`/`RS-485` `Dynamixel 2.0` buses, `3× A4988` StepStick sockets, onboard `microSD` logger, hardware E-Stop interlock, `JST` harnesses, embedded firmware (`cfb-fw`), and multi-persona host suite (`Python API`, `Python GUI`, Zero-Install `WebSerial`/`WebBLE` Web UI).
* **Excluded (External Environment):** External regulated `12 V DC` (`5 A` nominal) adapter/SMPSU on `220 VAC 50 Hz` lab mains, Host PC/browser OS, test specimens and external Sensors Under Test (e.g., `STM32`-based `TLV` 3-axis magnetic sensor), and user-specific 3D-printed custom fixtures (interfacing via SoI-defined `M3`/`M5` datum).

### 1.2 Expected Environment

* **Operational Environment:** Indoor climate-controlled robotics laboratory benchtop (BRAIN Robotics Lab, IST, VISTEC), `20–40 °C` ambient temperature, non-condensing humidity, powered from `220 VAC 50 Hz` mains via an external `12 V DC, 5 A` supply. Supports both attended sensor calibration and unattended repetitive adhesive thermal-fatigue cycles lasting **up to `24 hours` per sample**.
* **Development & Production Environment:** `EasyEDA` (ECAD) → `JLCPCB` (PCB fabrication/PCBA), `Onshape` (MCAD) → in-house FDM/SLA 3D printing, GitHub version control, and lab bench verification instruments (oscilloscope, digital multimeter, calibration weights).

### 1.3 Intended Purpose, Milestones & Conformance Claim

* **Intended Purpose:** (1) Guide detailed EasyEDA PCB, Onshape MCAD, `ESP32-S3` firmware, and host software implementation; (2) serve as the formal **Week-1 PDR baseline** for approval by **Prof. Poramate Manoonpong**; and (3) establish stable, documented `M3`/`M5` mechanical, `JST`/`XT30` electrical, and `Dynamixel 2.0` expansion interfaces for current and future VISTEC researchers.
* **Key Governance Milestones:**
  * **PDR (Architecture Freeze):** Week 1 (`~2026-12-12`)
  * **CDR (EasyEDA / Onshape Freeze & `JLCPCB` Order):** Week 2 (`~2026-12-19`)
  * **Working Verified Bench:** Month 1 (`~2027-01-05`)
  * **Multi-Project Adoption:** Within 6 months
* **Conformance Claim (ISO/IEC/IEEE 42010:2022 Clause 4 & Annex C.6):** This Architecture Description conforms to **ISO/IEC/IEEE 42010:2022 Clause 6** (AD Specification) and **Clause 8** (Viewpoint and Model Kind Specifications) without tailoring, and satisfies **ISO/IEC/IEEE 15288:2023 Clause 6.4.4** (System Architecture Definition) and **Clause 6.4.5** (Design Definition bridge).

---

## 2. Stakeholders, Perspectives, Concerns & Aspects (ISO 42010 §6.2–6.5)

### 2.1 Fundamental Stakeholders, Impacts & Constraints (ISO 42010 §6.2)

| Stakeholder ID | Stakeholder Group & Representatives | Life Cycle Role(s) | Architectural Impact (Current & Future) |
| :--- | :--- | :--- | :--- |
| [`STK-01`](StRS.md#stk-01) | Sensor Calibration Users (P'Harn, Meng, Gem) | Operator, End User | Eliminates fragile jumpers & external UTD2; unifies `STM32` `TLV` 3-axis magnetic SUT & actuators on native `Dynamixel 2.0` bus. |
| [`STK-02`](StRS.md#stk-02) | Adhesive / Thermal User (Pizza, VISTEC MSE) | Operator, End User | Enables zero-install `WebSerial`/`WebBLE` control and `≤ 24 h` autonomous `Ambient–120 °C` (`≤ 30 W`) fatigue cycling with `microSD` CSV logs. |
| [`STK-03`](StRS.md#stk-03) | Upcoming Users (Aon, Lian, Soft Robotics) | Future End User | Provides `Python API` (Aon), `Python GUI` (Lian), `M3`/`M5` fixture templates, and `3× A4988` stepper + 2 external AFE expansion ports. |
| [`STK-04`](StRS.md#stk-04) | System Owner / Lab PI (Prof. Poramate Manoonpong) | Acquirer, Approver | Ensures `≤ 10,000 THB/set` affordability, multi-year lab reuse, and hardware-enforced electrical/thermal safety. |
| [`STK-05`](StRS.md#stk-05) | Developer & Maintainer (Dhamdhawach Horsuwan) | Architect, Developer, Maintainer | Simplifies PCB/CAD maintenance via `EasyEDA`/`Onshape`/`JLCPCB`, hand-crimpable `JST`, socketed `A4988`, and uniform 4-ch load-cell AFE circuits. |
| [`STK-06`](StRS.md#stk-06) | Lab Safety & Facilities (VISTEC Safety Officer) | Regulator, Disposer | Enforces hardware E-Stop (`≤ 100 ms`), `12 V` low-voltage safety (no internal mains), thermal cutoff (`~135–150 °C`), and IP20 enclosure. |
| [`STK-07`](StRS.md#stk-07) | External Suppliers (`JLCPCB`, COTS Vendors) | Supplier | Requires manufacturable 4-layer DFM design using multi-sourced COTS components. |

* **Known Resource Limitations & Constraints (§6.2):** Incremental BOM + PCB budget capped at **`10,000 THB` per set**; single primary developer (Dhamdhawach Horsuwan); compressed 1-week PDR / 1-week CDR / 1-month realization schedule.
* **Non-Conformances (§6.2):** None. All ISO/IEC/IEEE 42010:2022 Clause 6 & 8 provisions are addressed (verified in [Appendix A](#appendix-a-isoiecieee-420102022-conformance-checklist)).

### 2.2 Stakeholder Perspectives (ISO 42010 §6.3)

| Perspective ID | Stakeholder Perspective | Associated Stakeholders | Resulting Concerns |
| :--- | :--- | :--- | :--- |
| <a id="persp-01"></a>`PERSP-01` | Operational & User Experience | [`STK-01`](StRS.md#stk-01), [`STK-02`](StRS.md#stk-02), [`STK-03`](StRS.md#stk-03) | [`CONC-01`](#conc-01), [`CONC-02`](#conc-02), [`CONC-03`](#conc-03) |
| <a id="persp-02"></a>`PERSP-02` | Logical & Functional Control | [`STK-01`](StRS.md#stk-01)–[`STK-05`](StRS.md#stk-05) | [`CONC-02`](#conc-02), [`CONC-03`](#conc-03), [`CONC-04`](#conc-04) |
| <a id="persp-03"></a>`PERSP-03` | Electrical & Signal Integrity | [`STK-05`](StRS.md#stk-05) | [`CONC-01`](#conc-01), [`CONC-04`](#conc-04), [`CONC-05`](#conc-05) |
| <a id="persp-04"></a>`PERSP-04` | Mechanical, Spatial & Thermal | [`STK-01`](StRS.md#stk-01), [`STK-02`](StRS.md#stk-02), [`STK-05`](StRS.md#stk-05) | [`CONC-02`](#conc-02), [`CONC-04`](#conc-04), [`CONC-06`](#conc-06) |
| <a id="persp-05"></a>`PERSP-05` | Safety & System Assurance | [`STK-04`](StRS.md#stk-04), [`STK-06`](StRS.md#stk-06) | [`CONC-04`](#conc-04) |
| <a id="persp-06"></a>`PERSP-06` | Development, Cost & Maintainability | [`STK-04`](StRS.md#stk-04), [`STK-05`](StRS.md#stk-05), [`STK-07`](StRS.md#stk-07) | [`CONC-01`](#conc-01), [`CONC-02`](#conc-02), [`CONC-06`](#conc-06) |

### 2.3 Fundamental Architecture Concerns (ISO 42010 §6.4)

| Concern ID | Priority | Fundamental Concern (Interrogative Form per §6.4 Note 3) | Stakeholders Holding Concern |
| :--- | :---: | :--- | :--- |
| <a id="conc-01"></a>`CONC-01` | 1 | **Reliability & Integration:** How does the architecture eliminate loose jumpers, breakout boards, and external UTD2 adapters while ensuring robust lab operation? | [`STK-01`](StRS.md#stk-01)–[`STK-05`](StRS.md#stk-05) |
| <a id="conc-02"></a>`CONC-02` | 2 | **Modularity & Flexibility:** How can researchers swap fixtures (`M3`/`M5`), actuators (`12 V` Dynamixel or `3× A4988` steppers), interchangeable load cells (`2` onboard + `2` external), and Pizza's `30 W` heater without redesigning the core PCB? | [`STK-01`](StRS.md#stk-01), [`STK-02`](StRS.md#stk-02), [`STK-03`](StRS.md#stk-03), [`STK-05`](StRS.md#stk-05) |
| <a id="conc-03"></a>`CONC-03` | 3 | **24-Hour Autonomy & Multi-Persona Usability:** How does the system guarantee zero data loss during `≤ 24 h` repetitive thermal-fatigue cycles while serving Python API (Aon), Python GUI (Lian), and Zero-Install WebSerial/WebBLE (Pizza) users? | [`STK-01`](StRS.md#stk-01), [`STK-02`](StRS.md#stk-02), [`STK-03`](StRS.md#stk-03) |
| <a id="conc-04"></a>`CONC-04` | 4 | **Safety & Fault Tolerance:** How are physical E-Stop (`≤ 100 ms`), 3-axis limit/100% overload halt (`≤ 50 ms`), and `120 °C` thermal runaway protection guaranteed independent of host PC or firmware hangs? | [`STK-02`](StRS.md#stk-02), [`STK-04`](StRS.md#stk-04), [`STK-05`](StRS.md#stk-05), [`STK-06`](StRS.md#stk-06) |
| <a id="conc-05"></a>`CONC-05` | 5 | **Analog Signal Integrity:** How are microvolt-level load-cell signals (`≥ 10 Hz` baseline, `≥ 100 Hz` target) protected from stepper, `RS-485`, and `30 W` heater PWM switching noise? | [`STK-01`](StRS.md#stk-01), [`STK-03`](StRS.md#stk-03), [`STK-05`](StRS.md#stk-05) |
| <a id="conc-06"></a>`CONC-06` | 6 | **Affordability, Portability & Serviceability:** How does the system stay within `10,000 THB/set`, fit a portable `≤ 400 × 400 × 400 mm` `2060` cube, and achieve `≤ 15 min` fixture swap and `≤ 30 min` fault recovery? | [`STK-04`](StRS.md#stk-04), [`STK-05`](StRS.md#stk-05), [`STK-07`](StRS.md#stk-07) |

### 2.4 Architecture Aspects (ISO 42010 §6.5)

| Aspect ID | Aspect Name | Character of EoI Captured | Related Concerns |
| :--- | :--- | :--- | :--- |
| <a id="asp-01"></a>`ASP-01` | Structural | Decomposition into mechanical, electrical, firmware, and software subsystems (`ARCH-ENT-01`–`07`). | [`CONC-01`](#conc-01), [`CONC-02`](#conc-02), [`CONC-06`](#conc-06) |
| <a id="asp-02"></a>`ASP-02` | Functional | System functions (`F1`–`F6`) and allocation of `SYS-*` requirements across MCU and host tiers. | [`CONC-02`](#conc-02), [`CONC-03`](#conc-03) |
| <a id="asp-03"></a>`ASP-03` | Behavioural (State & Timing) | Operational modes, `≤ 24 h` repetitive thermal-fatigue state machine, and deterministic safety timing (`≤ 50 ms` / `≤ 100 ms`). | [`CONC-03`](#conc-03), [`CONC-04`](#conc-04) |
| <a id="asp-04"></a>`ASP-04` | Connectivity & Interface | Physical connectors (`XT30`, `JST`, `USB-C`), buses (`TTL`/`RS-485` `Dynamixel 2.0`, `A4988`, `SPI`/`I2C`), and 9 ICDs (`DES-ICD-01`–`09`). | [`CONC-01`](#conc-01), [`CONC-02`](#conc-02), [`CONC-05`](#conc-05) |
| <a id="asp-05"></a>`ASP-05` | Power & Safety | `12 V 5 A` power distribution, switched vs. always-on rails, hardwired E-Stop relay, analog/digital GND partitioning, thermal cutoff. | [`CONC-04`](#conc-04), [`CONC-05`](#conc-05) |
| <a id="asp-06"></a>`ASP-06` | Thermal & Physical Spatial | `2060` portable cube (`≤ 400³ mm`), `150 mm` linear & `±180°` rotary envelopes, `M3`/`M5` fixture datum, and `PEEK`/`PTFE`/`FR-4` `120 °C` standoffs. | [`CONC-02`](#conc-02), [`CONC-04`](#conc-04), [`CONC-06`](#conc-06) |
| <a id="asp-07"></a>`ASP-07` | Informational & Data | Onboard `microSD` FATFS CSV schema, `WebSerial`/`WebBLE`/Python telemetry framing, and calibration metadata. | [`CONC-03`](#conc-03) |

---

## 3. Architecture Conceptualization & Trade-Off Evaluation (ISO 15288 §6.4.4b–c)

### 3.1 Candidate Architectures & Weighted Selection

Four candidate architectures within preferred solution class [`BMA-SOL-03`](BRS.md#bma-sol-03) were synthesized and evaluated against five weighted criteria (provisional weights pending Week-1 PDR sign-off):

| Evaluation Criterion | Weight | `ARCH-CAND-01` (All-in-One PCB) | `ARCH-CAND-02` (Pure Remote Daughterboards) | <a id="arch-hyb-01"></a>`ARCH-HYB-01` (Hybrid: 2 Onboard + 2 External Uniform AFEs) | `ARCH-CAND-03` (SBC + HAT) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Analog Signal Integrity (Noise Immunity) | 25% | 3 (Long analog leads) | 5 (AFE next to cell) | **5** (Isolated onboard AFEs + 2 identical remote AFE modules) | 3 (SBC noise) |
| Modularity & Maintainability | 25% | 3 (Fixed onboard only) | 4 (Always needs daughterboards) | **5** (Dynamixel + `3× A4988` + 2 Int + 2 Ext AFEs) | 4 (OS maintenance) |
| Development Effort & Simplicity | 20% | 5 (1 PCB) | 4 (Multiple boards) | **4** (Identical AFE circuit replicated onboard & remote) | 2 (Linux + HAT) |
| Reliability & Deterministic Safety | 20% | 4 (`ESP32-S3` RT loop) | 4 (`ESP32-S3` RT loop) | **5** (`ESP32-S3` `24 h` standalone + `microSD` + HW E-Stop) | 3 (Non-RT OS) |
| Cost (`≤ 10,000 THB/set`) | 10% | 5 (Lowest) | 4 (Extra boards) | **5** (Fits `10,000 THB` `JLCPCB` budget) | 3 (SBC cost) |
| **Weighted Score (out of 5.00)** | **100%** | **3.80** | **4.30** | **4.80 (Selected)** | **3.05** |

### 3.2 Alignment with Related Architectures

`ARCH-HYB-01` aligns directly with: (1) **Dynamixel Protocol 2.0/1.0** (`TTL` and `RS-485`) shared by both 12 V actuators and the lab's `STM32`-based `TLV` 3-axis magnetic SUT; (2) **StepStick `A4988`** socket pinout standard; (3) **`2060` aluminum extrusion** & `M3`/`M5` fixture CAD templates in `Onshape`; and (4) **W3C `WebSerial`/`WebBLE`** browser APIs and BRAIN Robotics Lab Python workflows.

---

## 4. Architecture Description Framework, Viewpoints & Model Kinds (ISO 42010 §6.6, §7, §8)

### 4.1 Tailored ADF, ADLs & Rationale (ISO 42010 §7 & §6.10.2)

* **Architecture Description Framework (ADF):** Lightweight tailored ISO/IEC/IEEE 42010:2022 + 15288:2023 multi-viewpoint framework (6 viewpoints + 5 correspondence methods). *Rationale:* Avoids heavyweight enterprise ADF overhead (DoDAF/UAF) while providing full Clause 6 & 8 conformance within the 1-month lab build schedule.
* **Architecture Description Languages (ADLs) & Model Kinds (§8.2):**
  * `MK-01` **Mermaid Block / Flowchart Diagrams (`v1.0`):** Context boundaries, subsystem topology, and power/safety interlock chains.
  * `MK-02` **Mermaid State Machine Diagrams (`v1.0`):** Operational modes, `≤ 24 h` repetitive fatigue cycling, and safety fault transitions.
  * `MK-03` **Structured Allocation & ICD Tables (`v1.0`):** Formal requirement-to-entity allocation, connector/protocol ICDs, power budgets, and correspondences.
  * `MK-04` **ECAD / MCAD Reference Artifacts (`EasyEDA` / `Onshape`, `v1.0`):** Schematics, 4-layer layout, and `400³ mm` 3D envelope verification.

### 4.2 Architecture Viewpoint Specifications (ISO 42010 §6.6 & §8.1)

| VP ID (Ver.) | Viewpoint Name | Perspectives (§6.3) | Concerns Framed (§6.4) | Aspects (§6.5) | Stakeholders (§6.2) | Model Kinds & Legends (§8.2) | View Methods (§8.3) & Correspondences |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| <a id="vp-01"></a>`VP-01` (`v1.0`) | Context & Boundary Viewpoint | `PERSP-01`, `PERSP-05` | `CONC-01`, `CONC-04`, `CONC-06` | `ASP-01`, `ASP-04` | `STK-01`–`STK-06` | `MK-01` (Context Diagram + Legend), `MK-03` (Boundary Flow Table) | *Construct:* From `SyRS` §2. *Analyse:* Boundary completeness check (`CM-03`). |
| <a id="vp-02"></a>`VP-02` (`v1.0`) | Functional & Behavioural Viewpoint | `PERSP-01`, `PERSP-02` | `CONC-03`, `CONC-04` | `ASP-02`, `ASP-03` | `STK-01`–`STK-05` | `MK-02` (State Machine + Legend), `MK-03` (MCU/Host Partitioning Table) | *Construct:* From `F1`–`F6` & `SC-01`–`07`. *Analyse:* Fault-transition & `24 h` disconnect survival check. |
| <a id="vp-03"></a>`VP-03` (`v1.0`) | Logical & Subsystem Decomposition Viewpoint | `PERSP-02`, `PERSP-06` | `CONC-01`, `CONC-02`, `CONC-06` | `ASP-01`, `ASP-02` | `STK-04`, `STK-05`, `STK-07` | `MK-01` (Subsystem Diagram + Legend), `MK-03` (SyRS Allocation Matrix) | *Construct:* From `ARCH-HYB-01`. *Analyse:* 100% `SYS-*` allocation check (`CM-02`, `CM-05`). |
| <a id="vp-04"></a>`VP-04` (`v1.0`) | Electrical, Power & Safety Interlock Viewpoint | `PERSP-03`, `PERSP-05` | `CONC-04`, `CONC-05` | `ASP-05` | `STK-04`, `STK-05`, `STK-06` | `MK-01` (Power/Safety Tree + Legend), `MK-03` (Power Budget & Safety Barrier Table) | *Construct:* From `XT30` `12 V 5 A` budget. *Analyse:* Single-point-of-failure & GND-split review (`CM-04`). |
| <a id="vp-05"></a>`VP-05` (`v1.0`) | Physical, Mechanical & Thermal Spatial Viewpoint | `PERSP-04`, `PERSP-06` | `CONC-02`, `CONC-04`, `CONC-06` | `ASP-06` | `STK-01`, `STK-02`, `STK-05` | `MK-03` (Spatial & Thermal Isolation Table), `MK-04` (`Onshape` `2060` CAD) | *Construct:* From `400³ mm` envelope & `120 °C` heater. *Analyse:* Clearance & `T_g` thermal margin check. |
| <a id="vp-06"></a>`VP-06` (`v1.0`) | Interface & Data Protocol Viewpoint | `PERSP-01`, `PERSP-03`, `PERSP-06` | `CONC-01`, `CONC-02`, `CONC-03`, `CONC-05` | `ASP-04`, `ASP-07` | `STK-01`–`STK-05`, `STK-07` | `MK-03` (9-Item ICD Table & `microSD` CSV Schema) | *Construct:* From `DES-ICD-01`–`09`. *Analyse:* Connector keying, bandwidth & `24 h` storage budget check (`CM-03`). |

---

## 5. Architecture Views & View Components (ISO 42010 §6.7–6.8)

### 5.1 <a id="view-01"></a>`VIEW-01` (`v1.0`) — Context & Boundary View *(Governed by [`VP-01`](#vp-01))*

```mermaid
flowchart LR
    PSU_EXT["External 12V 5A DC PSU\n(220VAC 50Hz Mains)"]
    HOST["Host Client\n(Python API / GUI / WebSerial & WebBLE)"]
    OP["Human Operator\n(STK-01, STK-02, STK-03)"]
    SUT["Specimen & External SUT\n(e.g., STM32 TLV 3-Axis Mag Sensor)"]
    FIX["User 3D-Printed Fixtures\n(M3/M5 Custom Mounts)"]

    CFB["Configurable Force Bench (EoI)\nPortable 2060 Cube <= 400x400x400 mm\nAmbient 20-40 C · Autonomous <= 24h"]

    PSU_EXT ==>|"XT30 12V DC 5A\n(+ Barrel Adapter Option)"| CFB
    OP ==>|"Physical E-Stop /\n<=15m Fixture Swap"| CFB
    OP -->|"Scripts / GUI / Browser"| HOST
    HOST <-->|"USB-C (WebSerial/CDC)\nor BLE (WebBLE)"| CFB
    CFB <-->|"Dynamixel 2.0 (TTL/RS-485)\n+ Mechanical Force/Heat"| SUT
    FIX ---|"M3/M5 Datum Interface"| CFB
```

* **Legend (`VIEW-01`):** Double arrow (`==>`) = power or hardwired human safety interaction; solid arrow (`-->`/`<-->`) = data/command flow; dashed/plain link (`---`) = standardized mechanical datum interface.
* **Known Issues (`VIEW-01`):** None. Boundary aligns 100% with [`SyRS` §2](SyRS.md#2-system-functional-boundary-external-flows).

---

### 5.2 <a id="view-02"></a>`VIEW-02` (`v1.0`) — Functional & Behavioural View *(Governed by [`VP-02`](#vp-02))*

```mermaid
stateDiagram-v2
    [*] --> Idle : Power On (12V XT30)
    Idle --> Homing : Home Cmd
    Homing --> Ready : All 3x NC Limits Verified
    Homing --> Fault_Safe : Limit Timeout / E-Stop
    Ready --> Manual_Jog : Jog / Tare Cmd
    Manual_Jog --> Ready : Stop
    Ready --> Auto_Sweep : Start 2D/3D Profile
    Auto_Sweep --> Ready : Profile Complete
    Ready --> Auto_24h_Fatigue : Start Repetitive Thermal Test
    state Auto_24h_Fatigue {
        [*] --> Heat_Up : 30W Heater ON (to 120 C)
        Heat_Up --> Load_Cycle : Setpoint Reached
        Load_Cycle --> Cool_Down : Pull/Load Logged to microSD
        Cool_Down --> Heat_Up : Ambient Reached & Sample Intact
        Cool_Down --> [*] : Adhesive Failure Detected / Max Cycles
    }
    Auto_24h_Fatigue --> Ready : Run Complete (CSV Flushed)
    Auto_Sweep --> Fault_Safe : Force >=100% / Limit / E-Stop
    Auto_24h_Fatigue --> Fault_Safe : Over-Temp (>125 C) / Open Thermistor / Force >=100% / E-Stop
    Manual_Jog --> Fault_Safe : Limit / Force >=100% / E-Stop
    Fault_Safe --> Idle : E-Stop Released & Explicit Reset
```

* **Real-Time Control-Loop Partitioning (`VIEW-02` View Component):**

| Control / Data Function | Assigned Execution Tier | Deterministic Timing / Autonomy Guarantee |
| :--- | :--- | :--- |
| Stepper pulse generation (`3× A4988`), `Dynamixel 2.0` polling & 3-axis homing | `ESP32-S3` Core 1 (`cfb-fw`) | Real-time motion independent of Host PC OS jitter. |
| `3×` NC limit switches & `≥ 100%` load-cell overload halt | `ESP32-S3` Core 1 (`cfb-fw`) | `≤ 50 ms` motion halt even if Host PC disconnects. |
| Hardware E-Stop & `~135–150 °C` thermal cutoff | Hardware Interlock (`ARCH-ENT-06`) | `≤ 100 ms` power cut independent of MCU firmware. |
| `≤ 24 h` repetitive thermal-fatigue state machine (`Amb–120 °C`), PID & `microSD` CSV logging | `ESP32-S3` Core 0 (`cfb-fw`) | Survives laptop sleep, USB unplug, or browser close with zero data loss. |
| High-level trajectory scripting, live plots & log download | Host Suite (`ARCH-ENT-07`) | Python API (Aon), Python GUI (Lian), Zero-Install `WebSerial`/`WebBLE` (Pizza). |

* **Legend (`VIEW-02`):** Rounded rectangles = operational states; composite box = autonomous `ESP32-S3` repetitive fatigue loop; arrows = event-driven transitions.
* **Known Issues (`VIEW-02`):** Exact `ESP-IDF / FreeRTOS` vs. `Arduino-ESP32` build framework and `500 ms` hardware watchdog timeout to be locked at Week-2 CDR.

---

### 5.3 <a id="view-03"></a>`VIEW-03` (`v1.0`) — Logical & Subsystem Decomposition View *(Governed by [`VP-03`](#vp-03))*

```mermaid
flowchart LR
    subgraph External["External Entities"]
        DC["12V 5A DC PSU via XT30\n(+ Barrel Adapter Option)"]
        PC["Host Client\n(Python API / GUI / WebSerial & WebBLE)"]
        OP["Human Operator"]
        SUT["Specimen / TLV 3-Axis Mag SUT\n(STM32 · Dynamixel 2.0 TTL/RS-485)"]
    end

    subgraph SoI["Configurable Force Bench (ARCH-HYB-01)"]
        PSU["ARCH-ENT-06\nXT30 Power & Hardware E-Stop"]
        MB["ARCH-ENT-04\nESP32-S3 Mainboard + microSD"]
        MOT["ARCH-ENT-02\n3-DOF Stages (Dyn + 3x A4988 + 3x Limits)"]
        AFE["ARCH-ENT-03\n4-Ch Uniform Load-Cell AFEs (2 Int + 2 Ext)"]
        THM["ARCH-ENT-05\nModular 30W/120C Thermal Stage"]
        MECH["ARCH-ENT-01\nPortable 2060 Frame & M3/M5 Datum"]
    end

    DC ==> PSU
    OP ==>|"E-Stop"| PSU
    OP -->|"Control"| PC
    PC <-->|"USB-C WebSerial / WebBLE"| MB
    PSU ==>|"Always-On Logic + Analog LDO"| MB
    PSU ==>|"E-Stop Switched 12V"| MOT
    PSU ==>|"E-Stop Switched 12V (<=30W)"| THM
    MB <-->|"TTL/RS-485 + 3x Stepper + 3x Limits"| MOT
    MB <-->|"2x Onboard + 2x External Uniform AFEs"| AFE
    MB <-->|"PWM + Thermistor"| THM
    MB <-->|"Dynamixel 2.0 (TTL & RS-485)"| SUT
    MOT --- MECH
    AFE --- MECH
    THM --- MECH
    MECH ---|"M3/M5 Mechanical Load"| SUT
```

* **Architectural Entities & 100% SyRS Requirement Allocation (`VIEW-03` View Component):**

| Entity ID | Architectural Entity | Allocated System Requirements (`SyRS`) | Mapped Design Elements (§6.4.5) |
| :--- | :--- | :--- | :--- |
| [`ARCH-ENT-01`](SyRS.md#arch-ent-01) | Portable `2060` Aluminum Frame & `M3`/`M5` Fixtures | [`SYS-PERF-04`](SyRS.md#sys-perf-04), [`SYS-CONST-02`](SyRS.md#sys-const-02) | [`DES-ELM-04`](SyRS.md#des-elm-04) |
| [`ARCH-ENT-02`](SyRS.md#arch-ent-02) | 3-DOF Dual-Mode Actuation (Dynamixel + `3× A4988` + `3×` Limits) | [`SYS-FUNC-01`](SyRS.md#sys-func-01), [`SYS-FUNC-02`](SyRS.md#sys-func-02), [`SYS-PERF-01`](SyRS.md#sys-perf-01), [`SYS-PERF-02`](SyRS.md#sys-perf-02), [`SYS-CONST-01`](SyRS.md#sys-const-01) | [`DES-ELM-04`](SyRS.md#des-elm-04), [`DES-ELM-01`](SyRS.md#des-elm-01) |
| [`ARCH-ENT-03`](SyRS.md#arch-ent-03) | Uniform 4-Ch Force Sensing (`2` Onboard + `2` External AFEs) | [`SYS-FUNC-03`](SyRS.md#sys-func-03), [`SYS-PERF-03`](SyRS.md#sys-perf-03), [`SYS-CONST-03`](SyRS.md#sys-const-03) | [`DES-ELM-02`](SyRS.md#des-elm-02) |
| [`ARCH-ENT-04`](SyRS.md#arch-ent-04) | `ESP32-S3` Core PCB, `microSD` Logger & Autonomous Firmware | [`SYS-FUNC-01`](SyRS.md#sys-func-01)–[`SYS-FUNC-04`](SyRS.md#sys-func-04), [`SYS-INT-01`](SyRS.md#sys-int-01)–[`SYS-INT-04`](SyRS.md#sys-int-04), [`SYS-QUAL-02`](SyRS.md#sys-qual-02), [`SYS-QUAL-05`](SyRS.md#sys-qual-05) | [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ELM-05`](SyRS.md#des-elm-05) |
| [`ARCH-ENT-05`](SyRS.md#arch-ent-05) | Modular `Ambient–120 °C` (`≤ 30 W`) Repetitive Thermal Stage | [`SYS-FUNC-04`](SyRS.md#sys-func-04), [`SYS-PERF-05`](SyRS.md#sys-perf-05), [`SYS-QUAL-03`](SyRS.md#sys-qual-03) | [`DES-ELM-03`](SyRS.md#des-elm-03) |
| [`ARCH-ENT-06`](SyRS.md#arch-ent-06) | `XT30` `12 V` Power Distribution & Hardware E-Stop Interlock | [`SYS-INT-03`](SyRS.md#sys-int-03), [`SYS-QUAL-01`](SyRS.md#sys-qual-01), [`SYS-QUAL-03`](SyRS.md#sys-qual-03), [`SYS-QUAL-04`](SyRS.md#sys-qual-04) | [`DES-ELM-01`](SyRS.md#des-elm-01) |
| [`ARCH-ENT-07`](SyRS.md#arch-ent-07) | Multi-Persona Host Suite (`Python API`, `GUI`, `WebSerial`/`WebBLE`) | [`SYS-FUNC-02`](SyRS.md#sys-func-02), [`SYS-FUNC-03`](SyRS.md#sys-func-03), [`SYS-INT-01`](SyRS.md#sys-int-01), [`SYS-QUAL-05`](SyRS.md#sys-qual-05) | [`DES-ELM-06`](SyRS.md#des-elm-06) |

* **Known Issues (`VIEW-03`):** None — all 18 `SYS-*` requirements are allocated (`CM-02` holds).

---

### 5.4 <a id="view-04"></a>`VIEW-04` (`v1.0`) — Electrical, Power & Safety Interlock View *(Governed by [`VP-04`](#vp-04))*

```mermaid
flowchart TB
    IN["XT30 12V DC 5A Input\n(+ Reverse-Polarity & Main Fuse)"]
    ESTOP["HARDWIRED LATCHING NC E-STOP\n(Relay / High-Side Switch <= 100 ms)"]

    subgraph Switched["E-Stop Switched 12V Power Domain"]
        DYN["12V Dynamixel Bus\n(Dual TTL & RS-485 · Fused)"]
        STP["3x A4988 VMOT Rail\n(100 uF Bulk Caps · Fused)"]
        HTR["30W (2.5A) PCB Heater MOSFET\n+ Inline Thermal Cutoff (135-150 C)\n+ Hot-Surface LED (>50 C)"]
    end

    subgraph AlwaysOn["Always-On Protected Logic & Analog Domains"]
        BUCK["12V -> 5V -> 3.3V Buck/LDO\n(ESP32-S3, microSD, Transceivers, USB-C)"]
        ALDO["Isolated / Filtered Analog LDO\n(Low-Noise Excitation for 2 Int + 2 Ext AFEs\nStar-Connected AGND/DGND)"]
    end

    IN ==> ESTOP
    IN ==> BUCK
    BUCK ==> ALDO
    ESTOP ==> DYN
    ESTOP ==> STP
    ESTOP ==> HTR
```

* **12 V Power Budget & Safety Barrier Summary (`VIEW-04` View Component):**

| Rail / Load | Nominal Voltage | Max Current / Power | Protection & Safety Barrier |
| :--- | :---: | :---: | :--- |
| Main Input (`XT30`) | `12 V DC` | `5 A` nom. (`60 W`; connector `≥ 15 A`) | Reverse-polarity protection + main fuse (`≥ 25%` margin). |
| Pizza's PCB Heater (`DES-ELM-03`) | `12 V DC` | `2.5 A` (`≤ 30 W`) | E-Stop cut + MOSFET (`≥ 5 A` rated) + inline `135–150 °C` thermal cutoff + `> 125 °C` / open-thermistor firmware trip + `> 50 °C` LED. |
| 3-DOF Actuators (Dynamixel / `3× A4988`) | `12 V DC` | `~1.5–2.0 A` (high gear reduction) | E-Stop cut + per-rail fuse + `100 µF` VMOT caps + `3×` NC limit switches & `100%` load-cell halt (`≤ 50 ms`). |
| Logic (`ESP32-S3`, `microSD`, Transceivers) | `5 V` / `3.3 V` | `~0.5 A` (`≤ 2.5 W`) | Always-on during E-Stop for fault logging & USB/BLE telemetry; USB-C ESD protection. |
| Analog Load-Cell AFEs (`2 Int + 2 Ext`) | `3.3 V` / `5 V` | `< 0.1 A` | Dedicated low-noise LDO + analog/digital ground partitioning (4-layer PCB). |

* **Known Issues (`VIEW-04`):** Exact 24-bit `≥ 100 Hz` ADC IC (`CS1237` / `ADS1232` / `NAU7802` / `ADS1256` vs. `HX711-80Hz`) and 4-layer stackup to be finalized in `EasyEDA` at CDR.

---

### 5.5 <a id="view-05"></a>`VIEW-05` (`v1.0`) — Physical, Mechanical & Thermal Spatial View *(Governed by [`VP-05`](#vp-05))*

| Spatial / Thermal Zone | Specification | Architectural Constraint & Mitigation |
| :--- | :--- | :--- |
| Overall Frame Envelope | `2060` aluminum extrusion cube `≤ 400 × 400 × 400 mm` | Portable benchtop footprint; modelled and clearance-checked in `Onshape`. |
| Kinematic Travel Envelope | 2× linear (`150 mm`, `1 mm/rev` leadscrew, `≤ 10 mm/s`) + 1× rotary (`±180°`) | 3× NC limit switches mounted at axis home/travel limits (`DES-ICD-05`). |
| Fixture Mounting Datum | Standardized `M3` & `M5` bolted grid on `2060` frame & carriages | Documented `Onshape` CAD template (`DES-ICD-08`); enables `≤ 15 min` fixture swap (`STR-04`). |
| Thermal Isolation Zone (`120 °C`) | Pizza's `≤ 30 W` PCB heater (`Ambient 20–40 °C → 120 °C`) | **`PEEK` / `PTFE` / `FR-4` thermal-barrier standoffs** maintain `≥ 20 °C` margin below `PLA`/`PETG` `T_g` and isolate load cell from thermal drift. |
| Electronics Enclosure | 3D-printed / laser-cut `IP20` finger-safe housing | Panel-mount access for `XT30`, `USB-C`, `microSD` slot, status/hot-surface LEDs, and latching NC E-Stop. |

* **Known Issues (`VIEW-05`):** Final `Onshape` interference and thermal-standoff verification scheduled for Week-2 CDR (`TODO-09`).

---

### 5.6 <a id="view-06"></a>`VIEW-06` (`v1.0`) — Interface & Data Protocol View *(Governed by [`VP-06`](#vp-06))*

* **Complete 9-Item Interface Control Definition (`DES-ICD-01`–`09`):** Refer to [`SyRS` §8.3](SyRS.md#83-preliminary-interface-control-definitions-icds) — all 9 interfaces (`DES-ICD-01` USB-C/`WebSerial`/`WebBLE`, `DES-ICD-02` Dual `TTL`/`RS-485` Dynamixel, `DES-ICD-03` 2 Onboard + 2 External Uniform Load-Cell AFEs, `DES-ICD-04` `30 W` PCB Heater + Thermistor, `DES-ICD-05` `3×` NC Limit Switches, `DES-ICD-06` `XT30` `12 V 5 A` + E-Stop, `DES-ICD-07` `STM32` `TLV` SUT via `Dynamixel 2.0`, `DES-ICD-08` `M3`/`M5` Mechanical Datum, `DES-ICD-09` `3× A4988` Stepper Motor Headers) are governed by this view.
* **Data & `microSD` Storage Schema:**
  * Unified CSV columns: `timestamp_ms, cycle_id, state, pos_x_mm, pos_y_mm, rot_deg, force_ch1_N, force_ch2_N, force_ch3_N, force_ch4_N, temp_C, sut_bx, sut_by, sut_bz, fault_flags`
  * 24-hour storage sizing: `100 Hz × 64 B/row × 86,400 s ≈ 553 MB / 24 h` (fits easily on any standard `8–32 GB` FAT32 `microSD` card with periodic flush).
* **Known Issues (`VIEW-06`):** Exact binary vs. JSON framing for `WebSerial`/`WebBLE` live streaming to be finalized in `cfb-fw` (`TODO-10`).

---

## 6. Architecture Correspondences & Consistency Analysis (ISO 42010 §6.9)

### 6.1 Known Inconsistencies (§6.9.1)

* **Zero structural or allocation inconsistencies** detected across `VIEW-01`–`VIEW-06`, `SyRS`, and `Design Definition`.
* *Open Administrative Note:* Provisional trade-off weights (`25/25/20/20/10%` in §3.1 and `30/25/20/15/10%` in BRS) await formal Week-1 PDR confirmation with Prof. Poramate Manoonpong (`TODO-11`).

### 6.2 Correspondence Methods & Compliance Status (§6.9.3)

| Method ID | Correspondence Rule (Method) | Participating ADs / Elements | Status |
| :--- | :--- | :--- | :---: |
| <a id="cm-01"></a>`CM-01` | Every stakeholder concern (`CONC-01`–`06`) shall be framed by `≥ 1` viewpoint (`VP-01`–`06`) and addressed by `≥ 1` view (`VIEW-01`–`06`). | `CFB-SAD-001` (`CONC`, `VP`, `VIEW`) | **Holds** (6/6 covered) |
| <a id="cm-02"></a>`CM-02` | Every system requirement (`SYS-*` in `CFB-SyRS-001`) shall be allocated to `≥ 1` architectural entity (`ARCH-ENT-01`–`07`). | `CFB-SyRS-001` ↔ `CFB-SAD-001` | **Holds** (18/18 allocated) |
| <a id="cm-03"></a>`CM-03` | Every external boundary flow in `VIEW-01` shall correspond to a defined interface in `VIEW-06` (`DES-ICD-01`–`09`). | `VIEW-01` ↔ `VIEW-06` | **Holds** (9/9 matched) |
| <a id="cm-04"></a>`CM-04` | Every safety requirement (`SYS-QUAL-01`–`04`) shall correspond to a hardware or deterministic safety barrier in `VIEW-04` / `VIEW-02`. | `CFB-SyRS-001` ↔ `VIEW-02`, `VIEW-04` | **Holds** (4/4 verified) |
| <a id="cm-05"></a>`CM-05` | Every architectural entity (`ARCH-ENT-01`–`07`) shall map to `≥ 1` realizable design element (`DES-ELM-01`–`06`) in ISO 15288 §6.4.5. | `VIEW-03` ↔ `CFB-SAD-001` §8 | **Holds** (7/7 mapped) |

### 6.3 AD Element Correspondence Matrix (§6.9.2)

| Concern | Perspectives | Governing Viewpoint(s) | Architecture View(s) | Governing ADRs | Allocated Entities | Verification Method |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [`CONC-01`](#conc-01) | `PERSP-01`, `03`, `06` | `VP-01`, `VP-03`, `VP-06` | `VIEW-01`, `VIEW-03`, `VIEW-06` | [`ADR-02`](#adr-02), [`ADR-06`](#adr-06) | `ARCH-ENT-04`, `06` | `CM-01`, `CM-03` |
| [`CONC-02`](#conc-02) | `PERSP-01`, `02`, `04`, `06` | `VP-03`, `VP-05`, `VP-06` | `VIEW-03`, `VIEW-05`, `VIEW-06` | [`ADR-01`](#adr-01), [`ADR-04`](#adr-04) | `ARCH-ENT-01`, `02`, `03`, `05` | `CM-01`, `CM-02`, `CM-05` |
| [`CONC-03`](#conc-03) | `PERSP-01`, `02` | `VP-02`, `VP-06` | `VIEW-02`, `VIEW-06` | [`ADR-05`](#adr-05) | `ARCH-ENT-04`, `07` | `CM-01`, `CM-02` |
| [`CONC-04`](#conc-04) | `PERSP-02`, `03`, `04`, `05` | `VP-01`, `VP-02`, `VP-04`, `VP-05` | `VIEW-01`, `VIEW-02`, `VIEW-04`, `VIEW-05` | [`ADR-03`](#adr-03) | `ARCH-ENT-04`, `05`, `06` | `CM-04` |
| [`CONC-05`](#conc-05) | `PERSP-03` | `VP-04`, `VP-06` | `VIEW-04`, `VIEW-06` | [`ADR-01`](#adr-01) | `ARCH-ENT-03`, `04`, `06` | `CM-01`, `CM-05` |
| [`CONC-06`](#conc-06) | `PERSP-04`, `06` | `VP-01`, `VP-03`, `VP-05` | `VIEW-01`, `VIEW-03`, `VIEW-05` | [`ADR-01`](#adr-01), [`ADR-06`](#adr-06) | `ARCH-ENT-01`, `04`, `06` | `CM-01`, `CM-05` |

---

## 7. Architecture Decision Records & Rationale — ADRs (ISO 42010 §6.10)

Every essential architecture decision is summarized below and elaborated in full (including `ADR-07`, `ADR-08`, inter-decision dependency graph, non-decision rationales, and pending Week-2 CDR choices) in the standalone **[Architecture Decision Records Log (`CFB-ADR-001`)](ADR.md)** per **ISO/IEC/IEEE 42010:2022 §6.10.1 & §6.10.2**.

### <a id="adr-01"></a>`ADR-01` — Hybrid PCB Architecture (`ARCH-HYB-01`: 2 Onboard + 2 External Uniform Load-Cell AFEs)

| Field | Detail |
| :--- | :--- |
| **Status & Date** | **Accepted (PDR Candidate)** · 2026-12-11 |
| **Decision Authority** | Dhamdhawach Horsuwan (Architect) · Approver: Prof. Poramate Manoonpong |
| **Concerns & Aspects** | [`CONC-02`](#conc-02), [`CONC-05`](#conc-05), [`CONC-06`](#conc-06) · `ASP-01`, `ASP-04`, `ASP-05` |
| **Affected Elements** | `ARCH-ENT-03`, `ARCH-ENT-04`, `DES-ELM-01`, `DES-ELM-02`, `DES-ICD-03`, `SYS-PERF-03`, `SYS-CONST-03` |
| **Decision Statement** | Adopt hybrid architecture `ARCH-HYB-01`: integrate **2 identical-capability load-cell amplifier channels directly on `CFB-MAIN-v1`** (isolated analog ground plane) AND expose **2 keyed `JST` expansion ports for identical external remote AFE modules (`CFB-AFE-v1`)**, all 4 channels meeting `≥ HX711`-equivalent (`≥ 10 Hz`) baseline capability and targeting `≥ 100 Hz`. |
| **Alternatives Rejected** | (1) *All-in-one onboard only (`ARCH-CAND-01`):* Rejected because long analog bridge wires near stepper/heater cables pick up switching noise. (2) *External-only daughterboards (`ARCH-CAND-02`):* Rejected because simple single-cell experiments would always require extra external boards and harnesses. (3) *SBC + HAT (`ARCH-CAND-03`):* Rejected due to higher cost, OS overhead, and non-deterministic real-time safety. |
| **Rationale** | Replicating the exact same 24-bit bridge PGA/ADC circuit both onboard and on `CFB-AFE-v1` delivers compact plug-and-play operation for standard tests while enabling low-noise remote sensing beside moving stages or heated zones, with 100% shared firmware drivers and BOM parts within `10,000 THB/set`. |
| **Consequences & Relations** | *Requires* 4-layer PCB ground partitioning on `CFB-MAIN-v1`. *Compatible with* `ADR-02`, `ADR-06`. |

---

### <a id="adr-02"></a>`ADR-02` — Native Dual `TTL` & `RS-485` `Dynamixel 2.0` Bus on `ESP32-S3` Mainboard

| Field | Detail |
| :--- | :--- |
| **Status & Date** | **Accepted (PDR Candidate)** · 2026-12-11 |
| **Decision Authority** | Dhamdhawach Horsuwan (Architect) · Approver: Prof. Poramate Manoonpong |
| **Concerns & Aspects** | [`CONC-01`](#conc-01), [`CONC-02`](#conc-02) · `ASP-04` |
| **Affected Elements** | `ARCH-ENT-02`, `ARCH-ENT-04`, `DES-ELM-01`, `DES-ICD-02`, `DES-ICD-07`, `SYS-CONST-01`, `SYS-INT-02`, `SYS-INT-04` |
| **Decision Statement** | Integrate both a **Half-Duplex `TTL` transceiver** (`74LVC2G241`/`74HC126`) and an **`RS-485` transceiver** (`MAX485`/`THVD1450`) directly on `CFB-MAIN-v1` driven by `ESP32-S3` hardware UARTs on the E-Stop-switched `12 V` rail, permanently eliminating the external UTD2/U2D2 dongle and natively polling both `12 V` Dynamixel servos and the lab's `STM32`-based `TLV` 3-axis magnetic SUT. |
| **Alternatives Rejected** | (1) *Retaining external UTD2 + USB hub:* Rejected — root cause of prototype setup clutter, intermittent USB disconnects, and inability for the MCU to enforce local safety halts. (2) *TTL-only bus:* Rejected — blocks `RS-485` Dynamixel motors and `RS-485` `TLV` magnetic sensor variants. |
| **Rationale** | Unifying actuators and `STM32` `TLV` SUTs on native onboard `Dynamixel 2.0` transceivers eliminates an external adapter, reduces cabling to a single host USB-C/BLE link, and enables MCU-synchronized force + position + magnetic telemetry. |
| **Consequences & Relations** | *Enables* `ADR-05` (autonomous MCU polling). *Constrained by* `ADR-03` (12 V actuator power cut on E-Stop). |

---

### <a id="adr-03"></a>`ADR-03` — Hardware-Enforced E-Stop (`≤ 100 ms`) & Independent Thermal Cutoff

| Field | Detail |
| :--- | :--- |
| **Status & Date** | **Accepted (PDR Candidate)** · 2026-12-11 |
| **Decision Authority** | Dhamdhawach Horsuwan (Architect) · Approver: Prof. Poramate Manoonpong |
| **Concerns & Aspects** | [`CONC-04`](#conc-04) · `ASP-03`, `ASP-05` |
| **Affected Elements** | `ARCH-ENT-05`, `ARCH-ENT-06`, `DES-ELM-01`, `DES-ELM-03`, `DES-ICD-05`, `DES-ICD-06`, `SYS-QUAL-01`–`04` |
| **Decision Statement** | Enforce safety via independent hardware layers: (1) a panel-mount latching NC E-Stop directly interrupts the `12 V` actuator and `30 W` heater power rail (`≤ 100 ms`) while keeping `ESP32-S3` logic/USB/`microSD` alive; (2) an inline hardware thermal cutoff (`~135–150 °C`) + hot-surface LED (`> 50 °C`) protects Pizza's `120 °C` PCB heater; and (3) `3×` Normally-Closed (NC) limit switches provide fail-safe broken-wire detection. |
| **Alternatives Rejected** | (1) *Software-only E-Stop via Host PC/MCU:* Rejected — fails unsafely if MCU firmware or browser/host hangs during unattended `24 h` thermal runs. (2) *Cutting logic power on E-Stop:* Rejected — causes abrupt `microSD` corruption and prevents diagnostic fault reporting. (3) *Normally-Open (NO) limit switches:* Rejected — broken wire goes undetected until mechanical crash. |
| **Rationale** | Satisfies ISO 13850 fail-safe principles and protects lab personnel, load cells, and overnight specimens even under total software failure. |
| **Consequences & Relations** | *Constrains* `ADR-02`, `ADR-04`, `ADR-06` (all actuator/heater power must route through the E-Stop switched bus). |

---

### <a id="adr-04"></a>`ADR-04` — Dual-Mode Actuation (`12 V` Dynamixel + `3× A4988` StepStick Sockets + `3×` NC Limits)

| Field | Detail |
| :--- | :--- |
| **Status & Date** | **Accepted (PDR Candidate)** · 2026-12-11 |
| **Decision Authority** | Dhamdhawach Horsuwan (Architect) · Approver: Prof. Poramate Manoonpong |
| **Concerns & Aspects** | [`CONC-02`](#conc-02), [`CONC-06`](#conc-06) · `ASP-01`, `ASP-04` |
| **Affected Elements** | `ARCH-ENT-02`, `ARCH-ENT-04`, `DES-ELM-01`, `DES-ELM-04`, `DES-ICD-05`, `DES-ICD-09`, `SYS-PERF-01`, `SYS-PERF-02` |
| **Decision Statement** | Provide **both** dual `TTL`/`RS-485` `Dynamixel` headers **and** `3×` socketed `A4988`-compatible StepStick stepper driver sockets (with `100 µF` bulk capacitors and `JST` 4-pin motor headers) plus `3×` dedicated NC axis limit-switch inputs on `CFB-MAIN-v1`. |
| **Alternatives Rejected** | (1) *Dynamixel-only PCB:* Rejected — limits future linear/rotary builds that use economical NEMA stepper leadscrew stages. (2) *Soldered-down stepper driver ICs:* Rejected — harder to repair or upgrade (e.g., to `TMC2209`) within the `≤ 30 min` fault-recovery target. |
| **Rationale** | Standard StepStick sockets cost virtually zero BOM overhead when unpopulated, allow instant driver swap/upgrade without desoldering, and support both Dynamixel and stepper-driven `150 mm` (`1 mm/rev`, `≤ 10 mm/s`) linear and `±180°` rotary stages. |
| **Consequences & Relations** | *Requires* `ESP32-S3` GPIO allocation for `STEP`/`DIR`/`EN` and `3×` limit inputs. *Refines* `ADR-01`. |

---

### <a id="adr-05"></a>`ADR-05` — Autonomous `≤ 24 h` `ESP32-S3` Repetitive Engine, Onboard `microSD` & Multi-Persona Host Suite

| Field | Detail |
| :--- | :--- |
| **Status & Date** | **Accepted (PDR Candidate)** · 2026-12-11 |
| **Decision Authority** | Dhamdhawach Horsuwan (Architect) · Approver: Prof. Poramate Manoonpong |
| **Concerns & Aspects** | [`CONC-03`](#conc-03) · `ASP-02`, `ASP-03`, `ASP-07` |
| **Affected Elements** | `ARCH-ENT-04`, `ARCH-ENT-07`, `DES-ELM-01`, `DES-ELM-05`, `DES-ELM-06`, `DES-ICD-01`, `SYS-FUNC-02`, `SYS-QUAL-05` |
| **Decision Statement** | Execute repetitive heat-up / cool-down / mechanical loading fatigue cycles (`≤ 24 h`) **autonomously on the `ESP32-S3`** with flushed CSV logging to an onboard **`microSD` slot**, while exposing a unified protocol to three host personas: **Python API** (Aon), **Python Desktop GUI** (Lian), and **Zero-Install Static Web App** over **`WebSerial` (USB-C) & `WebBLE`** (Pizza). |
| **Alternatives Rejected** | (1) *Host-tethered browser/PC control loop:* Rejected — vulnerable to laptop sleep, OS updates, or USB hiccups during `24-hour` adhesive tests. (2) *Single-interface software (Python-only or Web-only):* Rejected — fails to serve both zero-install MSE materials users and Python-scripted robotics users. |
| **Rationale** | Decoupling long-duration test execution and CSV persistence from the host PC guarantees zero data loss (`SYS-QUAL-05`), while `ESP32-S3`'s native USB-CDC + BLE 5.0 supports all three user personas with no extra wireless module. |
| **Consequences & Relations** | *Requires* FAT32 `microSD` periodic flush & clean power-fail file closure. *Enabled by* `ADR-02`. |

---

### <a id="adr-06"></a>`ADR-06` — Polarized `XT30` `12 V` (`5 A` nom.) Power Inlet & Hand-Crimpable `JST` Connector Standard

| Field | Detail |
| :--- | :--- |
| **Status & Date** | **Accepted (PDR Candidate)** · 2026-12-11 |
| **Decision Authority** | Dhamdhawach Horsuwan (Architect) · Approver: Prof. Poramate Manoonpong |
| **Concerns & Aspects** | [`CONC-01`](#conc-01), [`CONC-04`](#conc-04), [`CONC-06`](#conc-06) · `ASP-04`, `ASP-05` |
| **Affected Elements** | `ARCH-ENT-06`, `DES-ELM-01`, `DES-ICD-02`–`07`, `DES-ICD-09`, `SYS-INT-03` |
| **Decision Statement** | Standardize main power input on a polarized **`XT30`** connector (`≥ 15 A` rated for `12 V, 5 A` nominal supply, with an optional `XT30`-to-DC-barrel-jack adapter cable) and all internal/external signal, sensor, limit-switch, and actuator harnesses on keyed, hand-crimpable **`JST`** connectors. |
| **Alternatives Rejected** | (1) *DC barrel jack directly on PCB:* Rejected — prone to contact heating, loosening, and accidental pull-out at `5 A` continuous load. (2) *Internal 220 VAC mains PSU:* Rejected — adds high-voltage shock/regulatory hazard inside a compact portable lab enclosure. (3) *Pin headers / DuPont jumpers:* Rejected — root cause of current prototype unreliability. |
| **Rationale** | Eliminates loose wiring and power-connector overheating while allowing lab students to crimp replacement cables in minutes (`≤ 30 min` fault recovery, `MOS-02`). |
| **Consequences & Relations** | *Supports* `ADR-03` (safe low-voltage enclosure) and `CONC-06` (maintainability & budget). |

---

## 8. Design Definition Bridge & CDR Readiness (ISO 15288 §6.4.5)

### 8.1 Design Element Realization Summary (`DES-ELM-01`–`06`)

* **Design Workflow & Evolution:** `EasyEDA` schematics → ERC/peer review → 4-layer FR-4 PCB layout/DRC → `Onshape` `400³ mm` & `120 °C` clearance review → Week-2 CDR → `JLCPCB` fabrication/PCBA → bring-up & calibration. Uses multi-sourced `JLCPCB` COTS parts, socketed `A4988` drivers, and semantic versioning.
* **Mandated Engineering Margins:** `≥ 25%` PSU/trace current margin (`XT30 ≥ 15 A` for `5 A` nominal rail), `≥ 2×` heater MOSFET rating (`≥ 5 A` for `2.5 A` `30 W` load), `≥ 20 °C` thermal margin below `PLA`/`PETG` `T_g` via `PEEK`/`PTFE`/`FR-4` standoffs.
* **NDI / COTS Reuse vs. Custom Build:**
  * *Reused NDI/COTS:* `2060` extrusions, `150 mm` (`1 mm/rev`) leadscrew stages, `12 V` Dynamixel / NEMA steppers + `A4988` modules, interchangeable single-axis load cells, external `12 V 5 A` PSU, `STM32` `TLV` 3-axis magnetic SUT.
  * *Custom Designed:* `CFB-MAIN-v1` PCB, `CFB-AFE-v1` remote AFE module, Pizza's `30 W` PCB heater interface, IP20 enclosure, `M3`/`M5` fixture datum plate, `cfb-fw`, and `cfb-host`.

### 8.2 CDR Gate Criteria & PDR Baseline Sign-Off

* **CDR Exit Criteria (Week 2, Pre-`JLCPCB` Order):** (1) Zero `EasyEDA` ERC/DRC errors; (2) verified `12 V 5 A` power/thermal budget & `120 °C` standoff clearance in `Onshape`; (3) `JLCPCB` BOM confirmed `≤ 10,000 THB/set`; (4) finalized ADC IC (`≥ 100 Hz` target), `ESP32-S3` firmware stack, and safety FMEA checklist.
* **PDR Architecture Sign-Off (`CFB-SAD-001`):**

| Role | Name | Status | Date |
| :--- | :--- | :---: | :--- |
| System Architect / Project Owner | Dhamdhawach Horsuwan | Prepared (PDR Candidate) | 2026-12-11 |
| Approving Authority (Lab PI) | Prof. Poramate Manoonpong | `[INFO NEEDED: Week-1 PDR Sign-Off]` | — |

---

## Appendix A: ISO/IEC/IEEE 42010:2022 Conformance Checklist

| ISO 42010:2022 Clause | Normative Requirement Summary | Location in `CFB-SAD-001` | Status |
| :--- | :--- | :--- | :---: |
| **§6.1** | Identify EoI, expected environment, intended purpose, version & supplementary info | Section 1 & Header | **Conformant** |
| **§6.2** | Identify fundamental stakeholders, impacts, resource limitations, non-conformances | Section 2.1 | **Conformant** |
| **§6.3** | Identify stakeholder perspectives, associate with stakeholders & resulting concerns | Section 2.2 (`PERSP-01`–`06`) | **Conformant** |
| **§6.4** | Identify fundamental concerns and associate many-to-many with stakeholders | Section 2.3 (`CONC-01`–`06`) | **Conformant** |
| **§6.5** | Identify relevant aspects and associate with applicable concerns | Section 2.4 (`ASP-01`–`07`) | **Conformant** |
| **§6.6 & §8.1–8.3** | Include versioned viewpoints framing all concerns/perspectives with model kinds, legends & view methods | Section 4 (`VP-01`–`06`, `MK-01`–`04`) | **Conformant** |
| **§6.7 & §6.8** | Include versioned views & view components for every viewpoint, covering all perspectives/concerns/aspects, plus known issues | Section 5 (`VIEW-01`–`06`) | **Conformant** |
| **§6.9** | Record known inconsistencies, AD element correspondences, and correspondence methods with compliance status | Section 6 (`CM-01`–`05`) | **Conformant** |
| **§6.10** | Record essential architecture decisions, rejected alternatives, consequences, and rationale (for viewpoints, ADF/ADL, decisions) | Section 4.1 & Section 7 (`ADR-01`–`06`) | **Conformant** |
| **Annex C.6** | Identify architecture entities and allocate critical system requirements (`ISO 15288 §6.4.4`) | Section 5.3 (`ARCH-ENT-01`–`07`) & Section 8 | **Conformant** |
