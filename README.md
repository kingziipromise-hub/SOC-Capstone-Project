# Security Operations Centre (SOC) – Mini-SOC Capstone Project

## Project Overview

This project demonstrates the fundamental activities of a Security Operations Centre (SOC), including security monitoring, event analysis, threat detection, risk assessment, and incident response.

The project was developed using **Kali Linux and Python** as an academic cybersecurity capstone project. It uses a simulated security event dataset to demonstrate how a junior SOC analyst can identify suspicious activities, generate security alerts, document findings, and recommend appropriate response measures.

## Project Objectives

- Understand basic Security Operations Centre (SOC) operations.
- Analyse security events and identify suspicious activities.
- Use Python to automate basic threat detection.
- Identify potential security incidents.
- Assess risks associated with detected activities.
- Develop an incident timeline and response plan.
- Document findings in a professional security investigation report.

## Tools and Technologies

| Tool | Purpose |
|---|---|
| Kali Linux | Security analysis environment |
| Python 3 | Automated security event detection |
| CSV | Security event dataset |
| SHA-256 | File integrity verification |
| Nano | Editing scripts and reports |
| Git and GitHub | Version control and project hosting |

## Lab Environment

- Operating System: Kali Linux
- Programming Language: Python 3
- Project Type: Academic Mini-SOC Simulation
- Target System: `server01`
- Case ID: `SOC-001`

## Project Structure

```text
SOC-Capstone/
│
├── data/
│   └── events.csv
│
├── scripts/
│   └── soc_detector.py
│
├── reports/
│   ├── final_soc_report.txt
│   ├── incident_response_plan.txt
│   ├── incident_timeline.txt
│   ├── risk_assessment.txt
│   └── detection_worksheet.txt
│
├── evidence/
│   ├── detection_alerts.txt
│   ├── file_hashes.txt
│   ├── initial_findings.txt
│   │
│   └── screenshots/
│
└── README.md
```

## Detection and Analysis

The project uses a Python-based detection script to analyse security events from a simulated CSV dataset.

The investigation demonstrates the identification of activities such as:

- Repeated failed SSH authentication attempts.
- Successful login activity.
- Suspicious privilege changes.
- Access to sensitive directories.
- Unexpected service activity.

The detection process generates security alerts that can be reviewed and documented for further investigation.

## Key Findings

During the simulated investigation, the following activities were documented:

1. Repeated failed SSH login attempts involving an administrative account.
2. A subsequent successful login associated with the same source address.
3. A privilege change from an administrative account to root.
4. Access to a sensitive directory.
5. Unexpected service activity.

The Python detection script generated four security alerts during the exercise.

These findings were documented in the investigation reports and supporting evidence.

## Incident Response

The project includes an incident response plan covering the basic stages of handling a suspected security incident:

1. Identification
2. Analysis
3. Containment
4. Eradication
5. Recovery
6. Lessons learned

## Reports and Documentation

The repository contains the following investigation documents:

- **Final SOC Report:** Summary of the investigation, findings, and recommendations.
- **Incident Response Plan:** Recommended response procedures.
- **Incident Timeline:** Chronological record of investigated events.
- **Risk Assessment:** Assessment of identified security risks.
- **Detection Worksheet:** Documentation of the detection process.

## Evidence and Screenshots

The `evidence/` directory contains supporting documentation, detection alerts, file hashes, initial findings, and screenshots showing different stages of the project.

## Learning Outcomes

Through this project, I gained practical experience in:

- Basic SOC operations and security monitoring.
- Security event analysis.
- Python-based detection automation.
- Authentication event investigation.
- Incident documentation and reporting.
- Risk assessment and incident response.
- Using Git and GitHub for project management.

## Project Limitations

This is an academic Mini-SOC simulation, not a production security monitoring platform.

The project uses a simulated event dataset and basic Python detection logic. It does not replace enterprise SIEM solutions or provide continuous real-time monitoring.

## Disclaimer

This project was developed strictly for educational and academic purposes. The dataset represents simulated security events in a controlled learning environment. It is not intended to represent an actual security breach or unauthorized investigation of a real organization.

---

**Project:** Security Monitoring, Threat Detection and Incident Response (Mini-SOC Project)

**Case ID:** SOC-001

**Environment:** Kali Linux

**Focus:** Cybersecurity | SOC Operations | Threat Detection | Incident Response

## Project Screenshots

The following screenshots provide visual evidence of the Mini-SOC project development, security event analysis, Python detection activities, and investigation documentation.

### 1. Kali Linux Environment
![Kali Linux Environment](evidence/screenshots/portfolio/01-kali-environment.png)

### 2. Project Directory Structure
![Project Structure](evidence/screenshots/portfolio/02-project-structure.png)

### 3. System Monitoring
![System Monitoring](evidence/screenshots/portfolio/03-system-monitoring.png)

### 4. Security Event Log Analysis
![Event Log Analysis](evidence/screenshots/portfolio/04-event-log-analysis.png)

### 5. Python Detection
![Python Detection](evidence/screenshots/portfolio/05-python-detection.png)

### 6. SOC Investigation
![SOC Investigation](evidence/screenshots/portfolio/06-soc-investigation.png)

### 7. Investigation Report
![Investigation Report](evidence/screenshots/portfolio/07-investigation-report.png)

### 8. Risk Assessment
![Risk Assessment](evidence/screenshots/portfolio/08-risk-assessment.png)

## SOC Detection Workflow

The following workflow illustrates the security monitoring and investigation process implemented in this project.

```mermaid
flowchart TD
    A["Simulated Security Events"] --> B["Python Detection Script"]
    B --> C["Security Alerts"]
    C --> D["Analyst Review and Investigation"]
    D --> E["Risk Assessment"]
    E --> F["Incident Timeline and Response Plan"]
    F --> G["Final SOC Investigation Report"]

```
