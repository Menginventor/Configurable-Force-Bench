# Architecture Decision Records (ADR) Log

> **Architecture Decision Log (`CFB-ADR-001`):** Prepared in strict conformance with **ISO/IEC/IEEE 42010:2022 Clause 6.10** (*Recording of architecture decisions and rationale*) and **ISO/IEC/IEEE 15288:2023 Clause 6.4.4(e.4)**, companion work product to [System Architecture Description (`CFB-SAD-001`)](SAD.md).

| Field | Value |
| :--- | :--- |
| **Document ID** | `CFB-ADR-001` |
| **Entity of Interest (EoI)** | Configurable Force Bench (CFB) |
| **Organization** | BRAIN Robotics Laboratory, School of Information Science and Technology (IST), VISTEC |
| **Revision** | `Rev 0.1` (Aligned with Worksheet `Rev 0.4` & `CFB-SAD-001` `Rev 0.1`) |
| **Baseline Status** | PDR Baseline Candidate |
| **Decision Author / Architect** | Dhamdhawach Horsuwan (PhD Student, Project Owner) |
| **Approving Authority** | Prof. Poramate Manoonpong (Lab PI) |
| **Date** | 2026-12-11 |
| **Standards Alignment** | ISO/IEC/IEEE 42010:2022 (§6.10.1, §6.10.2); ISO/IEC/IEEE 15288:2023 (§6.4.4e, §6.4.5d) |
| **Related Specs** | [Portal](../index.html) · [BRS](BRS.md) · [StRS](StRS.md) · [SyRS](SyRS.md) · [SAD](SAD.md) · [ADR](ADR.md) · [RTM](RTM.md) |

## Revision History

| Revision | Date | Author(s) | Status | Summary of Changes |
| :--- | :--- | :--- | :--- | :--- |
| `Rev 0.1` | 2026-12-11 | Dhamdhawach Horsuwan | PDR Baseline Candidate | Initial standalone ISO/IEC/IEEE 42010:2022 §6.10 Architecture Decision Record Log covering `ADR-01` through `ADR-08`, inter-decision dependency graph, non-decision rationales (viewpoints, ADF/ADL, limitations), and pending Week-2 CDR technical decisions. |

---

## 1. Decision Recording Strategy & Selection Criteria (ISO 42010 §6.10.1)

Per **ISO/IEC/IEEE 42010:2022 §6.10.1**, an Architecture Description records decisions considered essential to the architecture along with rejected alternatives and rationale. A technical or architectural choice is recorded as a formal ADR in this log when it meets one or more of the following selection criteria:

