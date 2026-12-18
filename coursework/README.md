## Coursework: Botnet Analysis with Intrusion Detection

**Author** Steven Baruc (40772308)

**Module:** CSN09112 - Network Security and Cryptography (Edinburgh Napier University)

**Submission Date** 18 December 2026

## Overview
For this coursework I analysed the provided botnet agent (**b.exe**) and controller (**c.exe**) inside a locked-down two-subnet VMware setup. I captured live traffic in Wireshark, disassembled the agent with **monodis**, cracked the encoded server reply in Python, and replayed commands manually with **nc**. From what I found, I wrote six custom Snort **2.9.20-WIN64** rules (**sid:1000001** to **1000006**) and added an outbound Windows Defender Firewall rule (**Block-Botnet-C2-5000-5010**) to actually block ports **5000-5010**.


### SHA-256 Hashes
| File | Size | SHA-256 |
| :--- | :--- | :--- |
| **b.exe** | 86,016 bytes | 67873102e0586ed8ec324f1845f438dac56806ccd9c5e0aed4642da0d7cf7c05 |
| **c.exe** | 749,568 bytes | 0fab880fc1c03d51e150e2e361ff25ced538a9424b61d45e0b3734db5cf68134 |
| **cw.zip** | 587,935 bytes | 6e6c56077cdc63cce814e802052f997cd4f1f4a3d2dee17f9c6c7b36d4d0725d |


