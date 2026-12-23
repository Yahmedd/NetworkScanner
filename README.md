# Network Scanner

A Python desktop application for network discovery, host enumeration, port scanning, service identification, OS fingerprinting, and Nmap-based vulnerability assessment.

The project provides a graphical interface built with **PySide6** and uses **Nmap** through the `python-nmap` wrapper.

![Dashboard: the hosts found on a lab network, on a map with one square per address](assets/dashboard.png)

The screenshot uses invented lab data.

## Overview

Network Scanner provides a simple graphical interface for common network reconnaissance and assessment tasks.

It can:

- discover active hosts across a CIDR network
- identify hostnames, MAC addresses, and vendors
- perform TCP, UDP, and SYN scans
- enumerate open ports and services
- perform Nmap NSE discovery scans
- run Nmap vulnerability scripts
- attempt operating-system fingerprinting
- display discovered hosts visually
- export scan results to text files

## Application Flow

```mermaid
flowchart LR
    A[Target IP / Network] --> B[PySide6 GUI]
    B --> C[python-nmap]
    C --> D[Nmap Engine]

    D --> E[Host Discovery]
    D --> F[Port & Service Scan]
    D --> G[OS Detection]
    D --> H[NSE Scripts]

    E --> I[Results Dashboard]
    F --> I
    G --> I
    H --> I

    I --> J[Host Details]
    I --> K[Export Results]
```

## Scan Capabilities

### Host Discovery

The application accepts an IPv4 address and CIDR prefix and performs Nmap host discovery.

Example operation:

```text
192.168.1.0/24
```

Three discovery methods are available:

| Method | Nmap options |
|---|---|
| Standard | `-sn --max-retries 2` |
| ARP | `-sn -PR --max-retries 2` |
| Ping | `-sn -PE --max-retries 2` |

Scans run in the background, so the window stays usable.

For each discovered host, the application can display:

- IP address
- hostname
- MAC address
- hardware vendor

The dashboard shows the network as a map with one square per address, for networks up to /24. Hosts that answered are filled, and listed in a table below.

## Supported Scan Modes

| Scan | Purpose |
|---|---|
| TCP Scan | TCP connection-based port discovery |
| UDP Scan | UDP scanning of common ports |
| SYN Scan | TCP SYN-based reconnaissance |
| Discovery Scan | Nmap NSE discovery scripts |
| Vulnerability Scan | Service detection with Nmap vulnerability scripts |
| OS Detection | Operating-system fingerprinting |

### TCP Scan

```text
-sT -T4 --max-retries 2
```

### UDP Scan

```text
-sU -T4 --max-retries 2 --top-ports 100
```

### SYN Scan

```text
-sS -T4 --max-retries 2
```

### Discovery Scripts

```text
--script=discovery
```

### Vulnerability Scan

```text
-sV --script vuln --max-retries 2
```

### OS Detection

```text
-O --osscan-guess -T4 --max-retries 2
```

## Results

The interface displays information returned by Nmap, including:

- host status
- TCP ports
- UDP ports
- port state
- detected services
- Nmap NSE script output
- OS matches
- OS-detection confidence
- host discovery information

Selecting a filled square, or double-clicking a row, also performs additional OS fingerprinting and displays host details.

## Export

Scan and discovery results can be exported directly from the interface as a `.txt` file.

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python |
| GUI | PySide6 / Qt |
| Network Scanner | Nmap |
| Python Integration | python-nmap |
| Resource Management | Qt Resource System |

## Installation

### Prerequisites

You need:

- Python 3
- Nmap installed on the operating system
- Nmap available through the system PATH

Some scan types, particularly **SYN scanning, UDP scanning, and OS detection**, may require elevated privileges depending on the operating system.

### Clone

```bash
git clone https://github.com/Yahmedd/NetworkScanner.git
cd NetworkScanner
```

### Install Python dependencies

```bash
pip install -r requirements.txt
```

### Run

```bash
python main.py
```

## Repository Structure

```text
NetworkScanner/
├── assets/
├── icons/
├── interface.py
├── main.py
├── resources.qrc
├── resources_rc.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

### Main Files

**`main.py`**

Contains the application logic, Nmap integration, host discovery, scan execution, result processing, host-detail functionality, and result export.

**`interface.py`**

Window layout, style and the address map.

**`resources.qrc` / `resources_rc.py`**

Qt resource definitions and compiled application resources.

## What This Project Demonstrates

- Python network programming
- network reconnaissance
- Nmap automation
- TCP and UDP scanning
- service enumeration
- host discovery
- OS fingerprinting
- Nmap NSE integration
- vulnerability-assessment automation
- graphical Python application development
- PySide6 / Qt
- scan-result processing and visualization

## Security & Ethical Use

This project is intended for:

- educational environments
- personal labs
- authorized security assessments
- networks and systems you own or have explicit permission to test

Do not use the scanner against systems without authorization.

## Limitations

This application is a graphical automation layer around Nmap and does not replace a complete vulnerability-management or penetration-testing platform.

Results depend on:

- target availability
- firewall configuration
- Nmap capabilities
- operating-system permissions
- scan type
- network conditions

## License

MIT License.
