#!/usr/bin/env python3
"""Gera termos-cyber.txt, o dicionario pro tradutor TWP. Rode de novo ao mudar a lista."""
import json, os
# ficam em ingles
MANTER = """
blue team, blue teams, blue teamer, red team, red teams, red teamer, purple team, grc, ciso, ceo, cto
soc, soc analyst, soc analysts, soc engineer, soc engineers, soc manager, soc level 1, soc level 2
threat intelligence analyst, threat intelligence analysts, threat analyst, digital forensics analyst, appsec engineer, security engineer, detection engineer, malware analyst, grc auditor, grc specialist, red team lead, blue team lead, devsecops
security analyst, security analysts, incident responder, incident responders, incident response
threat hunter, threat hunting, threat intelligence, pentester, pentesters, penetration tester, penetration testing
csirt, cirt, cert, mssp, mdr, dfir
siem, edr, xdr, soar, ids, ips, dlp, waf, firewall, firewalls, antivirus, honeypot, sandbox, playbook, playbooks, runbook
splunk, elastic, kibana, wireshark, snort, suricata, zeek, wazuh, sysmon, yara, sigma, virustotal, abuseipdb, nmap, hydra, gobuster
phishing, spear phishing, smishing, vishing, malware, ransomware, spyware, trojan, rootkit, keylogger, botnet, adware, worm
brute force, brute-force, credential stuffing, password spraying, exploit, exploits, payload, payloads, backdoor, backdoors
zero-day, zero day, ddos, dos, sql injection, xss, spoofing, sniffing, lateral movement, privilege escalation
authentication bypass, auth bypass, admin bypass, command and control, c2, reverse shell, shell
false positive, false positives, true positive, true positives, false negative, false negatives
ioc, iocs, ioa, ttp, ttps, cve, cves, cvss, mitre, mitre att&ck, cyber kill chain, kill chain, pci dss, hash, hashes
log, logs, endpoint, endpoints, host, hosts, login, logins, proxy, vpn, tor, dns, dhcp, http, https, ssh, ftp, smtp, rdp, smb, tcp, udp
root, sudo, script, scripts, token, tokens, ticket, tickets, dashboard, dashboards, tryhackme, attackbox, flag, flags
"""
# o tradutor erra: troca por este texto
TROCAR = {"room progress": "progresso da sala", "room": "sala", "rooms": "salas", "open alerts": "alertas abertos", "port scanning": "varredura de portas",
          "port scan": "varredura de portas", "shift handover": "passagem de turno", "streak": "sequência"}
d = {t.strip().lower(): "" for l in MANTER.strip().splitlines() for t in l.split(",") if t.strip()}
d.update(TROCAR)
aqui = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(aqui, "termos-cyber.txt"), "w", encoding="utf-8") as f:
    json.dump({"customDictionary": d}, f, ensure_ascii=False, indent=1)
print(len(d), "termos")
