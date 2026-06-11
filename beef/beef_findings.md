BeEF Attack Findings

Lab Setup
- Attacker: Kali Linux (192.168.0.113)
- Victim: Windows 10 (192.168.0.106)
- Hook Delivery: Phishing page mimicking Windows Defender alert
- Hook URL: http://192.168.0.113:3000/hook.js

Attack 1 — Alert Box
- Module: Browser - Hooked Domain - Alert Dialog
- Result: Arbitrary JavaScript alert displayed on victim browser
- Severity: Low
- MITRE: T1059.007 (JavaScript execution)
- Screenshot: alert_box.png
- Notes: Confirms JavaScript execution in victim browser

Attack 2 — Credential Theft via Pretty Theft
- Module: Social Engineering - Pretty Theft
- Result: Victim entered credentials into fake Facebook login popup
- Captured:data: answer=helpme@gmail.com:hello
- Severity: Critical
- MITRE: T1056.003 (Web Portal Capture)
- Screenshot: prettytheft.png, credentials_captured.png
- Notes: Victim deceived into entering credentials via 
         fake Facebook login overlay

Attack 3 — Fake Notification Bar
- Module: Social Engineering - Fake Notification Bar
- Result: Victim browser showed fake plugin update bar
         with link to malicious download
- Severity: High
- MITRE: T1204.002 (Malicious File — User Execution)
- Screenshot: fake_notifbar.png
- Notes: Notification bar pretext used to deliver 
         payload in next phase (patch.exe)