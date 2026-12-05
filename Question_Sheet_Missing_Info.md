# Configurable Force Bench — Missing Information Question Sheet

| Field | Value |
| :--- | :--- |
| **Target Worksheet** | [System_Process_Design_Worksheet.md](System_Process_Design_Worksheet.md) (`Rev 0.3` PDR Baseline Candidate — `27/27` Answered) |
| **Purpose** | Complete record of all 27 stakeholder & engineering Q&A decisions (`Q-01`–`Q-27`) plus the live PDR/CDR implementation To-Do tracker. |
| **How to Use** | All 27 discovery questions are answered (`Q-21`/`Q-27` trade-off weights deferred to PDR). Track schematic, CAD, and firmware build tasks in the **Problems & To-Do** tab. |

---

## Part 1: Project Governance, Budget & Schedule
*Suggested Respondent: Author / Lab PI (`STK-04`, `STK-05`)*

### Q-01 — Author(s), Lead Engineer & Lab PI
*Unlocks: Document Control, Revision History, `STK-04`, `STK-05`, Sign-off tables*
- Who are the document author(s) and their role(s)?
- Who is the BRAIN Robotics Lab PI / System Owner (`STK-04`)?
- Who will be the primary hardware/firmware developer(s) and maintainer(s) (`STK-05`)?

**Answer:**
- Author(s) & Role(s): Dhamdhawach Horsuwan, PhD student, Project owner
- Lab PI / Approver: Prof. Poramate Manoonpong
- Developer(s) / Maintainer(s): Dhamdhawach Horsuwan

### Q-02 — Organizational Mission & Priority
*Unlocks: 6.4.1 a.1, 6.4.1 b.3*
- Is there an official lab mission/grant objective this bench supports, and how does this project rank in priority against other lab tasks (e.g., High / Medium / Core Infrastructure)?

**Answer:** Medium, support tools. there is no official lab mission defined  yet.

### Q-03 — Budget Cap & Cost Target
*Unlocks: 6.4.1 b.1, 6.4.1 b.2, `CON-05`, `STR-10`*
- What is the maximum total incremental budget (in THB or USD) for custom PCB fabrication/assembly, connectors, enclosure, and thermal/sensor electronics?

**Answer:** aim for 10,000 per set.

### Q-04 — Target Schedule & Milestones
*Unlocks: 6.4.1 b.1, 6.4.1 b.2, `CON-06`, 6.4.4 a.1*
- What are your target dates (or month/semester) for:
  1. Preliminary Design Review (PDR — Architecture lock):
  2. Critical Design Review (CDR — PCB order):
  3. Assembled & verified working bench:
  4. Adoption target across the 4+ projects (e.g., within 6 months):

**Answer:**
- PDR: 1 week
- CDR: 1 week
- Working Bench: 1 month
- Adoption Target: within 6 months

### Q-05 — Enabling Systems & Baseline Convention
*Unlocks: 6.4.1 a.3, 6.4.1 e.3, 6.4.2 a.3*
- Besides GitHub, what lab tools/repositories do you use for procurement, documentation, or stakeholder feedback (e.g., VISTEC procurement portal, Google Drive, Notion, Slack/Line)?
- Preferred Git baseline tag format (e.g., `v0.2-BMA-StRS-Baseline` or `rev-0.2`)?

**Answer:** only  stakeholder feedback

---

## Part 2: Existing Mechanical Frame & Kinematic Actuation
*Suggested Respondent: Author / P'Harn (`STK-01`, `STK-05`)*

### Q-06 — Dynamixel Motor Models & Bus Protocol
*Unlocks: `CON-02`, `SYS-CONST-01`, `SYS-INT-02`, `DES-ICD-02`*
- What exact Dynamixel model(s) are used for the 2 linear stages and 1 rotational stage (e.g., XL430-W250-T, XM430-W350-R, AX-12A)?
- Supply voltage (`12V` vs. `24V`) and max peak current per motor?
- Bus type (`Half-duplex TTL 5V` vs. `RS-485`), Protocol (`1.0` vs. `2.0`), and target baud rate (e.g., `1 Mbps` or `57600 bps`)?

