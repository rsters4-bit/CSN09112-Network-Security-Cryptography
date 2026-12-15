# CSN09112 Botnet Analysis with Intrusion Detection Coursework

## Progress Checklist

- [x] **Section 3:** Isolated Host-Only testbed ('192.168.50.0/24'), Snort 2.9.20 validated, 'c.exe' verified on kali
- [ ] **Section 4:** Baseline Wireshark capture ('pcaps/'), static analysis, and payload decoding ('analysis/')
- [ ]  **Section 5:** Custom Snort rules & alerts ('ids-snort/'), egress firewall blocking TCP 5000-5010 ('firewall/')

## Testbed Setup (Completed)
* **Network:** VMware Host-Only ('VMnet1', '192.168.50.0/24')
*  **Windows 10 (Target / IDS):** '192.168.50.10' - Snort 2.9.20, Wireshark, 'b.exe'
*  **Kali Linux (C2 Controller):** '192.168.50.20' - Mono ('c.exe'), Snort, Wireshark, Python 3, 'nc'
