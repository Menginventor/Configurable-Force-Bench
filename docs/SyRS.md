# System Requirements Specification (SyRS / SYS)

> **Generated Document:** Automatically generated from `System_Process_Design_Worksheet.md` (`Rev 0.4` (`v0.4.0-sad-pdr`)) via `scripts/generate_specs.py`. Do not edit directly—update the master worksheet and re-run the generator.

| Field | Value |
| :--- | :--- |
| **Document ID** | `CFB-SyRS-001` |
| **System of Interest (SoI)** | Configurable Force Bench (CFB) |
| **Organization** | BRAIN Robotics Lab, School of Information Science and Technology (IST), VISTEC |
| **Revision** | `Rev 0.4` (`v0.4.0-sad-pdr`) |
| **Baseline Status** | PDR Baseline Candidate (BRS, StRS, SyRS & ISO 42010 SAD Complete) |
| **Author(s)** | Dhamdhawach Horsuwan (PhD Student, Project Owner) |
| **Date** | 2026-12-11 |
| **ISO Alignment** | ISO/IEC/IEEE 29148:2018 §9.4 & ISO/IEC/IEEE 15288:2023 §6.4.3 (with §6.4.4–6.4.5 Allocation) |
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

This System Requirements Specification (SyRS) transforms the user-oriented [Stakeholder Requirements Specification (StRS)](StRS.md) into measurable, verifiable technical requirements, critical performance measures (TPMs), and preliminary architectural/interface allocations for the **Configurable Force Bench (CFB)**.

---

## 2. System Functional Boundary & External Flows

* **Inside SoI (Configurable Force Bench):** Portable `2060` aluminum extrusion frame (`≤ 400 × 400 × 400 mm`), 2-axis linear leadscrew stages (`150 mm`, `1 mm/rev`, `≤ 10 mm/s`) + 1-axis rotational stage (`±180°`) + 3 axis limit switches, interchangeable single-axis load cell assembly (`2` onboard + `2` external load-cell amplifier channels of identical `≥ HX711`-equivalent capability), modular **`Ambient–120 °C` (`≤ 30 W`)** PCB heating stage with thermal standoffs, custom `ESP32-S3` Controller PCB (`XT30` `12 V` inlet, dual `TTL`/`RS-485`, `3× A4988` StepStick sockets, onboard `microSD` logger), enclosure, E-Stop, `JST` harnesses, firmware, and multi-persona host suite (Python API, Python GUI, Zero-Install WebSerial/WebBLE UI).
* **Outside SoI (External Entities):** External `12 V DC` (`5 A` nominal) adapter / SMPSU (connected to `220 VAC 50 Hz` mains), Host PC / browser client, Specimen / Sensor Under Test (e.g., `STM32`-based `TLV` 3-axis magnetic sensor), user-specific 3D-printed custom fixtures (`M3`/`M5` interface defined by SoI), human operator (`20–40 °C` ambient lab environment).
* **Boundary Flows:**
  * *Electrical:* Regulated `12 V DC` (`5 A` nominal) input via polarized **`XT30`** power connector (with optional `XT30`-to-DC-barrel-jack adapter cable).
  * *Data:* USB-C (`USB-CDC` / `WebSerial`) and **`ESP32-S3` BLE (`WebBLE`)** command/telemetry/log-download link with Host PC/browser; native `12 V` `TTL` and `RS-485` `Dynamixel 2.0` bus interfacing with external `STM32`-based SUTs (`TLV` sensor); 2 external module expansion ports; removable `microSD` CSV log media.
  * *Mechanical:* Standardized `M3` and `M5` bolted mounting pattern on `2060` frame and stage carriages within a `400 × 400 × 400 mm` envelope; reaction forces absorbed by frame.
  * *Thermal:* `20–40 °C` ambient operating environment; controlled **`Ambient–120 °C` (`≤ 30 W`)** conductive heat-up and passive ambient cool-down cycles at Pizza's PCB heater stage over up to `24 hours` per sample.
  * *Procedural:* Homing (3 axis limits), tare/calibration, manual/scripted sweep or `≤ 24 h` autonomous repetitive run, fault reset (`≤ 30 min` fault recovery).

