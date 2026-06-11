Reconnaissance Notes

Target
- IP: 192.168.0.106
- MAC: 34:5A:60:B6:32:A2
- OS: Windows 10 (confirmed)

Open Ports
- 5357/tcp → Microsoft HTTPAPI 2.0 (SSDP/UPnP)
- 999 ports filtered by firewall

Notes
- Target did not appear in network sweep due to ICMP filtering
- Multiple quick scans,ping scans and intense scans were unable
- Target ip shows up in ARP table
- Confirmed alive via direct ping
- Minimal attack surface due to active firewall
- Chose to scan target directly and output is documented
- Therefore Client side attack chosen as primary method