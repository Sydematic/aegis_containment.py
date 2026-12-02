# Project Aegis-Bio: Quantum-Assisted Bio-Digital Immune System

**Proof-of-Concept Prototype for Mozilla Foundation Fellowship, Emergent Ventures, & Biswas Family Foundation**  
**Author:** Sydni Poteat | M.S. Candidate in Cybersecurity (Norwich University)

<img width="1536" height="1024" alt="aegis-architecture" src="https://github.com/user-attachments/assets/3ca2f788-28c2-4063-acf9-361b73d686a5" />

## Overview
**Project Aegis-Bio** treats digital networks and biological telemetry as interconnected, self-healing systems. Inspired by **Quantum Village** and open-source signal processing for low-cost diamond quantum sensors, this prototype demonstrates active breach containment by sealing off compromised nodes in milliseconds.

## Live Telemetry Visualizer (`dashboard.py`)
  <img width="1881" height="1022" alt="aegis-dashboard" src="https://github.com/user-attachments/assets/c682caf0-97b9-4bb0-84cd-6095528930b7" />


## Key Capabilities
1. **Post-Quantum Telemetry Verification:** Uses SHA3-256 cryptographic integrity checks (`QuantumIntegrityVerifier`).
2. **Dual-Channel Signal Processing:** Monitors clinic network infrastructure (`NET_NODE_01`) and diamond quantum biosensors (`BIO_Q_SENSOR_01`).
3. **Automated Bulkhead Containment & Recovery:** Isolates compromised nodes in `0.4 ms` and reroutes to clean redundant states.

## How to Run the Demo
```bash
git clone https://github.com
cd aegis_containment.py

# Option 1: Run the terminal simulation
python aegis_containment.py

# Option 2: Launch the interactive browser dashboard
python dashboard.py
```<img width="1881" height="1022" alt="aegis-dashboard" src="https://github.com/user-attachments/assets/13c9cb06-590f-47df-8a21-c14e304274c3" />


#### 12-Month Fellowship Roadmap (2027–2028)

* **Q1:** Integrate NIST-standardized post-quantum key encapsulation (ML-KEM / liboqs) and expand signal processing filters with Quantum Village mentors.
* **Q2:** Build real-time anomaly detection models tailored to open-source diamond quantum sensor datasets and community clinic networks.
* **Q3:** Release an interactive web dashboard and reproducible testbed for small organizations and independent researchers.
* **Q4:** Publish open-source curriculum modules, security audit checklists, and v1.0 release ahead of MozFest 2027.

#### License

Released under the **MIT License** to support open-source digital commons and accessible community resilience.