---

## 3. System Modes & Core Functions

* **F1 — Multi-Axis Motion Control:** Home (via 3 dedicated limit-switch channels), jog, and execute coordinated 2-axis linear (`150 mm`, `≤ 10 mm/s`) and 1-axis rotational (`±180°`) trajectories across `12 V` Dynamixel (`TTL`/`RS-485`) or `3-ch` stepper (`A4988` StepStick) actuators.
* **F2 — Force Acquisition & Conditioning:** Excite, amplify, digitize, tare, and scale interchangeable single-axis load cells across 2 onboard and 2 external load-cell amplifier channels of identical capability (`≥ HX711`-equivalent `10 Hz` baseline, targeting `≥ 100 Hz`), including adhesive pull-off/failure detection.
* **F3 — Thermal & Repetitive Fatigue Control (Modular):** Regulate Pizza's `≤ 30 W` PCB heater from **ambient (`20–40 °C`) up to `120 °C`** and execute autonomous multi-hour (`≤ 24 h`) heat-up / cool-down / mechanical loading cycles until specimen failure.
* **F4 — Non-Volatile Logging & Multi-Modal Comms:** Stream live telemetry over USB-C (`USB-CDC` / `WebSerial`) and BLE (`WebBLE`), while logging timestamped cycle data to onboard `microSD`/flash so `24-hour` runs survive host disconnects.
* **F5 — Safety Monitoring & Interlock:** Continuously monitor hardware E-Stop, 3 axis travel limit switches, `100%` load-cell overload threshold, `> 125–135 °C` over-temperature/open thermistor, and watchdog; transition to Safe/Fault state immediately upon violation.
* **F6 — Diagnostics & Calibration (Enabling Function):** Report subsystem health, bus/storage status, and allow zeroing/scale-factor calibration.

---

## 4. Implementation Constraints

* <a id="sys-const-01"></a>`SYS-CONST-01`: Custom PCB shall natively integrate `12 V` Dynamixel Protocol 2.0/1.0 (**both `Half-Duplex TTL` and `RS-485`** without external UTD2), **`3×` StepStick (`A4988`-compatible) stepper driver sockets**, and **`3` dedicated limit-switch input channels** (1 per axis).
* <a id="sys-const-02"></a>`SYS-CONST-02`: Structural frame shall use **`2060` aluminum extrusion** within a portable **`≤ 400 × 400 × 400 mm`** cube footprint, with documented **`M3` and `M5`** mounting interfaces for 3D-printed custom fixtures.
* <a id="sys-const-03"></a>`SYS-CONST-03`: Load cell conditioning architecture shall provide **2 onboard and 2 external load-cell amplifier channels with identical specification** — meeting at least **`HX711`-equivalent (`≥ 10 Hz`) baseline capability** and targeting **`≥ 100 Hz`** sampling across all 4 channels.

---

## 5. Technical System Requirements

> **Verification Methods:** `I` = Inspection · `A` = Analysis · `D` = Demonstration · `T` = Test