1. **Architecturally Significant Requirements:** Directly governs core capability, topology, or cross-cutting quality attributes (`Reliability`, `Safety`, `Signal Integrity`, `Modularity`, `24-Hour Autonomy`).
2. **High Cost or Risk of Change:** Affects PCB fabrication (`JLCPCB`), mechanical frame envelope (`2060` `400³ mm` cube), or standardized user interfaces (`M3`/`M5` fixtures, `JST`/`XT30` harnesses, `Dynamixel 2.0` bus).
3. **Capital / BOM Impact:** Directly affects adherence to the **`10,000 THB/set`** incremental budget constraint ([`STR-10`](StRS.md#str-10)).
4. **Safety & Vulnerability Mitigation:** Enforces hardware-level personnel, specimen, or lab fire safety independent of host PC or firmware state ([`SYS-QUAL-01`](SyRS.md#sys-qual-01)–[`SYS-QUAL-04`](SyRS.md#sys-qual-04)).
5. **Technical Standard / Protocol Selection:** Locks external or internal communication/mechanical standards (`Dynamixel 2.0`, `StepStick A4988`, `WebSerial`/`WebBLE`, `XT30`, `JST`).

### Decision Lifecycle States

* **Proposed:** Under analysis or awaiting stakeholder/PI review.
* **Accepted (PDR Candidate):** Selected by Architect and frozen for PDR review; becomes **Accepted (Baselined)** upon Prof. Poramate Manoonpong's sign-off.
* **Deprecated / Superseded:** Replaced by a newer ADR (retained with historical rationale per ISO 42010 §6.10.1 Note 3).

---

## 2. Architecture Decision Index & Relationship Graph

### 2.1 Summary Index (`ADR-01`–`ADR-08`)

| ADR ID | Decision Title | Status | Linked Concerns | Key Affected Elements |
| :--- | :--- | :---: | :--- | :--- |
| [`ADR-01`](#adr-01) | Hybrid PCB Architecture (`ARCH-HYB-01`: 2 Onboard + 2 External Uniform AFEs) | Accepted (PDR) | [`CONC-02`](SAD.md#conc-02), [`CONC-05`](SAD.md#conc-05), [`CONC-06`](SAD.md#conc-06) | `ARCH-ENT-03`, `04`, `DES-ELM-01`, `02` |
| [`ADR-02`](#adr-02) | Native Dual `TTL` & `RS-485` `Dynamixel 2.0` Bus on `ESP32-S3` (No UTD2) | Accepted (PDR) | [`CONC-01`](SAD.md#conc-01), [`CONC-02`](SAD.md#conc-02) | `ARCH-ENT-02`, `04`, `DES-ICD-02`, `07` |
| [`ADR-03`](#adr-03) | Hardware-Enforced E-Stop (`≤ 100 ms`), Thermal Cutoff & `3×` NC Limits | Accepted (PDR) | [`CONC-04`](SAD.md#conc-04) | `ARCH-ENT-05`, `06`, `DES-ICD-05`, `06` |
| [`ADR-04`](#adr-04) | Dual-Mode Actuation (`12 V` Dynamixel + `3×` Socketed `A4988` Steppers) | Accepted (PDR) | [`CONC-02`](SAD.md#conc-02), [`CONC-06`](SAD.md#conc-06) | `ARCH-ENT-02`, `04`, `DES-ICD-09` |
| [`ADR-05`](#adr-05) | Autonomous `≤ 24 h` `ESP32-S3` Engine, Onboard `microSD` & Multi-Persona UI | Accepted (PDR) | [`CONC-03`](SAD.md#conc-03) | `ARCH-ENT-04`, `07`, `DES-ELM-05`, `06` |
| [`ADR-06`](#adr-06) | Polarized `XT30` `12 V` (`5 A` nom.) Inlet & Hand-Crimpable `JST` Standard | Accepted (PDR) | [`CONC-01`](SAD.md#conc-01), [`CONC-04`](SAD.md#conc-04), [`CONC-06`](SAD.md#conc-06) | `ARCH-ENT-06`, `DES-ICD-02`–`07`, `09` |
| [`ADR-07`](#adr-07) | Single-Axis Interchangeable Load Cell + 3-DOF `2060` Portable Cube (`≤ 400³ mm`) | Accepted (PDR) | [`CONC-02`](SAD.md#conc-02), [`CONC-06`](SAD.md#conc-06) | `ARCH-ENT-01`, `02`, `03`, `DES-ICD-08` |
| [`ADR-08`](#adr-08) | Modular `12 V` (`≤ 30 W`) PCB Heater (`Amb–120 °C`) w/ `PEEK`/`PTFE`/`FR-4` Standoffs | Accepted (PDR) | [`CONC-02`](SAD.md#conc-02), [`CONC-04`](SAD.md#conc-04) | `ARCH-ENT-05`, `DES-ELM-03`, `DES-ICD-04` |

### 2.2 Inter-Decision Relationship Graph (ISO 42010 §6.10.1)

```mermaid
flowchart LR
    ADR01["ADR-01\nHybrid PCB\n(2 Int + 2 Ext AFEs)"]
    ADR02["ADR-02\nNative Dual TTL/RS-485\nDynamixel 2.0 Bus"]
    ADR03["ADR-03\nHardware E-Stop &\nThermal Cutoff"]
    ADR04["ADR-04\nDual-Mode Actuation\n(Dyn + 3x A4988)"]
    ADR05["ADR-05\n24h Autonomous ESP32-S3\n+ microSD + Multi-UI"]
    ADR06["ADR-06\nXT30 12V 5A &\nJST Connectors"]
    ADR07["ADR-07\n1-Axis LC + 3-DOF\n2060 Portable Cube"]
    ADR08["ADR-08\nModular 30W/120C\nHeater & Standoffs"]

    ADR07 -->|"drives"| ADR01
    ADR01 -->|"refined by"| ADR04
    ADR02 -->|"enables"| ADR05
    ADR03 -->|"constrains"| ADR02
    ADR03 -->|"constrains"| ADR04
    ADR03 -->|"constrains"| ADR08
    ADR06 -->|"supports"| ADR03
    ADR06 -->|"supports"| ADR01
    ADR08 -->|"enables"| ADR05
```

---

## 3. Detailed Architecture Decision Records (`ADR-01`–`ADR-08`)

---

### <a id="adr-01"></a>`ADR-01` — Hybrid PCB Architecture (`ARCH-HYB-01`: 2 Onboard + 2 External Uniform Load-Cell AFEs)

* **Status:** Accepted (PDR Candidate) · **Occurred:** 2026-12-05 · **Modified:** 2026-12-11 · **Approval:** Pending Week-1 PDR Sign-Off
* **Decision Authority:** Dhamdhawach Horsuwan (Architect) · **Approver:** Prof. Poramate Manoonpong (Lab PI)
* **Linked Concerns & Aspects:** [`CONC-02`](SAD.md#conc-02), [`CONC-05`](SAD.md#conc-05), [`CONC-06`](SAD.md#conc-06) · `ASP-01`, `ASP-04`, `ASP-05`
* **Affected AD Elements & Requirements:** [`ARCH-ENT-03`](SyRS.md#arch-ent-03), [`ARCH-ENT-04`](SyRS.md#arch-ent-04), [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ELM-02`](SyRS.md#des-elm-02), [`DES-ICD-03`](SyRS.md#des-icd-03), [`SYS-PERF-03`](SyRS.md#sys-perf-03), [`SYS-CONST-03`](SyRS.md#sys-const-03)
* **Constraints & Assumptions:** Incremental BOM + PCB budget `≤ 10,000 THB/set`; load cells are user-interchangeable; all 4 channels must meet `≥ HX711`-equivalent (`≥ 10 Hz`) baseline capability and target `≥ 100 Hz`.

#### Decision Statement
Adopt hybrid electronics architecture **`ARCH-HYB-01`**: design `CFB-MAIN-v1` (4-layer `ESP32-S3` mainboard) with **2 onboard load-cell amplifier channels** on a partitioned analog ground plane **plus 2 keyed `JST` expansion ports** supporting identical external remote load-cell amplifier modules (`CFB-AFE-v1`). All 4 channels use the exact same 24-bit PGA/ADC circuit topology.

#### Alternatives Considered & Rejected

| Alternative | Weighted Score | Reason for Rejection |
| :--- | :---: | :--- |
| `ARCH-CAND-01` (Onboard AFEs Only) | 3.80 / 5.00 | Long unshielded Wheatstone-bridge leads routed near stepper coils and `30 W` heater PWM pick up microvolt switching noise. |
| `ARCH-CAND-02` (External AFEs Only) | 4.30 / 5.00 | Forces extra remote boards and cable harnesses even for simple benchtop single-cell tests, increasing setup friction. |
| `ARCH-CAND-03` (Embedded SBC + Custom HAT) | 3.05 / 5.00 | Adds Linux OS maintenance overhead, higher BOM cost, boot delay, and non-deterministic real-time safety timing. |

#### Justification & Rationale (ISO 42010 §6.10.2)
Replicating one uniform 24-bit AFE design both onboard (2 channels) and on a compact remote module (2 channels) combines zero-clutter setup for everyday experiments with close-to-sensor noise immunity when testing near moving stages or Pizza's `120 °C` heated stage. Sharing one ADC circuit reduces BOM SKUs, unifies firmware calibration drivers, and keeps `JLCPCB` fabrication comfortably under `10,000 THB/set`.

#### Consequences & Relationships
* **Positive:** 100% interchangeable firmware/calibration across all 4 channels; flexible placement; lowest total engineering risk.
* **Negative / Mitigation:** Requires careful 4-layer analog/digital ground partitioning and low-noise LDO excitation on `CFB-MAIN-v1` (verified at Week-2 CDR ERC/DRC).
* **Relationships:** *Driven by* [`ADR-07`](#adr-07); *refined by* [`ADR-04`](#adr-04); *supported by* [`ADR-06`](#adr-06).
* **Sources:** `question_answers.json` (`Q-17`, `Q-22`, `Q-25`), `sad_design_answers.json` (`SAD-Q09`, `SAD-Q17`).

---

### <a id="adr-02"></a>`ADR-02` — Native Dual `TTL` & `RS-485` `Dynamixel 2.0` Bus on `ESP32-S3` Mainboard

* **Status:** Accepted (PDR Candidate) · **Occurred:** 2026-12-05 · **Modified:** 2026-12-11 · **Approval:** Pending Week-1 PDR Sign-Off
* **Decision Authority:** Dhamdhawach Horsuwan (Architect) · **Approver:** Prof. Poramate Manoonpong (Lab PI)
* **Linked Concerns & Aspects:** [`CONC-01`](SAD.md#conc-01), [`CONC-02`](SAD.md#conc-02) · `ASP-04`
* **Affected AD Elements & Requirements:** [`ARCH-ENT-02`](SyRS.md#arch-ent-02), [`ARCH-ENT-04`](SyRS.md#arch-ent-04), [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ICD-02`](SyRS.md#des-icd-02), [`DES-ICD-07`](SyRS.md#des-icd-07), [`SYS-CONST-01`](SyRS.md#sys-const-01), [`SYS-INT-02`](SyRS.md#sys-int-02), [`SYS-INT-04`](SyRS.md#sys-int-04)
* **Constraints & Assumptions:** Must eliminate the external UTD2/U2D2 dongle ([`CON-02`](StRS.md#con-02)); must support any `12 V` Dynamixel servo as well as the lab's `STM32`-based `TLV` 3-axis magnetic SUT communicating via `Dynamixel 2.0` over both `TTL` and `RS-485`.

#### Decision Statement
Integrate both an onboard **Half-Duplex `TTL` bus transceiver** (`74LVC2G241` / `74HC126` class) and an onboard **`RS-485` transceiver** (`MAX485` / `THVD1450` class) driven directly by `ESP32-S3` hardware UARTs on `CFB-MAIN-v1`, sharing the E-Stop-switched `12 V` power rail.

#### Alternatives Considered & Rejected

| Alternative | Reason for Rejection |
| :--- | :--- |
| Retain External UTD2 + USB Hub | Perpetuates prototype cable clutter, flaky USB enumeration, and prevents the MCU from stopping motors locally during overload/limit faults. |
| Onboard `TTL`-Only Transceiver | Incompatible with `RS-485` Dynamixel motors and `RS-485`-wired `STM32` `TLV` magnetic sensors. |
| Dedicated USB-UART Bridge (`FT232RL`) Bypassing MCU | Prevents `ESP32-S3` from running autonomous `24 h` cycles or synchronizing force/SUT timestamps in firmware. |

#### Justification & Rationale (ISO 42010 §6.10.2)
Putting both `TTL` and `RS-485` transceivers under direct `ESP32-S3` control eliminates the external UTD2 completely, unifies actuators and `STM32` `TLV` magnetic SUTs onto one deterministic bus, and lets a single USB-C or BLE link serve the Host PC.

#### Consequences & Relationships
* **Positive:** Single-cable host setup; native SUT synchronization; MCU-enforced `≤ 50 ms` overload/limit halts.
* **Negative / Mitigation:** Firmware must implement clean `Dynamixel 2.0` (and optional `1.0`) direction-pin timing; verified with lab oscilloscope during bring-up.
* **Relationships:** *Enables* [`ADR-05`](#adr-05); *constrained by* [`ADR-03`](#adr-03) (`12 V` rail switched by E-Stop).
* **Sources:** `question_answers.json` (`Q-06`, `Q-14`), `sad_design_answers.json` (`SAD-Q10`, `SAD-Q17`).

---

### <a id="adr-03"></a>`ADR-03` — Hardware-Enforced E-Stop (`≤ 100 ms`), Thermal Cutoff & `3×` NC Limit Interlocks

* **Status:** Accepted (PDR Candidate) · **Occurred:** 2026-12-03 · **Modified:** 2026-12-11 · **Approval:** Pending Week-1 PDR Sign-Off
* **Decision Authority:** Dhamdhawach Horsuwan (Architect) · **Approver:** Prof. Poramate Manoonpong (Lab PI)
* **Linked Concerns & Aspects:** [`CONC-04`](SAD.md#conc-04) · `ASP-03`, `ASP-05`
* **Affected AD Elements & Requirements:** [`ARCH-ENT-05`](SyRS.md#arch-ent-05), [`ARCH-ENT-06`](SyRS.md#arch-ent-06), [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ELM-03`](SyRS.md#des-elm-03), [`DES-ICD-05`](SyRS.md#des-icd-05), [`DES-ICD-06`](SyRS.md#des-icd-06), [`SYS-QUAL-01`](SyRS.md#sys-qual-01)–[`SYS-QUAL-04`](SyRS.md#sys-qual-04)
* **Constraints & Assumptions:** Unattended overnight (`≤ 24 h`) `120 °C` adhesive tests require fail-safe protection independent of Host PC or MCU firmware state.

#### Decision Statement
Implement a three-layer hardware/deterministic safety architecture:
1. **Hardwired Latching NC E-Stop:** Directly interrupts the coil/gate of the `12 V` actuator & `30 W` heater power switch within `≤ 100 ms` while keeping `ESP32-S3` logic, USB/BLE, and `microSD` powered to record the fault.
2. **Independent Thermal Protection:** Inline hardware thermal fuse/cutoff (`~135–150 °C`) + hot-surface LED (`> 50 °C`) on Pizza's PCB heater, backed by firmware over-temp (`> 125 °C`), open-thermistor, and hardware watchdog fault logic defaulting the heater MOSFET OFF.
3. **Fail-Safe Axis Limits:** `3×` Normally-Closed (NC) hardware limit-switch inputs (1 per axis) with RC filtering so a broken wire or unplugged `JST` harness triggers an immediate `≤ 50 ms` motion halt.

#### Alternatives Considered & Rejected

| Alternative | Reason for Rejection |
| :--- | :--- |
| Software-Only E-Stop Button (GPIO Interrupt) | Fails unsafely if `ESP32-S3` locks up or MOSFET fails shorted during an unattended thermal cycle. |
| Cutting All Power (Including MCU Logic) on E-Stop | Risks corrupting an open FAT32 `microSD` CSV file and hides the fault reason from the user interface. |
| Normally-Open (NO) Limit Switches | A disconnected or broken switch wire goes silently undetected until the stage crashes into its mechanical endstop. |

#### Justification & Rationale (ISO 42010 §6.10.2)
Aligns with ISO 13850 fail-safe principles, protects lab personnel from pinch/burn hazards and load cells from mechanical overload, and prevents thermal runaway during overnight adhesive testing.

#### Consequences & Relationships
* **Positive:** Deterministic safety independent of software bugs; clean fault diagnostics preserved on `microSD` and UI.
* **Negative / Mitigation:** Requires partitioning `CFB-MAIN-v1` into an Always-On Logic domain and an E-Stop Switched `12 V` domain (documented in [`VIEW-04`](SAD.md#view-04)).
* **Relationships:** *Constrains* [`ADR-02`](#adr-02), [`ADR-04`](#adr-04), [`ADR-08`](#adr-08); *supported by* [`ADR-06`](#adr-06).
* **Sources:** `System_Process_Design_Worksheet.md` (`SYS-QUAL-01`–`04`, `DES-DEC-01`), `sad_design_answers.json` (`SAD-Q15`).

---

### <a id="adr-04"></a>`ADR-04` — Dual-Mode Actuation (`12 V` Dynamixel + `3×` Socketed `A4988` StepStick Drivers)

* **Status:** Accepted (PDR Candidate) · **Occurred:** 2026-12-06 · **Modified:** 2026-12-11 · **Approval:** Pending Week-1 PDR Sign-Off
* **Decision Authority:** Dhamdhawach Horsuwan (Architect) · **Approver:** Prof. Poramate Manoonpong (Lab PI)
* **Linked Concerns & Aspects:** [`CONC-02`](SAD.md#conc-02), [`CONC-06`](SAD.md#conc-06) · `ASP-01`, `ASP-04`
* **Affected AD Elements & Requirements:** [`ARCH-ENT-02`](SyRS.md#arch-ent-02), [`ARCH-ENT-04`](SyRS.md#arch-ent-04), [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ELM-04`](SyRS.md#des-elm-04), [`DES-ICD-09`](SyRS.md#des-icd-09), [`SYS-PERF-01`](SyRS.md#sys-perf-01), [`SYS-PERF-02`](SyRS.md#sys-perf-02)
* **Constraints & Assumptions:** Users may drive linear (`150 mm`, `1 mm/rev`, `≤ 10 mm/s`) or rotary (`±180°`) stages using either `12 V` Dynamixel servos or NEMA stepper motors.

#### Decision Statement
Include **`3×` standard StepStick (`A4988`-compatible) female pin-header sockets** (with per-socket `100 µF` VMOT bulk capacitors and keyed 4-pin `JST` coil headers) alongside the dual `TTL`/`RS-485` Dynamixel bus on `CFB-MAIN-v1`.

#### Alternatives Considered & Rejected

| Alternative | Reason for Rejection |
| :--- | :--- |
| Dynamixel-Only Controller PCB | Prevents economical stepper-driven linear/rotary stage configurations (`Q-08`, `Q-22`). |
| Soldered-Down Stepper Driver ICs (e.g., QFN `TMC2209`) | Increases PCB assembly cost and fails the `≤ 30 min` fault-recovery target if a stepper driver burns out. |

#### Justification & Rationale (ISO 42010 §6.10.2)
StepStick sockets add negligible BOM cost when unpopulated, allow 60-second swap/upgrade (`A4988` → `DRV8825` → `TMC2209`) without soldering, and let any lab bench mix Dynamixel and stepper axes freely.

#### Consequences & Relationships
* **Positive:** High hardware longevity and future-proofing; fast field repair (`MOS-02`).
* **Negative / Mitigation:** Consumes `ESP32-S3` GPIOs for `STEP`/`DIR`/`EN`; pin budget must be verified before `EasyEDA` schematic freeze (`TODO-08`).
* **Relationships:** *Refines* [`ADR-01`](#adr-01); *constrained by* [`ADR-03`](#adr-03).
* **Sources:** `question_answers.json` (`Q-08`, `Q-22`), `sad_design_answers.json` (`SAD-Q17`, `SAD-Q20`).

---

### <a id="adr-05"></a>`ADR-05` — Autonomous `≤ 24 h` `ESP32-S3` Repetitive Engine, Onboard `microSD` & Multi-Persona Host Suite

* **Status:** Accepted (PDR Candidate) · **Occurred:** 2026-12-06 · **Modified:** 2026-12-11 · **Approval:** Pending Week-1 PDR Sign-Off
* **Decision Authority:** Dhamdhawach Horsuwan (Architect) · **Approver:** Prof. Poramate Manoonpong (Lab PI)
* **Linked Concerns & Aspects:** [`CONC-03`](SAD.md#conc-03) · `ASP-02`, `ASP-03`, `ASP-07`
* **Affected AD Elements & Requirements:** [`ARCH-ENT-04`](SyRS.md#arch-ent-04), [`ARCH-ENT-07`](SyRS.md#arch-ent-07), [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ELM-05`](SyRS.md#des-elm-05), [`DES-ELM-06`](SyRS.md#des-elm-06), [`DES-ICD-01`](SyRS.md#des-icd-01), [`SYS-FUNC-02`](SyRS.md#sys-func-02), [`SYS-QUAL-05`](SyRS.md#sys-qual-05)
* **Constraints & Assumptions:** Three distinct user personas (Aon: Python API; Lian: Python GUI; Pizza: Zero-install Web UI); Pizza's repetitive adhesive fatigue tests run continuously up to `24 hours` per sample.

#### Decision Statement
Run the real-time trajectory, safety, thermal PID, and `≤ 24 h` repetitive heat/cool/load state machine **autonomously on the `ESP32-S3`** with periodically flushed FAT32 CSV logging to an onboard **`microSD` card slot**, while serving three host clients over native **`USB-C` (`USB-CDC`/`WebSerial`) and `BLE 5.0` (`WebBLE`)**: (1) `Python API`, (2) `Python Desktop GUI`, and (3) a **Zero-Install Static Web App**.

#### Alternatives Considered & Rejected

| Alternative | Reason for Rejection |
| :--- | :--- |
| Host-PC-Tethered Control & Logging Only | Laptop sleep, browser tab throttling, or USB unplugging aborts `24-hour` adhesive fatigue runs and loses data. |
| Wi-Fi Access Point Web Server on ESP32 | Forces users to disconnect from VISTEC campus Wi-Fi to reach the bench; `WebSerial`/`WebBLE` works seamlessly alongside campus internet. |
| Python-Only Software Stack | Creates installation barriers for non-CS MSE researchers (`STK-02`, Pizza). |

#### Justification & Rationale (ISO 42010 §6.10.2)
Decoupling `24 h` execution and `~553 MB` CSV storage onto `ESP32-S3` + `microSD` guarantees zero data loss across host disconnects, while native USB-C + BLE 5.0 satisfies all three personas with zero extra BOM cost.

#### Consequences & Relationships
* **Positive:** Attach/detach live monitoring from any Chrome/Edge browser; full scriptability for robotics researchers; immune to PC sleep.
* **Negative / Mitigation:** Requires clean FAT32 flush intervals and file-close handling on E-Stop/fault (always-on logic rail from `ADR-03`).
* **Relationships:** *Enabled by* [`ADR-02`](#adr-02), [`ADR-08`](#adr-08); *supported by* [`ADR-03`](#adr-03).
* **Sources:** `question_answers.json` (`Q-15`, `Q-26`), `sad_design_answers.json` (`SAD-Q14`, `SAD-Q17`).

---

### <a id="adr-06"></a>`ADR-06` — Polarized `XT30` `12 V` (`5 A` nom.) Power Inlet & Hand-Crimpable `JST` Connector Standard

* **Status:** Accepted (PDR Candidate) · **Occurred:** 2026-12-06 · **Modified:** 2026-12-11 · **Approval:** Pending Week-1 PDR Sign-Off
* **Decision Authority:** Dhamdhawach Horsuwan (Architect) · **Approver:** Prof. Poramate Manoonpong (Lab PI)
* **Linked Concerns & Aspects:** [`CONC-01`](SAD.md#conc-01), [`CONC-04`](SAD.md#conc-04), [`CONC-06`](SAD.md#conc-06) · `ASP-04`, `ASP-05`
* **Affected AD Elements & Requirements:** [`ARCH-ENT-06`](SyRS.md#arch-ent-06), [`DES-ELM-01`](SyRS.md#des-elm-01), [`DES-ICD-02`](SyRS.md#des-icd-02)–[`DES-ICD-07`](SyRS.md#des-icd-07), [`DES-ICD-09`](SyRS.md#des-icd-09), [`SYS-INT-03`](SyRS.md#sys-int-03)
* **Constraints & Assumptions:** Nominal `12 V, 5 A` (`60 W`) supply covering `30 W` heater + high-reduction actuators + logic; students must be able to assemble/repair harnesses in-lab.

#### Decision Statement
Use a polarized **`XT30`** (`≥ 15 A` rated) connector for the `12 V DC` main power inlet (accompanied by an optional passive `XT30`-to-DC-barrel-jack adapter cable) and keyed, hand-crimpable **`JST`** connectors for all signal, load-cell, limit-switch, thermistor, and motor harnesses.

#### Alternatives Considered & Rejected

| Alternative | Reason for Rejection |
| :--- | :--- |
| On-Board DC Barrel Jack (`5.5×2.1 mm`) | Prone to contact heating, voltage drop, and accidental pull-out under `5 A` continuous load. |
| Internal `220 VAC` SMPSU | Introduces mains shock/regulatory hazards and bulk inside the portable `400³ mm` cube. |
| DuPont / Unkeyed Pin Headers | Primary root cause of intermittent failures and reverse-polarity risk in the initial prototype. |

#### Justification & Rationale (ISO 42010 §6.10.2)
Provides `3×` current safety margin on the main power inlet, eliminates mains wiring inside the enclosure, prevents reverse-insertion errors (Poka-Yoke), and enables rapid in-lab crimping for `≤ 30 min` fault recovery.

#### Consequences & Relationships
* **Positive:** Safe low-voltage enclosure; rock-solid mechanical retention; low-cost student-serviceable cabling.
* **Negative / Mitigation:** Requires documenting a clear `JST` pin-count & color-code table to prevent plugging two same-pin-count harnesses into the wrong header (distinct pin counts assigned in `DES-ICD-02`–`09`).
* **Relationships:** *Supports* [`ADR-01`](#adr-01), [`ADR-03`](#adr-03).
* **Sources:** `question_answers.json` (`Q-16`, `Q-18`, `Q-24`), `sad_design_answers.json` (`SAD-Q23`).

---

### <a id="adr-07"></a>`ADR-07` — Single-Axis Interchangeable Load Cell + 3-DOF `2060` Portable Cube (`≤ 400³ mm`)

* **Status:** Accepted (PDR Candidate) · **Occurred:** 2026-12-03 · **Modified:** 2026-12-11 · **Approval:** Pending Week-1 PDR Sign-Off
* **Decision Authority:** Dhamdhawach Horsuwan (Architect) · **Approver:** Prof. Poramate Manoonpong (Lab PI)
* **Linked Concerns & Aspects:** [`CONC-02`](SAD.md#conc-02), [`CONC-06`](SAD.md#conc-06) · `ASP-01`, `ASP-06`
* **Affected AD Elements & Requirements:** [`ARCH-ENT-01`](SyRS.md#arch-ent-01), [`ARCH-ENT-02`](SyRS.md#arch-ent-02), [`ARCH-ENT-03`](SyRS.md#arch-ent-03), [`DES-ELM-04`](SyRS.md#des-elm-04), [`DES-ICD-08`](SyRS.md#des-icd-08), [`STR-01`](StRS.md#str-01), [`STR-02`](StRS.md#str-02), [`STR-04`](StRS.md#str-04), [`STR-10`](StRS.md#str-10)
* **Constraints & Assumptions:** Budget cap `10,000 THB/set`; portable `≤ 400 × 400 × 400 mm` envelope; supports multiple research projects with rapid `≤ 15 min` fixture swaps.

#### Decision Statement
Achieve 2D and 3D force-sensor characterization by combining **2 linear leadscrew stages (`150 mm`, `1 mm/rev`, `≤ 10 mm/s`) + 1 rotational axis (`±180°`)** with economical, **user-interchangeable single-axis load cells**, mounted on a portable **`2060` aluminum extrusion cube (`≤ 400 × 400 × 400 mm`)** featuring a standardized **`M3`/`M5` fixture datum** modelled in `Onshape`.

#### Alternatives Considered & Rejected

| Alternative | Reason for Rejection |
| :--- | :--- |
| Commercial 6-Axis F/T Sensor (e.g., ATI Nano17 / Mini45) | Exceeds the entire `10,000 THB/set` budget by `15–30×` and restricts range flexibility across soft vs. stiff specimens. |
| Custom CNC-Machined Monolithic Frame | Prohibitive cost, long lead time, and poor reconfigurability for diverse custom fixtures (e.g., double spiral, adhesive stage). |

#### Justification & Rationale (ISO 42010 §6.10.2)
Turning the 2D measurement plane with a rotational axis achieves full 3D characterization using low-cost single-axis load cells without sacrificing structural rigidity, while `2060` extrusions + `M3`/`M5` 3D-printed fixtures preserve rapid lab reconfigurability and portability.

#### Consequences & Relationships
* **Positive:** Meets `≤ 10,000 THB/set` affordability; allows swapping load-cell capacities per project; portable between IST and MSE labs.
* **Negative / Mitigation:** Requires software tare/linear scaling per load cell ([`SYS-FUNC-03`](SyRS.md#sys-func-03)) and documented `Onshape` fixture template (`TODO-09`).
* **Relationships:** *Drives* [`ADR-01`](#adr-01).
* **Sources:** System Introduction, `question_answers.json` (`Q-03`, `Q-07`–`Q-10`).

---

### <a id="adr-08"></a>`ADR-08` — Modular `12 V` (`≤ 30 W`) Custom PCB Heater (`Amb–120 °C`) with Thermal Isolation Standoffs

* **Status:** Accepted (PDR Candidate) · **Occurred:** 2026-12-06 · **Modified:** 2026-12-11 · **Approval:** Pending Week-1 PDR Sign-Off
* **Decision Authority:** Dhamdhawach Horsuwan (Architect) · **Approver:** Prof. Poramate Manoonpong (Lab PI)
* **Linked Concerns & Aspects:** [`CONC-02`](SAD.md#conc-02), [`CONC-04`](SAD.md#conc-04) · `ASP-05`, `ASP-06`
* **Affected AD Elements & Requirements:** [`ARCH-ENT-05`](SyRS.md#arch-ent-05), [`DES-ELM-03`](SyRS.md#des-elm-03), [`DES-ICD-04`](SyRS.md#des-icd-04), [`STR-03`](StRS.md#str-03), [`SYS-FUNC-04`](SyRS.md#sys-func-04), [`SYS-PERF-05`](SyRS.md#sys-perf-05)
* **Constraints & Assumptions:** Specific to Pizza's MSE adhesive testing (`Ambient 20–40 °C to 120 °C`, `≤ 30 W`); must not soften adjacent 3D-printed `PLA`/`PETG` fixtures or introduce thermal drift into the load cell; non-thermal users must be able to detach it cleanly.

#### Decision Statement
Implement thermal cycling as a **detachable, plug-in `12 V DC` (`≤ 30 W`, `2.5 A` max) custom PCB heater module** driven by a low-side N-MOSFET (`≥ 5 A` rated) on `CFB-MAIN-v1`, monitored by a `≥ 150 °C`-rated NTC or active thermistor IC, and mechanically decoupled from the frame and load cell via **`PEEK` / `PTFE` / `FR-4` thermal-barrier standoffs** maintaining `≥ 20 °C` margin below 3D-printed fixture `T_g`.

#### Alternatives Considered & Rejected

| Alternative | Reason for Rejection |
| :--- | :--- |
| Mains `220 VAC` Silicone Heater + SSR | Introduces mains shock/insulation hazards and regulatory overhead for a compact `≤ 30 W` benchtop stage. |
| Permanently Mounted Heated Bed | Adds unnecessary thermal mass, wiring, and potential magnetic/EMI interference for `STK-01` / `STK-03` magnetic sensor users. |

#### Justification & Rationale (ISO 42010 §6.10.2)
A low-voltage `12 V / 30 W` modular PCB heater fits cleanly inside the shared `12 V, 5 A` `XT30` power budget, unplugs in seconds when not needed, and uses passive `PEEK`/`PTFE`/`FR-4` standoffs to protect both 3D-printed mounts and load-cell zero stability.

#### Consequences & Relationships
* **Positive:** Safe low-voltage operation; clean modularity; zero impact on non-thermal users.
* **Negative / Mitigation:** Passive cool-down dictates cycle duration during `24 h` runs; thermal standoff geometry verified in `Onshape` at CDR (`TODO-09`).
* **Relationships:** *Constrained by* [`ADR-03`](#adr-03) (hardware cutoff `~135–150 °C` + E-Stop); *enables* [`ADR-05`](#adr-05).
* **Sources:** `question_answers.json` (`Q-12`, `Q-13`, `Q-24`), `sad_design_answers.json` (`SAD-Q20`, `SAD-Q21`).

---

## 4. Non-Decision Architecture Rationales (ISO 42010 §6.10.2)

Per **ISO/IEC/IEEE 42010:2022 §6.10.2**, rationale is also recorded for selected viewpoints, ADF/ADLs, and AD limitations:

* **Viewpoint Selection Rationale (`VP-01`–`VP-06`):** Six focused viewpoints were selected to cleanly separate physical/spatial (`VP-05`), electrical/safety (`VP-04`), behavioural/autonomy (`VP-02`), and interface/data (`VP-06`) concerns so electrical, mechanical, firmware, and materials-science stakeholders can each review their exact domain without clutter while maintaining 100% concern coverage (`CM-01`).
* **ADF & ADL Selection Rationale:** A lightweight 42010-native ADF using `Mermaid` diagrams + structured Markdown tables + `EasyEDA`/`Onshape` reference artifacts was selected over heavyweight enterprise frameworks (DoDAF/UAF/SysML tools) to maximize Git version-control friendliness, automated HTML/PDF generation, and velocity within the 1-week PDR / 1-month build schedule.
* **AD Limitation Rationale:** Detailed schematic netlists, PCB trace impedances, and finite-element frame deflection simulations are intentionally deferred from `CFB-SAD-001` (Week-1 PDR) to `EasyEDA` and `Onshape` CDR artifacts (Week-2 CDR) to avoid duplicating CAD-maintained data inside text specifications.

---

## 5. Pending Week-2 CDR Technical Decisions (Tracked for `Rev 0.2`)

The following element-level implementation choices are intentionally deferred from PDR to the Week-2 CDR gate (`TODO-08`–`TODO-10`) and will be promoted to `ADR-09`–`ADR-11` (or `DES-DEC-*`) once locked:

| Pending ID | Topic | Candidate Options | Target Gate | Linked Task |
| :--- | :--- | :--- | :---: | :--- |
| `CDR-DEC-01` | Exact `≥ 100 Hz` 24-Bit Load-Cell ADC IC | `CS1237` / `ADS1232` / `ADS1220` / `NAU7802` vs. `HX711` (`80 Hz` baseline) | Week-2 CDR | `TODO-08` |
| `CDR-DEC-02` | `ESP32-S3` Firmware Framework & Watchdog | `ESP-IDF / FreeRTOS` vs. `Arduino-ESP32`; confirm `500 ms` hardware watchdog | Week-2 CDR | `TODO-10` |
| `CDR-DEC-03` | `CFB-MAIN-v1` Stackup & `WebSerial`/`WebBLE` Framing | Confirm 4-layer `JLCPCB` stackup (`SIG-GND-PWR-SIG`) and JSON vs. binary framing | Week-2 CDR | `TODO-08`, `TODO-10` |
