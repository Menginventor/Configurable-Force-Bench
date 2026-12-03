# Configurable Force Bench — Missing Information Question Sheet

| Field | Value |
| :--- | :--- |
| **Target Worksheet** | [System_Process_Design_Worksheet.md](System_Process_Design_Worksheet.md) (`Rev 0.1` → `Rev 0.2`) |
| **Purpose** | Collect all missing quantitative parameters, hardware specs, and decisions to resolve the 89 `[INFO NEEDED]` placeholders across BRS, StRS, SyRS, and Design Definition. |
| **How to Use** | Fill in the **Answer:** line under each question (or leave a note/estimate), save this file, and tell the assistant to apply your answers to the worksheet and rebuild the site. |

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
- Travel range (Axis 1 / Axis 2): 
- Drive mechanism & repeatability: 
- Speed range: 

### Q-08 — Rotational Stage Specifications
*Unlocks: `SYS-PERF-02`*
- Required angular range (e.g., `0–360°` continuous or `±180°`) and angular repeatability (e.g., `±0.2°`)?

**Answer:** 

### Q-09 — Aluminum Frame, Footprint & Fixture Mounting Pattern
*Unlocks: `CON-07`, `SYS-CONST-02`, `SYS-PERF-04`, `TPM-03`, `DES-ICD-08`*
- Aluminum extrusion profile size currently used (e.g., `2020`, `2040`, `3030`)?
- Maximum benchtop footprint (W × D × H in mm) and max weight (kg)?
- Maximum allowable frame deflection under max rated load (e.g., `≤ 0.1 mm` at `50 N`) or minimum stiffness (N/mm)?
- Preferred standardized bolt pattern for 3D-printed custom fixtures (e.g., `M4` or `M5` grid at `20 mm` spacing)?

**Answer:**
- Profile size: 
- Max dimensions & weight: 
- Max deflection / stiffness: 
- Fixture bolt pattern: 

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
- Load cell model(s) & capacity: 
- Accuracy, resolution & noise floor: 
- Sampling rate: 
- Overload halt threshold: 

### Q-11 — Calibration Repeatability Target (`MOE-01`)
*Unlocks: `MOE-01`*
- What repeatability metric/target defines a successful 2D/3D sensor calibration run (e.g., `< 1% FS` RMSE across 5 repeated sweeps)?

**Answer:** 

---

## Part 4: Thermal Cycling & Adhesive Testing (Pizza's Use Case)
*Suggested Respondent: Pizza (`STK-02`)*

### Q-12 — Temperature Range, Accuracy & Ramp Profile
*Unlocks: `STR-03`, `SYS-PERF-05`, `TPM-04`*
- Target temperature range (e.g., `Ambient to 120 °C`, `150 °C`, or `200 °C`)?
- Required steady-state temperature accuracy/stability (e.g., `±1.0 °C` or `±2.0 °C`)?
- Desired heating ramp rate (e.g., `5 °C/min`) and active cooling needed (fan) or passive cool-down?

**Answer:**
- Temperature range: 
- Steady-state accuracy: 
- Ramp rate & cooling preference: 

### Q-13 — Heater Hardware & Test Duration
*Unlocks: `SC-03`, `MOE-02`, `SYS-QUAL-05`, `DES-ICD-04`, 6.4.5 b.5*
- What heater type, voltage, and wattage are used or preferred (e.g., `24V DC` silicone/cartridge heater `40–100 W`, or `220 VAC` heater with SSR)?
- What temperature sensor is used (e.g., `NTC 100k thermistor`, `PT100 RTD`, `K-type thermocouple`)?
- Typical continuous automated test duration (e.g., `2 hours`, `8 hours`, `overnight 12 hours`) and required completion reliability (e.g., `≥ 99%`)?

**Answer:**
- Heater type, voltage & power (W): 
- Temperature sensor type: 
- Typical run duration & reliability target: 

---

## Part 5: External SUT (3-Axis Magnetic Sensor) & Host Software
*Suggested Respondent: P'Harn, Meng, Gem, Aon (`STK-01`, `STK-03`)*

### Q-14 — 3-Axis Magnetic Sensor & SUT Integration
*Unlocks: 6.4.2 b.3, 6.4.2 b.5, 6.4.2 e.4, `SYS-INT-04`, `TPM-02`*
- Should the 3-axis magnetic sensor connect **directly to the CFB Controller PCB** (via an `I2C`/`SPI` expansion header) or connect separately to the Host PC with a hardware sync trigger?
- Are there non-magnetic material or EMI clearance requirements near the sensor under test (e.g., no steel screws or high-current traces within `X mm`)?
- Maximum acceptable timestamp skew between force, position, and SUT readings (`TPM-02`, e.g., `≤ 5 ms`)?