| Sys Req ID | Category | System Requirement ("The system shall...") | Verif. | Traces To |
| :--- | :--- | :--- | :---: | :--- |
| <a id="sys-func-01"></a>`SYS-FUNC-01` | Functional | The system shall perform automated homing of all 3 axes (2 linear + 1 rotary) upon user command using 3 dedicated hardware limit-switch channels (1 per axis). | D | [`STR-01`](StRS.md#str-01), [`STR-06`](StRS.md#str-06) |
| <a id="sys-func-02"></a>`SYS-FUNC-02` | Functional | The system shall execute scripted multi-axis trajectories and standalone autonomous repetitive test cycles (up to `24 hours` per sample until specimen failure) synchronized with force, temperature, and SUT acquisition. | D, T | [`STR-01`](StRS.md#str-01), [`STR-03`](StRS.md#str-03), [`STR-08`](StRS.md#str-08) |
| <a id="sys-func-03"></a>`SYS-FUNC-03` | Functional | The system shall provide software tare (zero-offset) and user-configurable linear calibration scaling for interchangeable single-axis load cells. | D, T | [`STR-02`](StRS.md#str-02) |
| <a id="sys-func-04"></a>`SYS-FUNC-04` | Functional | When Pizza's PCB heater module is attached, the system shall execute closed-loop `Ambient (20–40 °C) to 120 °C` heating and passive ambient cool-down cycles coordinated with repetitive force loading until adhesive failure or cycle completion. | T | [`STR-03`](StRS.md#str-03) |
| <a id="sys-perf-01"></a>`SYS-PERF-01` | Performance | Each linear translation stage shall provide a usable travel range of `150 mm` via a `1 mm/rev` leadscrew at configurable speeds up to `10 mm/s` (or the installed actuator's speed limit), with actuator-governed positioning resolution. | T | [`STR-01`](StRS.md#str-01) |
| <a id="sys-perf-02"></a>`SYS-PERF-02` | Performance | The rotational stage shall provide an angular range of `±180°` with angular resolution and repeatability governed by the installed actuator (`12 V` Dynamixel servo or stepper motor). | T | [`STR-01`](StRS.md#str-01) |
| <a id="sys-perf-03"></a>`SYS-PERF-03` | Performance | The force measurement subsystem shall provide **2 onboard and 2 external load-cell amplifier channels** of identical capability, each delivering **at least `HX711`-equivalent (`≥ 10 Hz`) baseline performance** and targeting **`≥ 100 Hz` sampling** with user-calibrated full-scale scaling. | T | [`STR-02`](StRS.md#str-02) |
| <a id="sys-perf-04"></a>`SYS-PERF-04` | Performance | The structural frame shall be constructed from `2060` aluminum extrusion within a portable `≤ 400 × 400 × 400 mm` envelope providing rigid `M3`/`M5` fixture mounting interfaces across a `20–40 °C` ambient operating range. | I, A | [`STR-02`](StRS.md#str-02), [`STR-04`](StRS.md#str-04) |
| <a id="sys-perf-05"></a>`SYS-PERF-05` | Performance | The thermal module shall regulate a `≤ 30 W` (`12 V DC`) custom PCB heater from ambient (`20–40 °C`) up to `120 °C` using `≥ 150 °C`-rated NTC thermistor or active thermistor IC feedback. | T | [`STR-03`](StRS.md#str-03) |
| <a id="sys-int-01"></a>`SYS-INT-01` | Interface | The `ESP32-S3` controller PCB shall provide USB-C (`USB-CDC` / `WebSerial`) and Bluetooth Low Energy (`WebBLE`) host interfaces supporting Python API, Python GUI, and zero-install Web UI clients. | I, D | [`STR-05`](StRS.md#str-05), [`STR-08`](StRS.md#str-08) |
| <a id="sys-int-02"></a>`SYS-INT-02` | Interface | The controller PCB shall integrate dual `TTL` and `RS-485` `12 V` Dynamixel headers, `3×` StepStick (`A4988`-compatible) stepper driver sockets with `JST` motor headers, and `3×` `JST` axis limit-switch headers directly on-board. | I, T | [`STR-01`](StRS.md#str-01), [`STR-05`](StRS.md#str-05), [`SYS-CONST-01`](#sys-const-01) |
| <a id="sys-int-03"></a>`SYS-INT-03` | Interface | Power input shall use a polarized **`XT30`** `12 V DC` (`5 A` nominal) connector (with optional DC barrel-jack adapter), and all external sensors/actuators shall use keyed, hand-crimpable `JST` connectors. | I | [`STR-05`](StRS.md#str-05) |
| <a id="sys-int-04"></a>`SYS-INT-04` | Interface | The system shall communicate natively with `STM32`-based external SUTs (such as the `TLV` 3-axis magnetic sensor) via `Dynamixel 2.0` (`TTL` and `RS-485`) and expose 2 external module expansion ports. | I, D | [`STR-08`](StRS.md#str-08), [`STK-01`](StRS.md#stk-01), [`STK-03`](StRS.md#stk-03) |
| <a id="sys-qual-01"></a>`SYS-QUAL-01` | Safety | Pressing the physical E-Stop shall hardware-disconnect `12 V` Dynamixel/stepper actuator and `30 W` heater power within `≤ 100 ms` without relying on firmware execution. | T | [`STR-06`](StRS.md#str-06), [`STR-07`](StRS.md#str-07) |
| <a id="sys-qual-02"></a>`SYS-QUAL-02` | Safety | The controller shall halt motion within `≤ 50 ms` if any of the 3 axis limit switches is triggered or measured force reaches `≥ 100%` of the configured load cell rated capacity. | T | [`STR-06`](StRS.md#str-06) |
| <a id="sys-qual-03"></a>`SYS-QUAL-03` | Safety | The thermal subsystem shall include hardware over-temperature protection (`~135–150 °C` cutoff), hot-surface indication (`> 50 °C`), and firmware over-temp (`> 125 °C`)/open-sensor/watchdog fault logic that defaults the `30 W` PCB heater OFF upon any fault. | I, T | [`STR-07`](StRS.md#str-07) |
| <a id="sys-qual-04"></a>`SYS-QUAL-04` | Safety/Elec | All `12 V`, `5 V`, and `3.3 V` power rails shall include overcurrent protection (fuses/eFuses) and reverse-polarity protection, and the PCB shall be housed in a finger-safe enclosure (IP20 minimum). | I | [`STR-07`](StRS.md#str-07) |
| <a id="sys-qual-05"></a>`SYS-QUAL-05` | Reliability | The system shall execute continuous autonomous repetitive tests lasting **up to `24 hours` per sample**, persisting timestamped cycle data to onboard non-volatile storage (`microSD` / flash) with zero data loss across host sleep or reconnects. | T | [`STR-03`](StRS.md#str-03), [`STR-05`](StRS.md#str-05), [`STR-08`](StRS.md#str-08) |

---

## 6. Technical Performance Measures (TPMs / MOPs)

| TPM ID | Parameter | Target | Current Prototype Baseline | Linked Sys Req |
| :--- | :--- | :--- | :--- | :--- |
| <a id="tpm-01"></a>`TPM-01` | Load cell AFE capability (`2` Onboard + `2` External, identical) | `≥ HX711`-equiv. (`≥ 10 Hz` min baseline); `≥ 100 Hz` target | Unshielded breakout | [`SYS-PERF-03`](#sys-perf-03) |
| <a id="tpm-02"></a>`TPM-02` | Autonomous repetitive run endurance | `≥ 24 hours` continuous w/ `microSD` non-volatile log | Host-tethered only | [`SYS-FUNC-02`](#sys-func-02), [`SYS-QUAL-05`](#sys-qual-05) |
| <a id="tpm-03"></a>`TPM-03` | Portable envelope & linear speed | `≤ 400 × 400 × 400 mm` (`2060`); `150 mm` @ `≤ 10 mm/s` | Unbounded prototype | [`SYS-PERF-01`](#sys-perf-01), [`SYS-PERF-04`](#sys-perf-04) |
| <a id="tpm-04"></a>`TPM-04` | Heater range, ambient & power | `Ambient (20–40 °C) to 120 °C`, `≤ 30 W` (`12 V` via `XT30` `5 A` rail) | Ad-hoc / manual | [`SYS-PERF-05`](#sys-perf-05) |
| <a id="tpm-05"></a>`TPM-05` | E-Stop cut-off latency | `≤ 100 ms` | N/A (not present) | [`SYS-QUAL-01`](#sys-qual-01) |

---

## 7. Requirements Analysis, Decisions & Verification Strategy

### 7.1 Verification & Definition Strategy

* Derive technical requirements top-down from [`STR-01`](StRS.md#str-01)–[`STR-10`](StRS.md#str-10) and [`SC-01`](StRS.md#sc-01)–[`SC-07`](StRS.md#sc-07), categorized into Functional (`SYS-FUNC`), Performance (`SYS-PERF`), Interface (`SYS-INT`), Quality/Safety (`SYS-QUAL`), and Constraints (`SYS-CONST`).
* Assign a Verification Method (`I` = Inspection, `A` = Analysis, `D` = Demonstration, `T` = Test) to every requirement at definition time.

### 7.2 Coupling & Conflict Analysis

* *Power & Noise Coupling Check:* High mechanical reduction keeps actuator current within a `12 V, 5 A` (`60 W`) nominal supply alongside the `≤ 30 W` (`2.5 A`) PCB heater; using an **`XT30`** power inlet (`≥ 15 A` rated) eliminates DC barrel-jack contact heating while allowing a passive barrel-jack adapter when needed. Analog ground partitioning protects the 2 onboard load-cell amplifiers from stepper/`RS-485`/heater switching noise, while the 2 identical-capability external load-cell amplifier modules allow placing the AFE right beside remote stage load cells.
* *Long-Duration Reliability Check:* Running `24-hour` heat/cool adhesive fatigue tests ([`SYS-QUAL-05`](#sys-qual-05)) purely over browser `WebSerial`/`WebBLE` would be vulnerable to laptop sleep; executing the repetitive state machine natively on `ESP32-S3` with onboard `microSD`/flash CSV logging decouples test survival from host PC uptime.

### 7.3 Key Technical Decisions

* <a id="sys-dec-01"></a>`SYS-DEC-01`: Hardware-enforced E-Stop ([`SYS-QUAL-01`](#sys-qual-01)) chosen over software-only stop to ensure safety even if MCU or Host PC hangs.
* <a id="sys-dec-02"></a>`SYS-DEC-02`: Single USB host connection ([`SYS-INT-01`](#sys-int-01)) required to eliminate multi-cable clutter and external UTD2 adapter.

---

## 8. Preliminary Architecture & Design Allocation (ISO 15288 §6.4.4–6.4.5)

### 8.1 Logical / Physical Architecture Block Diagram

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
| <a id="arch-ent-01"></a>`ARCH-ENT-01` | Portable `2060` Aluminum Frame & `M3`/`M5` Fixtures | [`SYS-PERF-04`](#sys-perf-04), [`SYS-CONST-02`](#sys-const-02) |
| <a id="arch-ent-02"></a>`ARCH-ENT-02` | 3-DOF Kinematic Subsystem (Dynamixel + `3×` Stepper + `3×` Limits) | [`SYS-FUNC-01`](#sys-func-01), [`SYS-FUNC-02`](#sys-func-02), [`SYS-PERF-01`](#sys-perf-01), [`SYS-PERF-02`](#sys-perf-02), [`SYS-CONST-01`](#sys-const-01) |
| <a id="arch-ent-03"></a>`ARCH-ENT-03` | Uniform Force Sensing (`2` Onboard + `2` External Load-Cell AFEs) | [`SYS-FUNC-03`](#sys-func-03), [`SYS-PERF-03`](#sys-perf-03), [`SYS-CONST-03`](#sys-const-03) |
| <a id="arch-ent-04"></a>`ARCH-ENT-04` | `ESP32-S3` Core PCB, `microSD` Logger & Autonomous Firmware | [`SYS-FUNC-01`](#sys-func-01)–`04`, [`SYS-INT-01`](#sys-int-01)–`04`, [`SYS-QUAL-02`](#sys-qual-02), [`SYS-QUAL-05`](#sys-qual-05) |
| <a id="arch-ent-05"></a>`ARCH-ENT-05` | Modular `Ambient–120 °C` (`≤ 30 W`) Repetitive Thermal Subsystem | [`SYS-FUNC-04`](#sys-func-04), [`SYS-PERF-05`](#sys-perf-05), [`SYS-QUAL-03`](#sys-qual-03) |
| <a id="arch-ent-06"></a>`ARCH-ENT-06` | `XT30` `12 V` Power Distribution & Hardware E-Stop Interlock | [`SYS-INT-03`](#sys-int-03), [`SYS-QUAL-01`](#sys-qual-01), [`SYS-QUAL-03`](#sys-qual-03), [`SYS-QUAL-04`](#sys-qual-04) |
| <a id="arch-ent-07"></a>`ARCH-ENT-07` | Multi-Persona Host Suite (Python API, GUI & `WebSerial`/`WebBLE` UI) | [`SYS-FUNC-02`](#sys-func-02), [`SYS-FUNC-03`](#sys-func-03), [`SYS-INT-01`](#sys-int-01), [`SYS-QUAL-05`](#sys-qual-05) |

### 8.2 Preliminary Design Element Breakdown

| Design ID | Design Element | Parent Arch Entity | Key Design Characteristics & Margins |
| :--- | :--- | :--- | :--- |
| <a id="des-elm-01"></a>`DES-ELM-01` | Core Controller PCB (`CFB-MAIN-v1`) | [`ARCH-ENT-04`](#arch-ent-04), `06` | `EasyEDA` 4-layer FR-4 PCB (`JLCPCB`); `ESP32-S3` (USB-C + BLE); `XT30` `12 V` (`5 A` nom.) inlet + E-Stop relay + fuses; dual `TTL`/`RS-485` Dynamixel transceivers; `3× A4988` StepStick sockets + bulk caps; `3×` NC limit inputs; `2×` onboard load-cell AFEs + `2×` external AFE module headers (identical capability); `30 W` (`2.5 A`) heater MOSFET; onboard `microSD` slot; `JST` headers. |
| <a id="des-elm-02"></a>`DES-ELM-02` | Uniform Load-Cell AFEs (`2 Onboard + 2 External`) | [`ARCH-ENT-03`](#arch-ent-03) | Identical 24-bit bridge PGA/ADC load-cell amplifier topology on both the 2 onboard channels (`CFB-MAIN-v1`) and 2 external remote modules (`CFB-AFE-v1`), providing **at least `HX711`-equivalent (`≥ 10 Hz`) baseline capability** and targeting **`≥ 100 Hz`** (`CS1237`/`ADS1220`/`HX711`-class) w/ filtered excitation and keyed `JST` headers. |
| <a id="des-elm-03"></a>`DES-ELM-03` | Modular PCB Heater Stage (`CFB-THM-v1`) | [`ARCH-ENT-05`](#arch-ent-05) | Pizza's `≤ 30 W` (`12 V DC`) custom PCB heater (**`Ambient–120 °C`** repetitive heat/cool cycles) + `≥ 150 °C` NTC/active thermistor + `~135–150 °C` hardware thermal cutoff + hot-surface LED (`> 50 °C`) + **`PEEK`/`PTFE`/`FR-4` thermal-barrier standoffs** isolating `PLA`/`PETG` fixtures and load cell. |
| <a id="des-elm-04"></a>`DES-ELM-04` | Portable `2060` Frame, Stages & Enclosure | [`ARCH-ENT-01`](#arch-ent-01), `02` | `Onshape` `2060` aluminum extrusion cube (`≤ 400 × 400 × 400 mm`); 2× `150 mm` (`1 mm/rev`, `≤ 10 mm/s`) linear stages + 1× `±180°` rotary stage + 3× axis limit switches; `M3`/`M5` fixture mounts; IP20 enclosure with `XT30`, USB-C, `microSD` access, and E-Stop. |
| <a id="des-elm-05"></a>`DES-ELM-05` | `ESP32-S3` Autonomous Firmware (`cfb-fw`) | [`ARCH-ENT-04`](#arch-ent-04) | Dual-core RTOS: Core 1 runs deterministic stepper/Dynamixel trajectory, `3×` limit/force (`100%`) safety halt, and `10–100 Hz` sampling; Core 0 runs `≤ 24 h` autonomous repetitive thermal/fatigue state machine, flushed `microSD` CSV logging, and `USB-CDC` / `WebSerial` / `WebBLE` comms (`500 ms` watchdog). |
| <a id="des-elm-06"></a>`DES-ELM-06` | Multi-Persona Host Suite (`cfb-host`) | [`ARCH-ENT-07`](#arch-ent-07) | (1) **Python API** (`cfb` SDK for Aon), (2) **Python Desktop GUI** (for Lian), and (3) **Zero-Install Static Web App** over **`WebSerial` (USB-C) & `WebBLE`** (for Pizza, with live attach/detach & `microSD` log download). |

### 8.3 Preliminary Interface Control Definitions (ICDs)

| ICD ID | Source Element | Target Element | Physical / Connector | Protocol / Signal | Electrical / Mechanical Spec |
| :--- | :--- | :--- | :--- | :--- | :--- |
| <a id="des-icd-01"></a>`DES-ICD-01` | Host Client | [`DES-ELM-01`](#des-elm-01) (`ESP32-S3`) | Panel-mount USB-C & BLE 5.0 | `USB-CDC` / `WebSerial` / `WebBLE` | 5V VBUS ESD protected; attach/detach safe during `24 h` runs |
| <a id="des-icd-02"></a>`DES-ICD-02` | [`DES-ELM-01`](#des-elm-01) | Dynamixel Actuators ([`DES-ELM-04`](#des-elm-04)) | Keyed `JST` / Dynamixel 3P & 4P | Dual `Half-Duplex TTL` & `RS-485` (`Dynamixel 2.0`) | `12 V DC` E-Stop switched rail; supports any `12 V` Dynamixel |
| <a id="des-icd-03"></a>`DES-ICD-03` | [`DES-ELM-01`](#des-elm-01) | Onboard & External AFEs ([`DES-ELM-02`](#des-elm-02)) | 2× `JST` 4P (Onboard AFE) + 2× `JST` 4/5P (Ext AFE Module) | Uniform 24-bit Load-Cell AFE (`≥ HX711` `10 Hz` min · `≥ 100 Hz` target) | Identical capability across 2 onboard & 2 external channels; filtered excitation |
| <a id="des-icd-04"></a>`DES-ICD-04` | [`DES-ELM-01`](#des-elm-01) | PCB Heater ([`DES-ELM-03`](#des-elm-03)) | Keyed `JST` 2P power + 2/3P sensor | Low-side MOSFET PWM + `≥ 150 °C` NTC/Active Thermistor | `12 V DC`, `≤ 30 W` (`2.5 A` max), **`Ambient–120 °C`** repetitive cycling |
| <a id="des-icd-05"></a>`DES-ICD-05` | 3-Axis Limit Switches | [`DES-ELM-01`](#des-elm-01) | 3× Keyed `JST` 3-pin (Axis 1, 2, 3) | Digital NC (Normally Closed) w/ RC filter | 1 channel per axis; fail-safe open-wire halt (`≤ 50 ms`) |
| <a id="des-icd-06"></a>`DES-ICD-06` | `12 V` PSU & E-Stop | Power Rail ([`DES-ELM-01`](#des-elm-01)) | **`XT30`** Inlet (+ Barrel Adapter) & NC E-Stop | Hardwired power relay interrupt | `12 V, 5 A` nominal input; E-Stop cuts motor & heater rails in `≤ 100 ms` |
| <a id="des-icd-07"></a>`DES-ICD-07` | [`DES-ELM-01`](#des-elm-01) | External `TLV` Mag SUT | Keyed `JST` / Dynamixel 3P & 4P | `Dynamixel 2.0` (`TTL` & `RS-485`) | Interfaces directly with `STM32`-based `TLV` 3-axis magnetic sensor |
| <a id="des-icd-08"></a>`DES-ICD-08` | [`DES-ELM-04`](#des-elm-04) (`2060` Frame) | Custom 3D-Printed Fixtures | `M3` & `M5` fastener pattern | Mechanical T-slot / carriage datum | `≤ 400 × 400 × 400 mm` envelope; `≤ 15 min` swap; `Onshape` template |
| <a id="des-icd-09"></a>`DES-ICD-09` | [`DES-ELM-01`](#des-elm-01) (`3× A4988` Sockets) | 3-Axis Stepper Motors ([`DES-ELM-04`](#des-elm-04)) | 3× Keyed `JST` 4-pin (`1A, 1B, 2A, 2B`) | Bipolar Stepper Coil Drive (`STEP`/`DIR`/`EN`) | `12 V` VMOT (E-Stop switched) + `100 µF` per-socket bulk decoupling |