**Answer:**
- Motor model(s): any
- Voltage & max current: 12V
- Bus type, Protocol & baud rate: both RS-485, TTL

### Q-07 — Linear Stage Specifications
*Unlocks: `SYS-PERF-01`*
- What is the usable travel range of each linear stage (e.g., `100 mm`, `150 mm`, `200 mm`)?
- What is the leadscrew pitch / belt drive type, target positioning repeatability (e.g., `±0.05 mm`), and required speed range (e.g., `0.5–20 mm/s`)?

**Answer:**
- Travel range (Axis 1 / Axis 2): 150 mm`
- Drive mechanism & repeatability: leadscrew 1mm/rev
- Speed range: 100/sec max

### Q-08 — Rotational Stage Specifications
*Unlocks: `SYS-PERF-02`*
- Required angular range (e.g., `0–360°` continuous or `±180°`) and angular repeatability (e.g., `±0.2°`)?

**Answer:** ±180°, repeatabillity and resolution depend on actuator i.e. dynamixel or stepper motor

### Q-09 — Aluminum Frame, Footprint & Fixture Mounting Pattern
*Unlocks: `CON-07`, `SYS-CONST-02`, `SYS-PERF-04`, `TPM-03`, `DES-ICD-08`*
- Aluminum extrusion profile size currently used (e.g., `2020`, `2040`, `3030`)?
- Maximum benchtop footprint (W × D × H in mm) and max weight (kg)?
- Maximum allowable frame deflection under max rated load (e.g., `≤ 0.1 mm` at `50 N`) or minimum stiffness (N/mm)?
- Preferred standardized bolt pattern for 3D-printed custom fixtures (e.g., `M4` or `M5` grid at `20 mm` spacing)?

**Answer:**
- Profile size: 2060
- Max dimensions & weight: 40 by 40 by 40 cube, fucusing on portabillity
- Max deflection / stiffness: NA
- Fixture bolt pattern: M3 M5 based

---

## Part 3: Force Sensing & Load Cell Specifications
*Suggested Respondent: P'Harn, Meng, Gem (`STK-01`)*

### Q-10 — Single-Axis Load Cell Details
*Unlocks: `CON-03`, `STR-02`, `SYS-PERF-03`, `SYS-QUAL-02`, `TPM-01`*
- What single-axis load cell model(s) and rated capacities are currently used or planned (e.g., `500 g`, `1 kg`, `5 kg / 50 N`, `20 kg / 200 N`)?
- Required measurement accuracy (e.g., `±0.5% FS`), effective force resolution (e.g., `0.01 N`), and RMS noise floor (`TPM-01`)?
- Required sampling rate (e.g., `80 Hz`, `200 Hz`, `500 Hz`, `1 kHz`)?
- Overload software halt threshold (e.g., `100%` or `110%` of rated load cell capacity)?

**Answer:**
- Load cell model(s) & capacity: flexible, changible
- Accuracy, resolution & noise floor: not specify, user can change
- Sampling rate: > 10 Hz, 100 Hz is preferable
- Overload halt threshold: 100%

### Q-11 — Calibration Repeatability Target (`MOE-01`)
*Unlocks: `MOE-01`*
- What repeatability metric/target defines a successful 2D/3D sensor calibration run (e.g., `< 1% FS` RMSE across 5 repeated sweeps)?

**Answer:** NA depend on sensor itself

---

## Part 4: Thermal Cycling & Adhesive Testing (Pizza's Use Case)
*Suggested Respondent: Pizza — PhD Student, VISTEC MSE (`STK-02`)*

### Q-12 — Temperature Range, Accuracy & Ramp Profile
*Unlocks: `STR-03`, `SYS-PERF-05`, `TPM-04`*
- Target temperature range (e.g., `Ambient to 120 °C`, `150 °C`, or `200 °C`)?
- Required steady-state temperature accuracy/stability (e.g., `±1.0 °C` or `±2.0 °C`)?
- Desired heating ramp rate (e.g., `5 °C/min`) and active cooling needed (fan) or passive cool-down?

**Answer:**
- Temperature range: Ambient operating temp 20 to 40 °C; Pizza's PCB heater goes up to 120 °C
- Steady-state accuracy: NA
- Ramp rate & cooling preference: NA

### Q-13 — Heater Hardware & Test Duration
*Unlocks: `SC-03`, `MOE-02`, `SYS-QUAL-05`, `DES-ICD-04`, 6.4.5 b.5*
- What heater type, voltage, and wattage are used or preferred (e.g., `24V DC` silicone/cartridge heater `40–100 W`, or `220 VAC` heater with SSR)?
- What temperature sensor is used (e.g., `NTC 100k thermistor`, `PT100 RTD`, `K-type thermocouple`)?
- Typical continuous automated test duration (e.g., `2 hours`, `8 hours`, `overnight 12 hours`) and required completion reliability (e.g., `≥ 99%`)?

**Answer:**
- Heater type, voltage & power (W): PCB heater 30W max (specific to Pizza's project)
- Temperature sensor type: thermistor or active thermistor
- Typical run duration & reliability target: NA

---

## Part 5: External SUT (3-Axis Magnetic Sensor) & Host Software
*Suggested Respondent: P'Harn, Meng, Gem, Aon (`STK-01`, `STK-03`)*

### Q-14 — 3-Axis Magnetic Sensor & SUT Integration
*Unlocks: 6.4.2 b.3, 6.4.2 b.5, 6.4.2 e.4, `SYS-INT-04`, `TPM-02`*
- Should the 3-axis magnetic sensor connect **directly to the CFB Controller PCB** (via an `I2C`/`SPI` expansion header) or connect separately to the Host PC with a hardware sync trigger?
- Are there non-magnetic material or EMI clearance requirements near the sensor under test (e.g., no steel screws or high-current traces within `X mm`)?
- Maximum acceptable timestamp skew between force, position, and SUT readings (`TPM-02`, e.g., `≤ 5 ms`)?

**Answer:**
- Connection method (Direct PCB I2C/SPI vs. Separate PC + Sync Trigger): For now, tlv sensor got it own microcontroller based on stm32 and interface using dynamixel2,0 protocol for both ttl and rs485
- Magnetic/EMI clearance needs: NA
- Max timestamp skew: NA

### Q-15 — Host Software Interface & Existing Lab Stack
*Unlocks: 6.4.2 b.4, 6.4.4 b.7*
- What host software interface do users prefer? (Select all that apply: `Python API/scripts`, `Desktop GUI (PyQt/Tkinter/Web)`, `ROS2`, `MATLAB`)
- Do you already have existing Python/Dynamixel SDK scripts that the new controller should remain compatible with?

**Answer:** Aon: Python API, Lian: Python GUI, Pizza: No install web based

---

## Part 6: Architecture, Electronics & Tooling Preferences
*Suggested Respondent: Hardware / Firmware Engineer (`STK-05`)*

### Q-16 — Power Supply Topology
*Unlocks: 6.4.3 a.1*
- Should the bench use an **external DC power brick/bench PSU** (e.g., 12V/24V DC input to the enclosure — safer, no mains wiring inside) or an **internal AC-DC PSU** (`220 VAC` IEC inlet)?

**Answer:** DC barrel jack inlet or SMPSU

### Q-17 — PCB Architecture Preference
*Unlocks: 6.4.4 c.5, `ARCH-DEC-01`*
- Which architecture do you prefer?
  - **`ARCH-CAND-01`**: Single all-in-one Controller PCB (simplest, 1 board to fab).
  - **`ARCH-CAND-02`**: Core Mainboard + Remote Load-Cell AFE board (mounted close to load cell for lower noise) + Optional plug-in Thermal board.

**Answer:** support both, 2 internal, 2 external

### Q-18 — Component & Firmware Preferences
*Unlocks: 6.4.5 a.2, 6.4.5 b.3, 6.4.5 b.5, `DES-DEC-02`*
- Preferred MCU family (e.g., `STM32F4/G4`, `ESP32-S3`, `RP2040`, `Teensy 4.0`)?
- Preferred Load Cell ADC (e.g., `HX711`, `ADS1232`, `ADS1256`, `NAU7802`)?
- Preferred connector family (e.g., `JST-XH`, `Molex Micro-Fit / SPOX`, `GX16 aviation`)?
- Firmware safety watchdog timeout target (e.g., `500 ms` or `1000 ms`)?

**Answer:**
- MCU: ESP32-S3
- Load Cell ADC: NA
- Connectors: JST for easy hand crimp
- Watchdog timeout: NA

### Q-19 — ECAD, MCAD & Fabrication Tools
*Unlocks: 6.4.1 c.1, 6.4.4 a.4, 6.4.5 a.5, 6.4.5 a.6*
- ECAD tool (e.g., `KiCad`, `Altium`, `EasyEDA`):
- MCAD tool (e.g., `SolidWorks`, `Fusion 360`, `Onshape`):
- PCB fab / assembly house (e.g., `JLCPCB`, `PCBWay`):
- Confirm lab test equipment available (oscilloscope, multimeter, calibration weights):

**Answer:**
- ECAD: EasyEDA
- MCAD: Onshape
- PCB Fab: JLCPCB
- Test Equipment: we have all: oscilloscope, multimeter, calibration weights

---

## Part 7: Usability Targets & Trade-Off Weights
*Suggested Respondent: Author / All Stakeholders*

### Q-20 — Usability & Maintainability Targets
*Unlocks: 6.4.1 b.2, `STR-04`, `MOS-01`, `MOS-02`*
- Target maximum time to swap a 3D-printed fixture and start a new test (`STR-04` / `MOS-01`, e.g., `≤ 15 min`):
- Target mean time to diagnose/recover from a sensor or connector fault (`MOS-02`, e.g., `≤ 30 min`):

**Answer:**
- Fixture swap time: ≤ 15 min
- Fault recovery time: ≤ 30 min

### Q-21 — Trade-Off Matrix Confirmation
*Unlocks: 6.4.1 d.1*
- Are the draft solution-class trade-off weights acceptable (`Affordability 30%`, `Reliability 25%`, `Modularity 20%`, `Lead Time 15%`, `Feasibility 10%`), or would you like to adjust them?

**Answer:** TBD

---

## Part 8: Round 2 Pre-PDR Engineering Clarifications (Rev 0.2 → Rev 0.3)
*Suggested Respondent: Dhamdhawach Horsuwan (`STK-05`)*

### Q-22 — "2 Internal, 2 External" Channel Scope & Stepper Option
*Unlocks: `ARCH-DEC-01`, `DES-ELM-01`, `DES-ELM-02`*
- In `Q-17` you specified **"support both, 2 internal, 2 external"**, and in `Q-08` you noted the actuator could be a **Dynamixel or stepper motor**:
  - Does `2 internal, 2 external` mean **2 onboard Load-Cell AFE channels** on the Main PCB + **2 external remote Load-Cell AFE ports**, or does it refer to motor/sensor ports?
  - Should `CFB-MAIN-v1` also include onboard **stepper driver sockets** (e.g., `TMC2209` StepStick), or only `12 V` Dynamixel (`TTL` + `RS-485`) ports?

**Answer:**
- 2 internal / 2 external channel meaning: 2 onboard loadcell amplifier, 2-external module
- Onboard stepper driver support needed?: 3-ch stepper driver sockets like A4988, also we should have chanell for limit switch one for each axis (3 in total)

### Q-23 — Linear Stage Speed vs. 1 mm/rev Leadscrew Physics
*Unlocks: `SYS-PERF-01`*
- With a **`1 mm/rev` leadscrew** (`Q-07`), achieving `100 mm/s` linear speed would require **`100 rev/s` (`6,000 RPM`)** — whereas `12 V` Dynamixels typically run at `~50–100 RPM` (`~0.8–1.7 mm/s`) and steppers typically run up to `~10–25 rev/s` (`10–25 mm/s`).
- Did `100/sec max` mean **`100 mm/min` (`~1.67 mm/s`)**, **`10 mm/s`**, or will a higher-lead screw / high-speed motor be used?

**Answer:** max 10 mm/s or limit on motor

### Q-24 — 12V Power Connector Sizing (30W Heater + 3 Actuators)
*Unlocks: 6.4.3 a.1, `DES-ELM-01`, `DES-ICD-06`*
- Pizza's `30 W` PCB heater draws **`2.5 A` at `12 V`**, plus 3× `12 V` motors under load (`~3–6 A` peak) = **`~6–9 A` total (`75–110 W`)**.
- Standard `5.5 × 2.1 mm` DC barrel jacks are rated for **`≤ 5 A`**. Should we place **both a DC barrel jack (for light/non-thermal use) AND a high-current inlet (`XT30` / screw terminal / `JST-VH`)** for an external `12 V 10 A` SMPSU?

**Answer:** normally 12V 5A is enough, since the gear ratio is very high, however, use XT-30 is generally better, we could use adaptor if needed.

### Q-25 — 24-Bit Load-Cell ADC Part Selection (≥ 100 Hz)
*Unlocks: 6.4.5 a.2, `DES-ELM-02`, `DES-DEC-02`*
- You requested **`> 10 Hz, 100 Hz preferable`** load-cell sampling (`Q-10`), while Load-Cell ADC was left `NA` (`Q-18`). Standard `HX711` maxes out at `80 Hz`.
- Which `JLCPCB`-stocked 24-bit PGA ADC do you prefer: **`CS1237`** (~$0.30, 10/40/640/1280 Hz, 2-wire), **`ADS1220`** (~$3.50, 20–2000 SPS, precision SPI), or **`ADS1256`** (up to 30 kSPS, 8-ch mux)?

**Answer:** HX711 10 Hz basedline is good and acceptable, but we could aim for 100 Hz

### Q-26 — Zero-Install Web UI Connection Mode for Pizza
*Unlocks: 6.4.4 b.7, `DES-ELM-06`, `DES-ICD-01`*
- Since the controller uses **`ESP32-S3`** (`Q-18`) and Pizza prefers a **no-install web-based UI** (`Q-15`), which connection mode should we build?
  - **Option A — Browser WebSerial over USB-C:** Static web page (works offline / from GitHub Pages in Chrome/Edge) talking over the single USB-C cable, zero Wi-Fi setup.
  - **Option B — `ESP32-S3` Wi-Fi Local Web Server:** Hosted directly by `ESP32-S3` (`http://cfb.local`), works from any browser/tablet wirelessly.
  - **Option C — Support Both** (shared frontend UI over WebSerial USB-C + Wi-Fi WebSocket).

