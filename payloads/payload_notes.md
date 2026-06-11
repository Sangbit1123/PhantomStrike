Payload Creation & Delivery

Payload Details
- Type: windows/meterpreter/reverse_https
- LHOST: 192.168.0.113
- LPORT: 8080
- Format: .exe
- Disguised as: SecurityPatch.exe
- Screenshot: payload_creation.png

Delivery Method
- Hosted on Apache web server
- Delivered via phishing page fake notification download button as mentioned in documentation of BeEF
- Pretext: Fake Security Patch Download

AV Interaction
- Windows Defender Real Time Protection 
  blocked initial execution
- RTP disabled simulating misconfigured endpoint
- MITRE T1562.001 — Impair Defenses
- Screenshot: defender_blocked.png

Session Details
- Session Type: Meterpreter HTTPS
- Target: 192.168.0.106
- Result: Successful shell obtained

Target Details (from sysinfo)
- Computer        : DESKTOP-PE0CIA9
- OS              : Windows 10 (10.0 Build 19045).
- Architecture    : x64
- System Language : en_US
- Domain          : WORKGROUP
- Logged On Users : 2
- Meterpreter     : x86/windows
- Screenshot: meterpreter_session_op
