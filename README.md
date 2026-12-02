# Project Aegis-Bio: Quantum-Assisted Bio-Digital Immune System

**Open Source Proof-of-Concept Prototype**
**Author:** Sydni Poteat

<img width="1536" height="1024" alt="aegis-architecture (1)" src="https://github.com/user-attachments/assets/bc0b874f-aaa3-4218-ba23-f052af2a4bcd" />


## Overview
**Project Aegis-Bio** treats digital networks and biological telemetry as interconnected, self-healing systems. Inspired by **Quantum Village** and open-source signal processing for low-cost diamond quantum sensors, this prototype demonstrates active breach containment: detecting anomalies early, isolating compromised nodes, and restoring a clean state. All sensor data in this prototype is simulated.

## Live Telemetry Visualizer (`dashboard.py`)
<img width="1881" height="1022" alt="aegis-dashboard" src="https://github.com/user-attachments/assets/c682caf0-97b9-4bb0-84cd-6095528930b7" />

## Key Capabilities
1. **Telemetry Integrity Verification:** Uses SHA3-256 cryptographic integrity checks (`QuantumIntegrityVerifier`). Authenticated, post-quantum-ready cryptography is on the roadmap.
2. **Dual-Channel Signal Processing:** Monitors clinic network infrastructure (`NET_NODE_01`) alongside a simulated diamond quantum biosensor (`BIO_Q_SENSOR_01`).
3. **Automated Bulkhead Containment & Recovery:** Isolates compromised nodes in `0.4 ms` (measured in simulation) and reroutes to clean redundant states.

## Current Limitations
* Sensor data is simulated. Real open datasets are planned for the next phase.
* SHA3-256 is a hash integrity check, not authentication. Replacing it with authenticated cryptography (ML-KEM / ML-DSA via liboqs) is the first roadmap item.
* Containment latency is measured only in simulation and is not a real-world guarantee.

## How to Run the Demo
No external dependencies are required. The demo runs on standard Python 3.8+.

```bash
git clone https://github.com/YOUR-USERNAME/aegis-bio-quantum-containment.git
cd aegis-bio-quantum-containment

# Option 1: Run the terminal simulation
python aegis_containment.py

# Option 2: Launch the interactive browser dashboard
python dashboard.py
```

## 12-Month Roadmap
Quarters are counted from the project start date.

* **Q1:** Replace the hash-only check with authenticated, post-quantum-ready cryptography (ML-KEM / ML-DSA via liboqs) and expand signal processing filters with Quantum Village mentors.
* **Q2:** Build real-time anomaly detection models using open diamond quantum sensor, physiological, and network datasets.
* **Q3:** Release an interactive web dashboard and reproducible testbed for small organizations and independent researchers.
* **Q4:** Publish open-source curriculum modules, security audit checklists, and a v1.0 release at the end of the 12 months.

Released under the **MIT License** to support open-source digital commons and accessible community resilience.
