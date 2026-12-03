# System Requirements Specification (SyRS / SYS)

> **Generated Document:** Automatically generated from `System_Process_Design_Worksheet.md` (`Rev 0.1` (`v0.1.0-draft`)) via `scripts/generate_specs.py`. Do not edit directly—update the master worksheet and re-run the generator.

| Field | Value |
| :--- | :--- |
| **Document ID** | `CFB-SyRS-001` |
| **System of Interest (SoI)** | Configurable Force Bench (CFB) |
| **Organization** | BRAIN Robotics Lab, School of Information Science and Technology (IST), VISTEC |
| **Revision** | `Rev 0.1` (`v0.1.0-draft`) |
| **Baseline Status** | Working Draft (Pre-Baseline) |
| **Author(s)** | `[INFO NEEDED: Author name(s) and role(s)]` |
| **Date** | 2026-12-03 |
| **ISO Alignment** | ISO/IEC/IEEE 29148:2018 §9.4 & ISO/IEC/IEEE 15288:2023 §6.4.3 (with §6.4.4–6.4.5 Allocation) |
| **Related Specs** | [Portal](../index.html) · [BRS](BRS.md) · [StRS](StRS.md) · [SyRS](SyRS.md) · [RTM](RTM.md) |

## Revision History

| Revision | Date | Author(s) | Baseline / Status | Summary of Changes |
| :--- | :--- | :--- | :--- | :--- |
| `Rev 0.1` | 2026-12-03 | `[INFO NEEDED: Author]` | Working Draft | Initial ISO/IEC/IEEE 15288:2023 worksheet draft from System Introduction; established traceability scheme and `[INFO NEEDED]` placeholders; enabled linked BRS/StRS/SyRS generation. |

---

## 1. Purpose & Scope

This System Requirements Specification (SyRS) transforms the user-oriented [Stakeholder Requirements Specification (StRS)](StRS.md) into measurable, verifiable technical requirements, critical performance measures (TPMs), and preliminary architectural/interface allocations for the **Configurable Force Bench (CFB)**.

---

## 2. System Functional Boundary & External Flows

* **Inside SoI (Configurable Force Bench):** Mechanical frame (aluminum profiles), 2-axis linear stages + 1-axis rotational stage (actuators + limit switches), single-axis load cell assembly, modular heating/temperature stage, custom integrated Controller/Power/AFE PCB(s), enclosure, E-Stop, internal harnesses, firmware, and host control/logging software package.
* **Outside SoI (External Entities):** Lab AC wall outlet, Host PC hardware/OS, Specimen / Sensor Under Test (SUT), user-specific 3D-printed custom fixtures (interface defined by SoI), human operator.
* **Boundary Flows:**
  * *Electrical:* `220 VAC 50 Hz` input (or regulated DC brick input `[INFO NEEDED: internal vs external PSU]`).
  * *Data:* USB (or Ethernet) bidirectional command/telemetry stream with Host PC; optional digital sync/I2C/SPI port to SUT.
  * *Mechanical:* Standardized bolted mounting pattern on stage carriage and baseplate; reaction forces absorbed by frame.
  * *Thermal:* Controlled conductive/convective heat transfer at adhesive test surface; passive/active heat dissipation to lab ambient.
  * *Procedural:* Homing, tare/calibration, test profile execution, fault reset.

---

## 3. System Modes & Core Functions

* **F1 — Multi-Axis Motion Control:** Home, jog, and execute coordinated 2-axis linear (`X`, `Z` or `X`, `Y`) and 1-axis rotational (`θ`) trajectories in Manual and Automated modes.
* **F2 — Force Acquisition & Conditioning:** Excite, amplify, digitize, filter, tare, and calibrate single-axis load cell output.
* **F3 — Thermal Control (Modular):** Measure stage temperature and regulate heater power via closed-loop control to follow programmable setpoints/ramps/soaks.
* **F4 — Time-Synchronized Logging & Host Comms:** Stream/log timestamped position, angle, force, temperature, and optional SUT sync signals over a single host link.
* **F5 — Safety Monitoring & Interlock:** Continuously monitor E-Stop, travel limit switches, force overload threshold, over-temperature, and watchdog heartbeat; transition to Safe/Fault state immediately upon violation.
* **F6 — Diagnostics & Calibration (Enabling Function):** Report subsystem health, bus status, and allow zeroing/scale-factor calibration.

---

## 4. Implementation Constraints