### Progress Checklist
- [x] Section 3: Built the two-subnet VMware lab (**192.168.50.0/24** and **192.168.60.0/24**), turned on IPv4 forwarding, tested Snort **2.9.20-WIN64**, and checked **c.exe** runs on Kali.
- [x] Section 4: Saved the baseline capture ([**pcaps/**](./pcaps/)), traced port **5000-5010** probing, ran **monodis** and checked **System.IO** calls, decrypted the Vigenère payload (**TOULOUSE**), and replayed the protocol with **nc** ([**analysis/**](./analysis/)).
- [x] Section 5: Wrote six Snort rules (**sid:1000001** to **1000006**), ran live and benign tests ([**ids-snort/**](./ids-snort/)), and blocked TCP **5000-5010** with Windows Firewall plus logging ([**firewall/**](./firewall/)).


### Testbed Setup
- Two isolated VMware subnets: internal Host-Only (**VMnet1**, **192.168.50.0/24**) and an External C2 LAN segment (**192.168.60.0/24**).
- Windows 10 target and Snort host: **Ethernet0** on **192.168.50.10/24** (gateway **192.168.50.20**), running Snort **2.9.20-WIN64 GRE (Build 82)** on interface **4**, Wireshark, Windows Defender Firewall (**Block-Botnet-C2-5000-5010**), and **b.exe** (**c.exe** is also in **C:\cw\\**).
- Kali Linux gateway and controller: **eth0** on **192.168.50.20/24** (**VMnet1**) and **eth1** on **192.168.60.20/24** (External C2 LAN segment) with **net.ipv4.ip_forward=1**. Tools: Mono (**c.exe**), **monodis**, Wireshark / **tshark**, Python 3, **nc**.


## Main Findings
- Running **b.exe** starts probing outbound TCP from port **5000** (**IL_0018: ldc.i4 5000**) and completes a three-way handshake with **c.exe** on port **5001** (**baseline_40772308.pcapng**, **tcp.stream eq 6**, 223 bytes, 7 turns).
- My student ID **40772308** is XORed with **289624359** (**IL_006e** to **IL_007a**) to give Botnet ID **321745907**. The command strings do not show up cleanly in plain text because they are loaded at runtime via renamed helper methods inside class **'┌'**.
- Checking **b_disasm.il** for host activity turned up **System.IO** calls alongside socket readers/writers, including **Path::GetTempFileName**, **FileSystemInfo::set_Attributes**, and two file-overwrite blocks (**File::Exists**, **File::SetAttributes**, **File::Delete**, **StreamWriter**, then **File::SetAttributes** again inside **IOException** handlers). Grepping the disassembly gave no direct matches for **Registry**, **Diagnostics.Process**, or **Start(**.
- The protocol uses four CRLF-ended (**\r\n**) commands: **integration**, **hinting**, **connecting**, and **bye**. Server replies change between sessions (**to** vs **in**, **amazon.com** vs **google.com**, 168-char vs 203-char uppercase ciphertext). Index of Coincidence peaked at key length **8** (**0.0762**), and Vigenère decryption with key **TOULOUSE** gave the AES/Rijndael plaintext.
- Six Snort rules (**sid:1000001** to **1000006**) produced 15 live alerts (**1000001** x7, **1000002** x3, **1000003** x1, **1000004** x2, **1000005** x1, **1000006** x1). Running **ping -n 4** and sending a non-C2 CRLF payload (**hello**) to port **5001** produced 0 new alerts.
- Adding Windows Defender Firewall rule **Block-Botnet-C2-5000-5010** (outbound, block, TCP **5000-5010**, all profiles on) left **ping -n 2** working with 0% loss, stopped **b.exe** (**Giving up!**), and logged **DROP TCP** entries in **pfirewall.log** at **13:11:19** on ports **5000** (source port **51209**) and **5001** (source port **51210**).

## Key elements of learning
- Keeping the target and controller on two separate private VMware subnets with Linux IPv4 forwarding made the traffic much cleaner to route and capture without risking external access.
- Running Wireshark on its own only showed what happened during one run. Dumping the IL with **monodis** filled in the gaps, like the hardcoded starting port **5000**, the XOR calculation, masked strings, and the **System.IO** file calls.
- Using IoC to spot the key length (**L = 8**) and testing the protocol by hand with **nc** showed me not to assume server responses stay the same across sessions, or that Linux **\n** endings match what a .NET server expects.
- Writing the Snort rules forced me to lock them down with **$HOME_NET**/**$EXTERNAL_NET**, port range **5000:5010**, **flow:established**, **\r\n** terminators, **depth** limits, and a regex (**/^[A-Z]{100,}/** with **dsize:>100**) instead of matching loose words that could fire on normal traffic.
- Seeing **b.exe** still connect while Snort was alerting made the difference between passive detection and active blocking click. Pairing Snort with an outbound firewall rule and drop logging gave me a proper layered test.

## Key difficulties
- Interactive **nc** in Linux sent **\n** line endings and **c.exe** gave no reply. Piping commands through **printf** with **\r\n** fixed it and reproduced the full four-command exchange.
- Server replies kept changing between runs, including different acknowledgements, ciphertexts (**168** vs **203** chars), and domains (**amazon.com** vs **google.com**). Instead of hardcoding reply text in Snort, I matched the fixed client commands plus a length/uppercase regex (**sid:1000006**) for the encoded reply.
- Command keywords were masked by renamed helper methods, and **~/cw/b_disasm.il** was not where I expected it when I went to check host activity. I found older dumps on **~/Desktop/** and re-ran **monodis** to generate a fresh copy in **~/cw/b_disasm.il**.
- On Snort, **mkdir C:\Snort\log** said the folder already existed, I ran with **-k none** on interface **4** to avoid checksum drops from virtual NIC offloading, and **-q** hid the summary stats on exit so **Ctrl + C** only printed "*** Caught Int-Signal". I checked the benign test visually side-by-side instead and confirmed nothing fired after **11:02:40.758266**.
- My first **b.exe** run did not show **sid:1000002** or **sid:1000004** in the capture window, so I sent quick CRLF PowerShell tests on port **5001** to trigger all 6 rules live. Also, **sid:1000001** fired 4 times on closed-port **5000** retries and again on single replay port **57899** (inside the 10s **detection_filter** window), and Snort 2.9 printed **attempted-recon** as **Attempted Information Leak**. I noted both as limitations to tune later.
- Because Snort only logs traffic, **b.exe** could still talk to Kali while alerts were firing. Adding **Block-Botnet-C2-5000-5010** in Windows Defender Firewall with dropped-connection logging confirmed **ping** worked while **b.exe** failed.
- Coursework folders started out mixed in with my labs at the root, and my Notepad screenshot cut off the right side of **local.rules**. I moved everything coursework-related under **coursework/**, linked the subfolder markdown files here, and pasted the full rules as plain text in the report.
  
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