**Answer:**
For web WebSerial (USB) or web BLE.
Also some mode called repetitive test, required long long, maybe upto 24 Hrs per sample. due to it need to heat up and cool down untill the adhesive fail. so we need the reliable way to operate and store data.

### Q-27 — Budget Currency & Solution Trade-Off Weights
*Unlocks: 6.4.1 b.1, 6.4.1 d.1, `CON-05`, `STR-10`*
- Please confirm `10,000 per set` (`Q-03`) is **`10,000 THB`** (~$290 USD), and when ready for PDR (`Q-21`), confirm or adjust the solution-class trade-off weights (`Affordability 30%`, `Reliability 25%`, `Modularity 20%`, `Lead Time 15%`, `Feasibility 10%`).

**Answer:**
- Confirm budget currency (THB vs. USD): 10,000 THB
- Trade-off weights (Approve 30/25/20/15/10% or adjust): TBD

---

## Open Problems & To-Do List
*Last updated via Rev 0.3 Integration: 2026-12-06 00:10:00*

| Status | ID | Priority | Category | Item | Notes |
| :---: | :--- | :---: | :--- | :--- | :--- |
| ⬜ Open | `TODO-08` | High | Hardware | Draft `CFB-MAIN-v1` & `CFB-AFE-v1` schematics in EasyEDA (`ESP32-S3`, `XT30` 12V, dual `TTL`/`RS-485`, `3× A4988` sockets, `3×` NC limits, `2` onboard + `2` external uniform load-cell AFEs [`≥ HX711` baseline, `≥ 100 Hz` target], `30W` heater MOSFET, `microSD`, E-Stop) | Target CDR in Week 2 (`DES-ELM-01`, `DES-ELM-02`) |
| ⬜ Open | `TODO-09` | High | Mechanical | Finalize Onshape `2060` portable cube (`≤ 400×400×400 mm`), `150 mm` (`≤ 10 mm/s`) stages, 3-axis limit mounts, `M3`/`M5` fixture template, and `PEEK`/`PTFE`/`FR-4` thermal standoffs for `120 °C` heater | Target CDR in Week 2 (`DES-ELM-03`, `DES-ELM-04`) |
| ⬜ Open | `TODO-10` | Medium | Firmware | Implement `ESP32-S3` firmware with `≤ 24h` autonomous repetitive fatigue engine (`Amb–120 °C`), `microSD` CSV logging, `Dynamixel 2.0` (`TLV` + servo) + stepper control, and `WebSerial`/`WebBLE` | Supports Pizza's 24h adhesive fatigue mode (`DES-ELM-05`, `DES-ELM-06`) |
| ⬜ Open | `TODO-11` | Low | Stakeholder | Finalize provisional solution trade-off weights (`Q-21`/`Q-27`) and complete Week-1 PDR sign-off with Prof. Poramate Manoonpong | Formal PDR gate (`CFB-BRS-001`, `CFB-StRS-001`, `CFB-SyRS-001`) |
| ✅ Done | `TODO-04` | High | Architecture | Clarify "2 internal, 2 external" channel scope & stepper driver need | Resolved in Rev 0.3: 2 onboard + 2 external identical-capability load-cell AFEs; 3× A4988 sockets + 3× axis limits (Q-22) |
| ✅ Done | `TODO-05` | High | Mechanical | Reconcile 100/sec linear speed target with 1 mm/rev leadscrew RPM limit | Resolved in Rev 0.3: max 10 mm/s or motor limit (Q-23) |
| ✅ Done | `TODO-06` | High | Hardware | Size 12V power inlet for 30W heater + 3 motors & select ≥100 Hz 24-bit ADC IC | Resolved in Rev 0.3: XT30 12V 5A inlet; ≥HX711-equiv. (≥10Hz) baseline & ≥100Hz target on all 4 channels (Q-24, Q-25) |
| ✅ Done | `TODO-07` | Medium | Software | Choose ESP32-S3 Zero-Install Web UI mode (WebSerial USB-C vs. Wi-Fi) for Pizza | Resolved in Rev 0.3: WebSerial (USB) + WebBLE + ≤24h autonomous microSD logging (Q-26) |
| ✅ Done | `TODO-01` | High | Hardware | Confirm Dynamixel motor model, voltage (12V/24V), and TTL/RS-485 bus type | Resolved in Rev 0.2: 12V rail, any 12V Dynamixel, dual TTL + RS-485 (Q-06) |
| ✅ Done | `TODO-02` | High | Stakeholder | Collect Pizza's thermal range, heater wattage, and test duration requirements | Resolved in Rev 0.3: Ambient 20–40 °C; Pizza's PCB heater up to 120 °C (≤30W), ≤24h cycles (Q-12, Q-13, Q-26) |
| ✅ Done | `TODO-03` | Medium | Architecture | Decide between Single All-in-One PCB (ARCH-CAND-01) vs. Mainboard + Remote AFE (ARCH-CAND-02) | Resolved in Rev 0.2: Hybrid ARCH-HYB-01 supporting 2 internal + 2 external (Q-17) |
