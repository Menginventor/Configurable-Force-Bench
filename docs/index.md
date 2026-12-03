# Configurable Force Bench — Systems Engineering Documentation

> **Organization:** BRAIN Robotics Lab, School of Information Science and Technology (IST), VISTEC  
> **Revision:** `Rev 0.1` (`v0.1.0-draft`) · **Status:** Working Draft (Pre-Baseline) · **Last Generated:** 2026-12-03

## Specification Suite

This site publishes the linked **ISO/IEC/IEEE 15288:2023** & **ISO/IEC/IEEE 29148:2018** specifications automatically generated from the master engineering worksheet (`System_Process_Design_Worksheet.md`).

| Document | ID | ISO Reference | Items | Link |
| :--- | :--- | :--- | :---: | :--- |
| **Business Requirements Specification (BRS)** | `CFB-BRS-001` | ISO 15288 §6.4.1 / ISO 29148 §9.2 | Problem, SWOT, 4 Solution Classes | [Open BRS →](BRS.md) |
| **Stakeholder Requirements Specification (StRS)** | `CFB-StRS-001` | ISO 15288 §6.4.2 / ISO 29148 §9.3 | 10 Stakeholder Reqs · 8 Needs | [Open StRS →](StRS.md) |
| **System Requirements Specification (SyRS / SYS)** | `CFB-SyRS-001` | ISO 15288 §6.4.3 / ISO 29148 §9.4 | 18 System Reqs · 8 ICDs | [Open SyRS →](SyRS.md) |
| **Requirements Traceability Matrix (RTM)** | `CFB-RTM-001` | ISO 15288 §6.4.1–6.4.5 | 89 Open `[INFO NEEDED]` Items | [Open RTM →](RTM.md) |

---

## System Overview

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

## System Architecture Overview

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

---

## Workflow: Updating Specifications

1. Edit the master worksheet `System_Process_Design_Worksheet.md` (bump the revision in the **Revision History** table when baselining).
2. Run the generator:
   ```bash
   python scripts/generate_specs.py
   ```
3. Commit and push to GitHub — GitHub Pages automatically serves the updated `docs/` web view.