* <a id="sys-const-01"></a>`SYS-CONST-01`: Actuator communication bus shall natively interface with Dynamixel servos (`[INFO NEEDED: TTL 5V half-duplex or RS-485, baud rate]`) on the custom PCB without external UTD2 hardware.
* <a id="sys-const-02"></a>`SYS-CONST-02`: Structural frame shall use standard aluminum extrusion (`[INFO NEEDED: profile size, e.g., 2020 or 3030]`) with documented mounting hole spacing for 3D-printed fixtures.
* <a id="sys-const-03"></a>`SYS-CONST-03`: Load cell interface shall support standard 4-wire/6-wire Wheatstone bridge single-axis load cells.

---

## 5. Technical System Requirements

> **Verification Methods:** `I` = Inspection · `A` = Analysis · `D` = Demonstration · `T` = Test

| Sys Req ID | Category | System Requirement ("The system shall...") | Verif. | Traces To |
| :--- | :--- | :--- | :---: | :--- |
| <a id="sys-func-01"></a>`SYS-FUNC-01` | Functional | The system shall perform automated homing of both linear axes and the rotational axis upon user command using hardware limit/home sensors. | D | [`STR-01`](StRS.md#str-01) |
| <a id="sys-func-02"></a>`SYS-FUNC-02` | Functional | The system shall execute scripted multi-axis trajectories (position/velocity waypoints) synchronized with force and temperature acquisition. | D, T | [`STR-01`](StRS.md#str-01), [`STR-03`](StRS.md#str-03), [`STR-08`](StRS.md#str-08) |
| <a id="sys-func-03"></a>`SYS-FUNC-03` | Functional | The system shall provide software tare (zero-offset) and linear calibration scaling for interchangeable single-axis load cells. | D, T | [`STR-02`](StRS.md#str-02) |
| <a id="sys-func-04"></a>`SYS-FUNC-04` | Functional | When the thermal module is attached, the system shall execute closed-loop temperature control following programmable ramp, soak, and cool-down profiles. | T | [`STR-03`](StRS.md#str-03) |
| <a id="sys-perf-01"></a>`SYS-PERF-01` | Performance | The linear translation stages shall provide a travel range of `[INFO NEEDED: e.g., ≥ 100 mm]`, positioning repeatability of `[INFO NEEDED: e.g., ±0.05 mm]`, and speed range `[INFO NEEDED: mm/s]`. | T | [`STR-01`](StRS.md#str-01) |
| <a id="sys-perf-02"></a>`SYS-PERF-02` | Performance | The rotational stage shall provide an angular range of `[INFO NEEDED: e.g., 0–360° or ±180°]` and angular repeatability of `[INFO NEEDED: e.g., ±0.2°]`. | T | [`STR-01`](StRS.md#str-01) |
| <a id="sys-perf-03"></a>`SYS-PERF-03` | Performance | The force measurement subsystem shall sample at `≥ [INFO NEEDED: e.g., 80 Hz or 500 Hz]` with effective resolution `≤ [INFO NEEDED: e.g., 0.01 N]` and full-scale error `≤ [INFO NEEDED: e.g., ±0.5% FS]`. | T | [`STR-02`](StRS.md#str-02) |
| <a id="sys-perf-04"></a>`SYS-PERF-04` | Performance | The structural frame deflection under maximum rated load (`[INFO NEEDED: e.g., 50 N]`) shall not exceed `[INFO NEEDED: e.g., 0.1 mm]`. | A, T | [`STR-02`](StRS.md#str-02), [`STR-04`](StRS.md#str-04) |
| <a id="sys-perf-05"></a>`SYS-PERF-05` | Performance | The thermal module shall control specimen temperature from ambient to `[INFO NEEDED: e.g., 150 °C]` within `± [INFO NEEDED: e.g., 1.0 °C]` steady-state error. | T | [`STR-03`](StRS.md#str-03) |
| <a id="sys-int-01"></a>`SYS-INT-01` | Interface | The controller PCB shall provide a single USB-C (or USB-B) interface to the Host PC for all motion, force, thermal, and diagnostic communications. | I, D | [`STR-05`](StRS.md#str-05), [`STR-08`](StRS.md#str-08) |
| <a id="sys-int-02"></a>`SYS-INT-02` | Interface | The controller PCB shall integrate a Dynamixel bus transceiver (`[INFO NEEDED: TTL/RS-485]`) with keyed locking connectors (e.g., Molex/JST) directly on-board. | I, T | [`STR-05`](StRS.md#str-05), [`SYS-CONST-01`](#sys-const-01) |
| <a id="sys-int-03"></a>`SYS-INT-03` | Interface | All external sensors (load cell, limit switches, temperature sensor) and actuators (motors, heater) shall connect via keyed, strain-relieved connectors preventing reverse/mismated insertion. | I | [`STR-05`](StRS.md#str-05) |
| <a id="sys-int-04"></a>`SYS-INT-04` | Interface | The system shall expose an auxiliary sync/expansion header (`[INFO NEEDED: e.g., 3.3V/5V I2C/SPI + digital trigger]`) for external SUTs such as 3-axis magnetic sensors. | I, D | [`STR-08`](StRS.md#str-08), [`STK-01`](StRS.md#stk-01), [`STK-03`](StRS.md#stk-03) |
| <a id="sys-qual-01"></a>`SYS-QUAL-01` | Safety | Pressing the physical E-Stop shall hardware-disconnect actuator and heater power within `≤ 100 ms` without relying on firmware execution. | T | [`STR-06`](StRS.md#str-06), [`STR-07`](StRS.md#str-07) |
| <a id="sys-qual-02"></a>`SYS-QUAL-02` | Safety | The controller shall halt motion within `≤ 50 ms` if any travel limit switch is triggered or measured force exceeds `[INFO NEEDED: e.g., 110% of configured load cell limit]`. | T | [`STR-06`](StRS.md#str-06) |
| <a id="sys-qual-03"></a>`SYS-QUAL-03` | Safety | The thermal subsystem shall include a hardware thermal cutoff (or independent comparator/fuse) and firmware open-sensor/watchdog fault logic that defaults the heater OFF upon any fault or host disconnect. | I, T | [`STR-07`](StRS.md#str-07) |
| <a id="sys-qual-04"></a>`SYS-QUAL-04` | Safety/Elec | All power rails shall include overcurrent protection (fuses/eFuses) and reverse-polarity protection, and the PCB shall be housed in a finger-safe enclosure (IP20 minimum). | I | [`STR-07`](StRS.md#str-07) |
| <a id="sys-qual-05"></a>`SYS-QUAL-05` | Reliability | The system shall complete continuous `[INFO NEEDED: e.g., 8-hour]` automated cycling tests with zero communication drops or corrupted data packets. | T | [`STR-05`](StRS.md#str-05) |

---

## 6. Technical Performance Measures (TPMs / MOPs)

| TPM ID | Parameter | Target | Current Prototype Baseline | Linked Sys Req |
| :--- | :--- | :--- | :--- | :--- |
| <a id="tpm-01"></a>`TPM-01` | Load cell noise floor (RMS) | `[INFO NEEDED: e.g., ≤ 0.005 N]` | `[INFO NEEDED: measure current]` | [`SYS-PERF-03`](#sys-perf-03) |
| <a id="tpm-02"></a>`TPM-02` | Force-position timestamp skew | `[INFO NEEDED: e.g., ≤ 5 ms]` | `[INFO NEEDED]` | [`SYS-FUNC-02`](#sys-func-02) |
| <a id="tpm-03"></a>`TPM-03` | Frame structural stiffness (N/mm) | `[INFO NEEDED: e.g., ≥ 500 N/mm]` | `[INFO NEEDED]` | [`SYS-PERF-04`](#sys-perf-04) |
| <a id="tpm-04"></a>`TPM-04` | Thermal steady-state ripple | `[INFO NEEDED: e.g., ±1.0 °C]` | `[INFO NEEDED]` | [`SYS-PERF-05`](#sys-perf-05) |
| <a id="tpm-05"></a>`TPM-05` | E-Stop cut-off latency | `≤ 100 ms` | N/A (not present) | [`SYS-QUAL-01`](#sys-qual-01) |

---

## 7. Requirements Analysis, Decisions & Verification Strategy

### 7.1 Verification & Definition Strategy

* Derive technical requirements top-down from [`STR-01`](StRS.md#str-01)–[`STR-10`](StRS.md#str-10) and [`SC-01`](StRS.md#sc-01)–[`SC-07`](StRS.md#sc-07), categorized into Functional (`SYS-FUNC`), Performance (`SYS-PERF`), Interface (`SYS-INT`), Quality/Safety (`SYS-QUAL`), and Constraints (`SYS-CONST`).
* Assign a Verification Method (`I` = Inspection, `A` = Analysis, `D` = Demonstration, `T` = Test) to every requirement at definition time.

### 7.2 Coupling & Conflict Analysis

* *Conflict / Coupling Check:* High-current heater PWM switching ([`SYS-FUNC-04`](#sys-func-04)) can inject electrical noise into microvolt-level load cell bridge measurements ([`SYS-PERF-03`](#sys-perf-03)) and magnetic SUTs ([`SYS-INT-04`](#sys-int-04)). **Action:** Allocate analog/digital ground partitioning, shielding, and low-frequency/zero-crossing heater switching to Architecture & Design.
* *Completeness Check:* Quantitative targets marked `[INFO NEEDED]` in [`SYS-PERF-01`](#sys-perf-01)–`05` and [`SYS-QUAL-05`](#sys-qual-05) must be finalized with stakeholders before architecture lock.

### 7.3 Key Technical Decisions

* <a id="sys-dec-01"></a>`SYS-DEC-01`: Hardware-enforced E-Stop ([`SYS-QUAL-01`](#sys-qual-01)) chosen over software-only stop to ensure safety even if MCU or Host PC hangs.
* <a id="sys-dec-02"></a>`SYS-DEC-02`: Single USB host connection ([`SYS-INT-01`](#sys-int-01)) required to eliminate multi-cable clutter and external UTD2 adapter.

---

## 8. Preliminary Architecture & Design Allocation (ISO 15288 §6.4.4–6.4.5)

### 8.1 Logical / Physical Architecture Block Diagram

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
| <a id="arch-ent-01"></a>`ARCH-ENT-01` | Modular Mechanical Frame & Fixtures | [`SYS-PERF-04`](#sys-perf-04), [`SYS-CONST-02`](#sys-const-02) |
| <a id="arch-ent-02"></a>`ARCH-ENT-02` | 3-DOF Kinematic Actuation Subsystem | [`SYS-FUNC-01`](#sys-func-01), [`SYS-FUNC-02`](#sys-func-02), [`SYS-PERF-01`](#sys-perf-01), [`SYS-PERF-02`](#sys-perf-02), [`SYS-CONST-01`](#sys-const-01) |
| <a id="arch-ent-03"></a>`ARCH-ENT-03` | Force Sensing & AFE Subsystem | [`SYS-FUNC-03`](#sys-func-03), [`SYS-PERF-03`](#sys-perf-03), [`SYS-CONST-03`](#sys-const-03) |
| <a id="arch-ent-04"></a>`ARCH-ENT-04` | Core Controller PCB & Firmware | [`SYS-FUNC-01`](#sys-func-01)–`04`, [`SYS-INT-01`](#sys-int-01)–`04`, [`SYS-QUAL-02`](#sys-qual-02), [`SYS-QUAL-05`](#sys-qual-05) |
| <a id="arch-ent-05"></a>`ARCH-ENT-05` | Modular Thermal Control Subsystem | [`SYS-FUNC-04`](#sys-func-04), [`SYS-PERF-05`](#sys-perf-05), [`SYS-QUAL-03`](#sys-qual-03) |
| <a id="arch-ent-06"></a>`ARCH-ENT-06` | Power Distribution & Hardware Safety Interlock | [`SYS-QUAL-01`](#sys-qual-01), [`SYS-QUAL-03`](#sys-qual-03), [`SYS-QUAL-04`](#sys-qual-04) |
| <a id="arch-ent-07"></a>`ARCH-ENT-07` | Host Control & Data Logging Software | [`SYS-FUNC-02`](#sys-func-02), [`SYS-FUNC-03`](#sys-func-03), [`SYS-INT-01`](#sys-int-01), [`SYS-QUAL-05`](#sys-qual-05) |

### 8.2 Preliminary Design Element Breakdown

| Design ID | Design Element | Parent Arch Entity | Key Design Characteristics & Margins (`[INFO NEEDED]` to be finalized) |
| :--- | :--- | :--- | :--- |
| <a id="des-elm-01"></a>`DES-ELM-01` | Core Controller PCB (`CFB-MAIN-v1`) | [`ARCH-ENT-04`](#arch-ent-04), `06` | 4-layer FR-4 PCB (dedicated GND/PWR planes); USB-C w/ ESD protection; MCU; integrated Dynamixel transceiver; opto/RC-filtered limit switch inputs; E-Stop relay coil circuit; reverse-polarity & fuse protection (≥ 25% current margin). |
| <a id="des-elm-02"></a>`DES-ELM-02` | Load Cell AFE Module (`CFB-AFE-v1`) | [`ARCH-ENT-03`](#arch-ent-03) | 24-bit PGA ADC + low-noise LDO excitation reference; differential RC anti-aliasing filter; shielded 4/6-pin aviation or JST-XH locking connector; SPI/I2C digital link to [`DES-ELM-01`](#des-elm-01). |
| <a id="des-elm-03"></a>`DES-ELM-03` | Modular Thermal Controller (`CFB-THM-v1`) | [`ARCH-ENT-05`](#arch-ent-05) | Isolated heater driver (MOSFET/SSR rated ≥ 2× max heater current); RTD/thermocouple amplifier; hardware thermal cutoff switch; hot-surface LED indicator; thermal barrier spacer (PEEK/PTFE/mica) isolating frame & load cell. |
| <a id="des-elm-04"></a>`DES-ELM-04` | Aluminum Frame, Stages & Enclosure | [`ARCH-ENT-01`](#arch-ent-01), `02` | Aluminum extrusion frame; 2x linear stages + 1x rotary stage with Dynamixel actuators; optical/mechanical endstops; 3D-printed/laser-cut IP20 electronics enclosure with panel-mount USB-C, power switch, and E-Stop. |
| <a id="des-elm-05"></a>`DES-ELM-05` | Embedded Firmware (`cfb-fw`) | [`ARCH-ENT-04`](#arch-ent-04) | Deterministic control/sampling loop; Dynamixel Protocol 2.0/1.0 packet handler; hardware watchdog (timeout `[INFO NEEDED: e.g., 500 ms]`); safety state machine; binary/JSON framed USB protocol. |
| <a id="des-elm-06"></a>`DES-ELM-06` | Host Software (`cfb-host`) | [`ARCH-ENT-07`](#arch-ent-07) | Python package + optional GUI; trajectory/thermal profile runner; live plotting; CSV/HDF5 logger with metadata header (calibration factors, timestamp, user, fixture ID). |

### 8.3 Preliminary Interface Control Definitions (ICDs)

| ICD ID | Source Element | Target Element | Physical / Connector | Protocol / Signal | Electrical / Mechanical Spec |
| :--- | :--- | :--- | :--- | :--- | :--- |
| <a id="des-icd-01"></a>`DES-ICD-01` | Host PC | [`DES-ELM-01`](#des-elm-01) (Main PCB) | Panel-mount USB-C | USB-CDC Serial | 5V logic/VBUS sense; ESD protected |
| <a id="des-icd-02"></a>`DES-ICD-02` | [`DES-ELM-01`](#des-elm-01) | Dynamixel Motors ([`DES-ELM-04`](#des-elm-04)) | Keyed Molex/JST 3- or 4-pin | Half-duplex TTL or RS-485 | `[INFO NEEDED: 12V or 24V, max A, baud]` |
| <a id="des-icd-03"></a>`DES-ICD-03` | [`DES-ELM-01`](#des-elm-01) | [`DES-ELM-02`](#des-elm-02) (Load Cell AFE) | Shielded keyed 6-pin | SPI / I2C + DRDY | 3.3V/5V low-noise rail |
| <a id="des-icd-04"></a>`DES-ICD-04` | [`DES-ELM-01`](#des-elm-01) | [`DES-ELM-03`](#des-elm-03) (Thermal Mod) | Keyed power + signal conn | PWM/Enable + SPI/Analog + Fault | `[INFO NEEDED: 24V DC, max A]` |
| <a id="des-icd-05"></a>`DES-ICD-05` | Limit Switches | [`DES-ELM-01`](#des-elm-01) | Keyed JST-XH 3-pin | Digital NC (Normally Closed) | Fail-safe open-wire detection |
| <a id="des-icd-06"></a>`DES-ICD-06` | E-Stop Switch | Power Rail ([`DES-ELM-01`](#des-elm-01)) | Panel-mount latching NC | Hardwired relay coil interrupt | Cuts motor & heater power directly |
| <a id="des-icd-07"></a>`DES-ICD-07` | [`DES-ELM-01`](#des-elm-01) | External SUT (Aux) | Keyed 6-pin header | I2C/SPI + Sync Trigger | 3.3V logic, ESD protected |
| <a id="des-icd-08"></a>`DES-ICD-08` | [`DES-ELM-04`](#des-elm-04) | Custom 3D-Printed Fixtures | `[INFO NEEDED: M4/M5 bolt grid]` | Mechanical datum | Documented CAD template |