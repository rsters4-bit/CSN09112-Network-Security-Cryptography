# CSN09112-Network-Security-Cryptography-Coursework
**Name:** Steven Baruc

**Matriculation Number:** 40772308

---

<img width="2012" height="413" alt="image" src="https://github.com/user-attachments/assets/cc83fbbd-04b8-47f3-b700-00f53984ee2d" />


## Introduction-Overview 
This repository documents my coursework and lab progress for CSN09112 Network Security & Cryptography. it includes direct links to each completed labs, overviews of the exercises, key concepts learned, and reflections on the technical challenges encountered throughout the semester.

**Table of Contents**

* [Lab 1: Network Architecture](Lab_1_Network_Architecure.md)
* [Lab 2: Network Security](Lab_2_Network_Security.md)
* [Lab 3: AWS Architecture](Lab_3_AWS_Architecture.md)
* [Lab 4: Symmetric Key & Hashing](Lab_4_Symmetric_key_&_Hashing.md)
* [Lab 5: Public key and Key exchange](Lab_5_Public_key_and_Key_exchange.md)
* [Lab 6: Digital_Certificates](Lab_6_Digital_Certificates.md) still in progress
* [Lab 7: Network Forensics](Lab_7_Network_Forensics.md) still in progress
* [Lab 8: Splunk](Lab_8_Splunk.md)


---

## Coursework: Botnet Analysis with Intrusion Detection

### Progress Checklist
- [x] **Section 3:** Isolated Host-Only testbed (`192.168.50.0/24`), Snort 2.9.20 validated, `c.exe` verified on Kali
- [ ] **Section 4:** Baseline Wireshark capture (`pcaps/`), static analysis, and payload decoding (`analysis/`)
- [ ] **Section 5:** Custom Snort rules & alerts (`ids-snort/`), egress firewall blocking TCP 5000–5010 (`firewall/`)

### Testbed Setup
* **Network:** VMware Host-Only (`VMnet1`, `192.168.50.0/24`)
* **Windows 10 (Target / IDS):** `192.168.50.10` — Snort 2.9.20, Wireshark, `b.exe`
* **Kali Linux (C2 Controller):** `192.168.50.20` — Mono (`c.exe`), Snort, Wireshark, Python 3, `nc`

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
