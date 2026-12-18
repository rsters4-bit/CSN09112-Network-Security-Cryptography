## Coursework: Botnet Analysis with Intrusion Detection

**Author** Steven Baruc (40772308)

**Module:** CSN09112 - Network Security and Cryptography (Edinburgh Napier University)

**Submission Date** 18 December 2026

## Overview

This Coursework investigates a provided botnet agent (b.exe) and Command and Control (C2) controller (c.exe) inside an isolated two-subnet VMware Workstation testbed. Using a hybrid methodology combining dynamic packet capture in Wireshark, static .NET CIL disassembly (monodis), classical cryptanalysis, and manual Netcat (nc) replay the study identifies the botnet's port probing behaviour, host file system API calls, session ID derivation, and CRLF terminated C2 protocol. These verified findings inform six custom Snort 2.9.20-WIN64 Intrusion Detection System (IDS) signatures (sid:1000001-1000006) and a stateful Windows Defender Firewall egress block rule (Block-Botnet-C2-5000-5010) covering TCP ports (5000-5010).

### Artefact Integrity (SHA-256)
| Artefact | Size | SHA-256 Digest |
| :--- | :--- | :--- |
| `b.exe` (Bot Agent) | 86,016 bytes | `67873102e0586ed8ec324f1845f438dac56806ccd9c5e0aed4642da0d7cf7c05` |
| `c.exe` (C2 Controller) | 749,568 bytes | `0fab880fc1c03d51e150e2e361ff25ced538a9424b61d45e0b3734db5cf68134` |
| `cw.zip` (Original Archive) | 587,935 bytes | `6e6c56077cdc63cce814e802052f997cd4f1f4a3d2dee17f9c6c7b36d4d0725d` |

### Progress Checklist
- [x] **Section 3:** Isolated Host-Only testbed (`192.168.50.0/24' and '192.168.60.0/24'), Ipv4 forwarding, Snort '2.9.20-WIN64' validated, `c.exe` verified on Kali
- [x] **Section 4:** Baseline Wireshark capture (`pcaps/`), static analysis, and payload decoding (`analysis/`)
- [x] **Section 5:** Custom Snort rules & alerts (`ids-snort/`), egress firewall blocking TCP 5000–5010 (`firewall/`)

### Testbed Setup
* **Network:** Two isolated VMware Workstation subnets - Internal Host-Only (`VMnet1`, `192.168.50.0/24`) and External C2 LAN segment ('192.168.60.0/24')
* **Windows 10 (Target & Snort IDS):** 'Ethernet0' (`192.168.50.10/24`, gateway '192.168.50.20') - Snort '2.9.20-WIN64 GRE (Build 82)' (interface '4'), Wireshark, Windows Defender Firewall ('Block-Botnet-C2-5000-5010'), 'b.exe' ('c.exe' also staged in 'C:\cw\')
* **Kali Linux (Gateway & C2 Controller):** 'eth0' (`192.168.50.20`, 'VMnet1' and 'eth1' ('192.168.60.20/24', External C2 LAN segment), 'net.ipv4.ip_forward=1' — Mono (`c.exe`), 'monodis', Wireshark / 'tshark' Python 3, `nc`

### Section 3: Testbed Setup Evidence
* **Windows 10 — Wireshark 5.0.0 Installation:**
  <img width="2201" height="1375" alt="image" src="https://github.com/user-attachments/assets/fe0b15c1-3f48-4aff-9053-a72f6d6605e2" />

* **Windows 10 — Snort 2.9.20 Installation:**
<img width="1993" height="1237" alt="image" src="https://github.com/user-attachments/assets/0ebb52fb-da9b-46a7-acf9-19c9da348c6b" />

* **Windows 10 — Snort Version (`-V`) & Interface Index (`-W`) Check:**
 <img width="2091" height="878" alt="image" src="https://github.com/user-attachments/assets/eb6eef11-2a79-4a96-935f-150a48fdb057" />

* **Windows 10 — ILSpy 11.3 Installation:**
<img width="2558" height="1415" alt="image" src="https://github.com/user-attachments/assets/22be5a72-aa34-48a7-a17b-d391b5c9469f" />

* **Kali Linux — Mono, Snort & Unzip Dependencies Installed:**
<img width="2556" height="1368" alt="image" src="https://github.com/user-attachments/assets/4acd9dfc-4837-44c9-9e95-c45192ca8b0b" />

### Section 4: Botnet Analysis and Incident Report Evidence
* **Cross-Subnet C2 session - initializing session between b.exe (192.168.50.10) and mono c.exe (192.168.60.20) showing unique Botnet ID generation for ID 40772308.**
<img width="821" height="169" alt="image" src="https://github.com/user-attachments/assets/4007edff-ca30-445f-b971-1bf8dcec69fa" />
<img width="644" height="181" alt="image" src="https://github.com/user-attachments/assets/d38a73cc-20a9-4449-ab41-0d9c0039b0f4" />

* **Baseline Wireshark trace - (baseline_40772308.pcpapng) capturing TCP port scanning across 5000-5010 and active C2 session setup on port 5001.**
<img width="2213" height="1317" alt="image" src="https://github.com/user-attachments/assets/908599d9-c594-4949-a2f4-55773b278ab0" />

* **Reassembled application layer C2 request - response dialogue extracted from baseline_40772308.pcapng.**
  <img width="1949" height="1093" alt="image" src="https://github.com/user-attachments/assets/a344d5b3-9559-4fdc-846e-77405838265a" />

* **Static analysis of b.exe - using monodis identifying port 5000 and string masking.**
  <img width="710" height="882" alt="image" src="https://github.com/user-attachments/assets/af801356-2279-49c0-aeb0-0be5895c0359" />
<img width="1485" height="283" alt="image" src="https://github.com/user-attachments/assets/30d3b1c1-5f3e-4fba-a7b7-bd39bd5382ab" />
<img width="638" height="906" alt="image" src="https://github.com/user-attachments/assets/fd4e0960-b549-45dd-a442-875d3a4487e9" />

<img width="494" height="188" alt="image" src="https://github.com/user-attachments/assets/51cfd4ec-3bfd-4ae7-9d8b-a126203cefcf" />
<img width="494" height="155" alt="image" src="https://github.com/user-attachments/assets/1da9c41e-1cd8-41a3-91c1-535953bcafe4" />

<img width="771" height="325" alt="image" src="https://github.com/user-attachments/assets/71d9d235-8e3b-4107-a5e7-53c9750f902c" />

<img width="840" height="130" alt="image" src="https://github.com/user-attachments/assets/b0cf86cb-fb99-48f2-8ce2-4477f0d94c6a" />

<img width="1102" height="766" alt="image" src="https://github.com/user-attachments/assets/b869b403-0ece-42f2-bf0b-6ea149fb5720" />

<img width="1001" height="180" alt="image" src="https://github.com/user-attachments/assets/7eaf1bcc-c7f0-4e3d-b38c-3a1058b33af7" />