**Answer:**
- Connection method (Direct PCB I2C/SPI vs. Separate PC + Sync Trigger): 
- Magnetic/EMI clearance needs: 
- Max timestamp skew: 

### Q-15 — Host Software Interface & Existing Lab Stack
*Unlocks: 6.4.2 b.4, 6.4.4 b.7*
- What host software interface do users prefer? (Select all that apply: `Python API/scripts`, `Desktop GUI (PyQt/Tkinter/Web)`, `ROS2`, `MATLAB`)
- Do you already have existing Python/Dynamixel SDK scripts that the new controller should remain compatible with?

**Answer:** 

---

## Part 6: Architecture, Electronics & Tooling Preferences
*Suggested Respondent: Hardware / Firmware Engineer (`STK-05`)*

### Q-16 — Power Supply Topology
*Unlocks: 6.4.3 a.1*
- Should the bench use an **external DC power brick/bench PSU** (e.g., 12V/24V DC input to the enclosure — safer, no mains wiring inside) or an **internal AC-DC PSU** (`220 VAC` IEC inlet)?

**Answer:** 

### Q-17 — PCB Architecture Preference
*Unlocks: 6.4.4 c.5, `ARCH-DEC-01`*
- Which architecture do you prefer?
  - **`ARCH-CAND-01`**: Single all-in-one Controller PCB (simplest, 1 board to fab).
  - **`ARCH-CAND-02`**: Core Mainboard + Remote Load-Cell AFE board (mounted close to load cell for lower noise) + Optional plug-in Thermal board.

**Answer:** 

### Q-18 — Component & Firmware Preferences
*Unlocks: 6.4.5 a.2, 6.4.5 b.3, 6.4.5 b.5, `DES-DEC-02`*
- Preferred MCU family (e.g., `STM32F4/G4`, `ESP32-S3`, `RP2040`, `Teensy 4.0`)?
- Preferred Load Cell ADC (e.g., `HX711`, `ADS1232`, `ADS1256`, `NAU7802`)?
- Preferred connector family (e.g., `JST-XH`, `Molex Micro-Fit / SPOX`, `GX16 aviation`)?
- Firmware safety watchdog timeout target (e.g., `500 ms` or `1000 ms`)?

**Answer:**
- MCU: 
- Load Cell ADC: 
- Connectors: 
- Watchdog timeout: 

### Q-19 — ECAD, MCAD & Fabrication Tools
*Unlocks: 6.4.1 c.1, 6.4.4 a.4, 6.4.5 a.5, 6.4.5 a.6*
- ECAD tool (e.g., `KiCad`, `Altium`, `EasyEDA`):
- MCAD tool (e.g., `SolidWorks`, `Fusion 360`, `Onshape`):
- PCB fab / assembly house (e.g., `JLCPCB`, `PCBWay`):
- Confirm lab test equipment available (oscilloscope, multimeter, calibration weights):

**Answer:**
- ECAD: 
- MCAD: 
- PCB Fab: 
- Test Equipment: 

---

## Part 7: Usability Targets & Trade-Off Weights
*Suggested Respondent: Author / All Stakeholders*

### Q-20 — Usability & Maintainability Targets
*Unlocks: 6.4.1 b.2, `STR-04`, `MOS-01`, `MOS-02`*
- Target maximum time to swap a 3D-printed fixture and start a new test (`STR-04` / `MOS-01`, e.g., `≤ 15 min`):
- Target mean time to diagnose/recover from a sensor or connector fault (`MOS-02`, e.g., `≤ 30 min`):

**Answer:**
- Fixture swap time: 
- Fault recovery time: 

### Q-21 — Trade-Off Matrix Confirmation
*Unlocks: 6.4.1 d.1*
- Are the draft solution-class trade-off weights acceptable (`Affordability 30%`, `Reliability 25%`, `Modularity 20%`, `Lead Time 15%`, `Feasibility 10%`), or would you like to adjust them?

**Answer:**

---

## Open Problems & To-Do List
*Last updated via Local Web Interface: 2026-12-04 00:45:00*

| Status | ID | Priority | Category | Item | Notes |
| :---: | :--- | :---: | :--- | :--- | :--- |
| ⬜ Open | `TODO-01` | High | Hardware | Confirm Dynamixel motor model, voltage (12V/24V), and TTL/RS-485 bus type | Needed before schematic capture (Q-06) |
| ⬜ Open | `TODO-02` | High | Stakeholder | Collect Pizza's thermal range, heater wattage, and test duration requirements | Blocks thermal module power/safety design (Q-12, Q-13) |
| ⬜ Open | `TODO-03` | Medium | Architecture | Decide between Single All-in-One PCB (ARCH-CAND-01) vs. Mainboard + Remote AFE (ARCH-CAND-02) | Key PDR decision (Q-17) |
