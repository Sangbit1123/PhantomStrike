# PhantomStrike

## Red Team Assessment & Adversary Emulation Platform

PhantomStrike is a cybersecurity project designed to simulate a complete adversary attack lifecycle within a controlled laboratory environment. The project demonstrates offensive security techniques across multiple stages of the MITRE ATT&CK framework while providing a FastAPI-based backend for tracking findings, attack phases, victim information, evidence, and ATT&CK mappings.

The objective of PhantomStrike is to emulate realistic attacker behavior, document security findings, map techniques to MITRE ATT&CK, and improve understanding of post-exploitation workflows and defensive security controls.

For more detailed information visit the Phantomstrike Report.

---

## Assessment Overview

| Category          | Details             |
| ----------------- | ------------------- |
| Assessment Type   | Red Team Simulation |
| Environment       | Isolated Laboratory |
| Attacker Platform | Kali Linux          |
| Target Platform   | Windows 10          |
| Framework         | MITRE ATT&CK        |
| Backend           | FastAPI             |
| Language          | Python              |
| Version Control   | Git & GitHub        |

---

## Attack Lifecycle

The engagement simulated a complete attack chain:

```text
Reconnaissance
      ↓
Phishing
      ↓
Browser Exploitation
      ↓
Payload Delivery
      ↓
Command & Control
      ↓
Privilege Escalation
      ↓
Credential Access
      ↓
Defense Evasion
      ↓
Persistence
```

---

## Tools & Infrastructure

### Attacker Environment

| Component            | Technology           |
| -------------------- | -------------------- |
| Operating System     | Kali Linux           |
| Reconnaissance       | Nmap                 |
| Browser Exploitation | BeEF Framework       |
| Payload Generation   | msfvenom             |
| Command & Control    | Metasploit Framework |
| Post-Exploitation    | Meterpreter          |

### Target Environment

| Component             | Technology                |
| --------------------- | ------------------------- |
| Operating System      | Windows 10                |
| Endpoint Protection   | Windows Defender          |
| Browser               | Chromium-Based Browser    |
| Persistence Mechanism | Windows Registry Run Keys |

### Backend Infrastructure

| Component         | Technology      |
| ----------------- | --------------- |
| Language          | Python          |
| Framework         | FastAPI         |
| API Documentation | Swagger/OpenAPI |
| Data Storage      | JSON            |
| Server            | Uvicorn         |
| Version Control   | Git & GitHub    |

---

## MITRE ATT&CK Techniques Demonstrated

| MITRE ID  | Technique                             | Tactic               |
| --------- | ------------------------------------- | -------------------- |
| T1595     | Active Scanning                       | Reconnaissance       |
| T1566     | Phishing                              | Initial Access       |
| T1189     | Drive-by Compromise                   | Initial Access       |
| T1056.003 | Web Portal Capture                    | Credential Access    |
| T1204.002 | User Execution                        | Execution            |
| T1562.001 | Impair Defenses                       | Defense Evasion      |
| T1573     | Encrypted Channel                     | Command & Control    |
| T1055     | Process Injection                     | Defense Evasion      |
| T1068     | Exploitation for Privilege Escalation | Privilege Escalation |
| T1003.002 | OS Credential Dumping: SAM            | Credential Access    |
| T1547.001 | Registry Run Keys                     | Persistence          |
| T1070.001 | Clear Windows Event Logs              | Defense Evasion      |

---

## Key Findings

### Critical Findings

* Browser Exploitation via BeEF
* Credential Theft through Social Engineering
* Privilege Escalation to NT AUTHORITY\SYSTEM
* Credential Dumping from SAM Database
* Registry-Based Persistence

### High Severity Findings

* Payload Delivery via User Execution
* Endpoint Defense Evasion
* Process Migration into Trusted Processes

---

## Backend Capabilities

The FastAPI backend provides structured access to assessment data, attack phases, victim information, evidence, and MITRE ATT&CK mappings.

### Findings Management

```http
GET  /api/findings
POST /api/findings/add
```

### Victim Information

```http
GET  /api/victim
POST /api/victim/update
```

### Attack Phase Tracking

```http
GET  /api/phases
POST /api/phase/update
```

### MITRE ATT&CK Mapping

```http
GET /api/mitre

---

## API Documentation

Interactive API documentation is automatically generated using Swagger UI.

```text
http://localhost:8000/docs
```

---

## Skills Demonstrated

* Red Team Operations
* Adversary Emulation
* MITRE ATT&CK Mapping
* Network Reconnaissance
* Browser Exploitation
* Social Engineering Simulation
* Payload Delivery Techniques
* Privilege Escalation
* Credential Access
* Persistence Mechanisms
* Defense Evasion
* REST API Development
* FastAPI
* Python Development
* Git Version Control
* Security Documentation

---

## Project Structure

```text
PhantomStrike/
│
├── app.py
│
├── data/
│   ├── findings.json
│   ├── victim.json
│   ├── phases.json
│   └── mitre.json
│
├── recon/
├── beef/
├── payloads/
├── post_exploit/
├── mitre/
├── screenshots/
├── report/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Sangbit1123/PhantomStrike.git
cd PhantomStrike
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the API server:

```bash
uvicorn app:app --reload
```

Access Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Future Enhancements

* Automated Assessment Report Generation
* ATT&CK Heatmap Visualization
* Evidence Management Dashboard
* Automated Risk Scoring
* Detection Engineering Integration
* Purple Team Workflow Support
* SQLite-Based Persistent Storage
* Authentication & Role-Based Access Control

---

## Security Notice

This project was conducted exclusively in a self-owned isolated laboratory environment for educational, research, and portfolio purposes.

No external systems, organizations, networks, or individuals were targeted during testing. All offensive security activities were performed on authorized systems under controlled conditions.

---

## Author

**Sangbit Pramanick**
Cybersecurity Research
