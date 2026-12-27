<h1 align="center">Scott Renny</h1>

<p align="center"><strong>Cybersecurity GRC &amp; Technology Risk · Cloud Security · Infrastructure Engineering · Automation</strong></p>

<p align="center">Applying governance, risk management and security assurance to hands-on infrastructure, cloud and automation projects, with documented decisions, validation and lessons learned.</p>

<p align="center">
  <a href="https://scott-renny.github.io/"><img src="https://scott-renny.github.io/assets/darkstar/f46f3ed4dfae1a800ed3.png" width="720" alt="DARKSTAR portfolio artwork"></a>
</p>

<p align="center">
  <a href="https://scott-renny.github.io/certifications/"><img alt="CompTIA Security+" src="https://img.shields.io/badge/CompTIA-Security%2B-EA1D2C?style=flat-square"></a>
  <a href="https://scott-renny.github.io/certifications/"><img alt="AWS Certified AI Practitioner" src="https://img.shields.io/badge/AWS-Certified%20AI%20Practitioner-FF9900?style=flat-square&logo=amazonwebservices&logoColor=white"></a>
  <a href="https://scott-renny.github.io/certifications/"><img alt="AWS Certified Cloud Practitioner" src="https://img.shields.io/badge/AWS-Certified%20Cloud%20Practitioner-FF9900?style=flat-square"></a>
  <a href="https://github.com/scott-renny/darkstar-labs"><img alt="DARKSTAR-LABS" src="https://img.shields.io/badge/DARKSTAR-LABS-F0AD4E?style=flat-square"></a>
  <a href="https://scott-renny.github.io/governance/"><img alt="GRC and Technology Risk" src="https://img.shields.io/badge/Focus-GRC%20%26%20Technology%20Risk-0078D4?style=flat-square"></a>
  <a href="https://www.linkedin.com/in/scottrenny"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin&logoColor=white"></a>
</p>

<p align="center">
  <a href="https://scott-renny.github.io/"><strong>Portfolio</strong></a> ·
  <a href="https://scott-renny.github.io/dashboard/"><strong>Engineering Dashboard</strong></a> ·
  <a href="https://scott-renny.github.io/governance/"><strong>Governance</strong></a> ·
  <a href="https://scott-renny.github.io/journal/"><strong>Engineering Journal</strong></a> ·
  <a href="https://scott-renny.github.io/resume/"><strong>Résumé</strong></a> ·
  <a href="https://www.linkedin.com/in/scottrenny"><strong>LinkedIn</strong></a>
</p>

## About me

My background in operations at Amazon shapes how I approach risk, process improvement, accountability and troubleshooting. My career focus is cybersecurity governance, risk and compliance (GRC) and technology risk, with cloud security and infrastructure engineering as technical differentiators.

Through DARKSTAR SYSTEMS, I apply governance to practical engineering decisions: assessing risk, mapping controls, documenting changes, reviewing evidence and planning recovery. I also build and maintain Linux and Windows infrastructure, develop automation and test security controls. I distinguish documented plans from verified outcomes; formal compliance is not claimed.

**Certifications:** CompTIA Security+ · AWS Certified AI Practitioner · AWS Certified Cloud Practitioner.

I completed Correlation One’s Information Security Analyst program with honors and am continuing my IT, networking and Azure AI training. [Credentials and education](https://scott-renny.github.io/certifications/)

---

## DARKSTAR SYSTEMS — governance and engineering program

[DARKSTAR-LABS](https://github.com/scott-renny/darkstar-labs) is my centralized engineering curriculum and lab evidence index; implementations and operational engineering records live in their owning system repositories. Its public [portfolio](https://scott-renny.github.io/) presents the work and journal. DARKSTAR SYSTEMS is the underlying infrastructure; DARKSTAR-GRC governs architecture decisions, security risks, change records and disaster recovery.

| Current initiative | Progress |
|---|---|
| [DARKSTAR-GRC methodology](https://scott-renny.github.io/governance/) | Active governance work: asset inventory, risk assessment, NIST CSF 2.0 and CIS Controls v8.1 IG1 control mapping, change assurance, evidence review and disaster recovery planning. Documentation baseline established; operational assurance, backup implementation and restoration validation remain open. |
| [DARKSTAR-MAIN-01](https://github.com/scott-renny/darkstar-main-01) | Linux Mint workstation; encrypted storage, restricted SSH, virtualization and scoped Wazuh telemetry verified. December 21 Wazuh 5 and native ClamAV telemetry verified; December 19 SSH recovery, controlled reboot and scoped engineering-tool commissioning passed (Terraform, Ansible, PowerShell, Conftest, local Ollama inference); December 27 [passive IDS acceptance](https://github.com/scott-renny/darkstar-main-01/blob/main/docs/operations/suricata-ids-acceptance-2026-12-27.md): Suricata 8.0.9, 53,821 restored rules, three exact local/central detections with attribution, zero negative alerts; maintenance/startup enabled. Actual reboot, first unattended run, IPS and extended hardening remain open. |
| [DARKSTAR-CLOUDS](https://github.com/scott-renny/darkstar-clouds) | Local AWS, Azure, GCP and OCI emulators commissioned; restricted laptop access and storage persistence verified. |
| [DARKSTAR-LT-01](https://github.com/scott-renny/darkstar-lt-01) | Windows endpoint engineering; December 18 scoped tooling and Docker verified; December 21 Wazuh 5 and Defender detection/remediation and Controlled Folder Access events verified centrally. Read-only audit script validated in standard and elevated sessions; formal recovery acceptance pending. LT-01 succeeds historical Hermes; all 212 migrated files matched the original pinned source. Fresh isolated Windows CI: [382 passed](https://github.com/scott-renny/darkstar-lt-01/actions/runs/50336524218), 0 failed/skipped; no live endpoint changes. |
| [DARKSTAR-LT-01 and Atlas v1](https://scott-renny.github.io/journal/maintaining-darkstar-laptop-and-atlas.html) | Windows laptop and Ubuntu server maintenance, package upgrades and service validation. |
| [Atlas v1](https://github.com/scott-renny/project-atlas/blob/main/docs/evidence/atlas-v1-monitoring-firewall-2026-12-20.md) | Operational production server; December 19 wired/storage recovery followed by December 20 monitoring and transactional firewall remediation, documented detection tests and targeted rollback. Wazuh 5 scoped technical acceptance passed across three systems; subsequent [production maintenance](https://github.com/scott-renny/project-atlas/blob/main/docs/evidence/atlas-v1-production-maintenance-2026-12-22.md) verified 19 containers, 15 protected services, controlled reboot and zero failed units. December 24 [interim capacity optimization](https://github.com/scott-renny/project-atlas/blob/main/docs/evidence/atlas-v1-storage-optimization-2026-12-24.md) recorded 1,042.916 GiB comparable net logical reduction, 63% external volume utilization and zero failed units. December 26 [Suricata 8 IDS acceptance](https://github.com/scott-renny/project-atlas/blob/main/docs/evidence/atlas-v1-suricata8-2026-12-26.md) verified 93.28% observed telemetry reduction, controlled detections and scoped maintenance recovery. Independent recovery, wider IDS/IPS assurance, final capacity validation and successor acceptance remain open. |
| DARKSTAR-HOST-01 | Planned Ubuntu Server 26.04.1 LTS bare-metal host for all shared homelab services and the centralized SOC/security. Not deployed. |
| DARKSTAR-AUTO-01 | Planned dedicated Debian 13 minimal bare-metal orchestration host with Kestra Core OSS. Private repository foundation exists; runtime deployment pending. |
| [DARKSTAR-MEDIA](https://github.com/scott-renny/darkstar-media) | Household media infrastructure and custom viewing application in development. |
| [DARKSTAR-NOSTROMO](https://github.com/scott-renny/darkstar-nostromo) | Successor to NET-WATCH; modernization and redeployment planned. |
| [DARKSTAR-ARES](https://github.com/scott-renny/darkstar-ares) | Planned isolated two-host Proxmox security lab; deployment deferred until training and Network+ are complete. |

The original [Cyber Operations Center Engineering Program](https://github.com/scott-renny/cyber-operations-center-engineering-program) is retired as an active program. Its validated identity lab, monitoring, infrastructure and recovery records remain available.

## Recent engineering journal

- [MAIN-01: Proving Passive IDS Detection End to End](https://scott-renny.github.io/journal/main-01-passive-ids-production-acceptance.html) — controlled local/central detection, rotation, recoverable update staging and explicit lifecycle limits.
- [Atlas v1: Cutting IDS Telemetry Without Losing Detection](https://scott-renny.github.io/journal/atlas-suricata8-production-acceptance.html) — observed 93.28% central telemetry reduction, controlled detection and scoped maintenance recovery; independent restore and IPS remain open.

- [Modernizing Production Infrastructure Without Replacing It: A DARKSTAR SYSTEMS Case Study](https://scott-renny.github.io/journal/atlas-production-maintenance.html) — controlled maintenance, targeted updates, evidence-based legacy retirement and scoped reboot acceptance; independent recovery remains open.

- [Moving DARKSTAR to Wazuh 5 Without Losing Operational Visibility](https://scott-renny.github.io/journal/wazuh5-production-acceptance.html) — three-system SIEM rebuild, end-to-end sensor and antivirus validation, retention reconciliation and governed legacy retirement.

- [Atlas v1: Restoring Monitoring Integrity Without Changing Access Policy](https://scott-renny.github.io/journal/atlas-monitoring-and-firewall-maintenance.html) — monitoring integrity, scoped detection testing, rollback validation and production lifecycle governance.

- [Atlas v1: A Network Upgrade Turned Into a Storage Recovery](https://scott-renny.github.io/journal/atlas-wired-network-and-storage-recovery.html) — rollback-protected networking, offline ext4 recovery, hardlink-aware cleanup and passive IDS restoration.

- [Maintaining DARKSTAR-LT-01 and Validating Security Telemetry](https://scott-renny.github.io/journal/validating-darkstar-lt-01-monitoring.html) — scoped endpoint maintenance and verified private-overlay alert delivery.
- [Planning for Disaster Recovery Before Investing in Backup Infrastructure](https://scott-renny.github.io/journal/planning-disaster-recovery-before-backups.html) — recovery objectives, risk, cost constraints and design decisions before implementation.
- [Building a Multi-Cloud Lab Without Running Up a Cloud Bill](https://scott-renny.github.io/journal/building-a-local-multi-cloud-lab.html) — local cloud services, access restrictions and persistence testing.
- [DARKSTAR-MAIN-01: Restoring Remote Access and Validating SOC Telemetry](https://scott-renny.github.io/journal/commissioning-darkstar-main-01-monitoring.html) — Linux maintenance, service recovery, SOC telemetry and risk-based hardening planning.
- [DARKSTAR-MAIN-01: Beyond the Build](https://scott-renny.github.io/journal/darkstar-main-01-beyond-the-build.html) — SSH access and denial tests, disk passphrase verification and remaining commissioning work.
- [Maintaining DARKSTAR-LT-01 and Atlas v1](https://scott-renny.github.io/journal/maintaining-darkstar-laptop-and-atlas.html) — updates, troubleshooting and service verification.
- [Beyond the Connection](https://scott-renny.github.io/journal/beyond-the-connection.html) — recruitment verification and investigative closure.

[Read the full engineering journal](https://scott-renny.github.io/journal/)

---

## Featured projects and repositories

| Project or repository | What it demonstrates | Core technologies |
|---|---|---|
| [OSINT Investigations — public case study](https://scott-renny.github.io/journal/beyond-the-connection.html) | Real-world recruitment verification, behavioural analysis and risk assessment; case closed, fraud unconfirmed | OSINT · Evidence handling · Zero Trust |
| [AI Job Search Automation Platform](https://github.com/scott-renny/ai-job-search-automation-platform) | Job screening, application drafting from verified information, submission checks, and human review for uncertain cases | Python · Claude/Groq · Playwright · systemd |
| [DARKSTAR-USB-01 Technician Toolkit](https://github.com/scott-renny/darkstar-usb-01) | Project-authored Windows diagnostics, guided sessions, safe report cleanup, complete offline playbook and verified rollback; physical acceptance continues | PowerShell · Windows · Ventoy · UCU |
| [DARKSTAR-USB-02 DFIR Toolkit](https://github.com/scott-renny/darkstar-usb-02) | Guided acquired-evidence playbooks, case logging/handoff, harmless practice and controlled generated-log retention; 128 local tests and latest update read-back verified, runtime acceptance scoped | Python · PowerShell · DFIR · Evidence handling |
| [NET-WATCH](https://github.com/scott-renny/netwatch) | Historical device discovery and profile-based DNS access schedules; superseded by DARKSTAR-NOSTROMO | Python · Flask · Pi-hole · Nmap · Wazuh |
| [Project Hermes](https://github.com/scott-renny/project-hermes) | Historical v1.0.1 release — repeatable Windows provisioning, validation, backup, restoration, and maintenance; 381 tests passed at that historical checkpoint. Standalone initiative retired December 18; [LT-01](https://github.com/scott-renny/darkstar-lt-01) is the framework successor. The 212-file source migration is verified; [separate successor CI](https://github.com/scott-renny/darkstar-lt-01/actions/runs/50336524218) passed 382 tests. Historical release evidence remains separate. | PowerShell · Pester · Windows Security |
| [DARKSTAR-CLOUDS](https://github.com/scott-renny/darkstar-clouds) | AWS serverless help desk and local multi-cloud emulator validation | AWS · Azure · GCP · OCI · Floci |
| [DARKSTAR-MEDIA](https://github.com/scott-renny/darkstar-media) | Household media infrastructure; custom movie, series and TV viewing application in development | Linux · Docker Compose · Jellyfin · REST APIs |
| [DARKSTAR-MAIN-01](https://github.com/scott-renny/darkstar-main-01) | DARKSTAR-MAIN-01 runs Linux Mint with disk encryption, Wazuh monitoring, IaC/automation tooling, policy-as-code and local AI; formal acceptance remains open | Linux Mint · Cinnamon · AppArmor · UFW |
| [DARKSTAR-ARES](https://github.com/scott-renny/darkstar-ares) | Planned two-host isolated Proxmox cyber range; deployment deferred until training and Network+ are complete | Virtualization · Kali · Active Directory · Wazuh |
| [Project Daedalus](https://github.com/scott-renny/project-daedalus) | Historical n8n automation and intelligence workflows. Project and platform retired as active choices December 18; physical shutdown unverified. AUTO-01/Kestra Core OSS is the planned successor. | n8n · APIs · JSON · Automation |
| [Security+ Trainer](https://github.com/scott-renny/secplus-trainer) | Browser-based study tools, exercises, and mock examinations | HTML · CSS · JavaScript · Security+ |

## Portfolio snapshot

Evidence includes historical validated exercises and current engineering work; it is not a live service inventory or a claim of current control effectiveness.

| Area | Current evidence |
|---|---|
| GRC and technology risk | [Governance methodology](https://scott-renny.github.io/governance/), NIST CSF 2.0 and CIS Controls, risk assessments, control mapping, change records, evidence handling and disaster recovery planning; formal assurance remains in progress |
| Cloud engineering | Local AWS, Azure, GCP and OCI storage validation; Cognito-authenticated serverless ticket intake, scoped workload permissions, DynamoDB persistence, SNS email, EC2 IMDSv2 and teardown validation |
| Security operations | Wazuh endpoint monitoring, alert analysis, Sysmon telemetry, MITRE ATT&CK context, malware remediation |
| Identity security | Windows Server 2025 AD DS/DNS, OU/group design, AGDLP-style privilege assignment, separate daily/admin/Tier-0 identities, Protected Users, gMSA and advanced audit policy |
| Infrastructure security | Hardened Ubuntu Server, Windows endpoint baselines, Docker segmentation, private HTTPS administration |
| Network security | Tailscale/private access (NetBird migration planned), historical Pi-hole DNS policy, UFW, device discovery and access-control design |
| Observability | Zeek, Prometheus, Grafana, Graylog, centralized Windows and Linux telemetry |
| Recovery engineering | Historical rsync and Restic backup workflows, encrypted retention, integrity checks and a Nextcloud database restore test; current disaster recovery design is documented, implementation and restoration acceptance remain open |
| Automation | Python, PowerShell, Bash, systemd, scheduled jobs, REST APIs, GitHub workflows |
| AI-assisted automation | Eligibility filters, drafts from verified applicant information, and human review for uncertain submissions |

## GitHub activity

*Public GitHub contribution calendar. The chart shows the last successful data date and is refreshed daily on a dedicated generated-data branch.*

[![GitHub contribution chart — last verified snapshot date shown in chart](https://raw.githubusercontent.com/scott-renny/scott-renny/refs/heads/generated/activity-chart/assets/darkstar-activity.svg)](https://github.com/scott-renny?tab=overview)

### More projects and lab notes

- **Infrastructure:** [Project Atlas](https://github.com/scott-renny/project-atlas), [Pi-hole DNS Infrastructure](https://github.com/scott-renny/pihole-dns-infrastructure), [Home Lab Network Security](https://github.com/scott-renny/home-lab-network-security), [Backup Lab](https://github.com/scott-renny/backup-lab)
- **Historical program:** [Cyber Operations Center](https://github.com/scott-renny/cyber-operations-center-engineering-program) — preserved security operations and identity engineering evidence.
- **Security labs:** [DARKSTAR-ARES](https://github.com/scott-renny/darkstar-ares), [Project Apollo](https://github.com/scott-renny/project-apollo), [HomeSOC](https://github.com/scott-renny/homesoc), [Security+ Trainer](https://github.com/scott-renny/secplus-trainer)
- **Historical automation and earlier work:** [Project Daedalus](https://github.com/scott-renny/project-daedalus), [Legacy Project Archive](https://github.com/scott-renny/legacy-project-archive)

[Browse all repositories](https://github.com/scott-renny?tab=repositories)

## Current learning direction

My primary career direction is cybersecurity GRC and technology risk, supported by cloud security and infrastructure engineering. I plan to deepen my knowledge of ISO 27001 implementation, ISC2 CGRC, AWS Solutions Architect – Associate and AWS Security – Specialty while completing my existing IT, networking and Azure AI training. I am working toward GRC engineering, continuous compliance and security automation; these are learning goals, not earned credentials or implemented capabilities.

[Engineering workstreams](https://github.com/scott-renny/darkstar-labs/blob/main/docs/engineering-workstreams.md) organize the centralized curriculum for practical infrastructure, security and multi-cloud learning. Terraform and certification-aligned exercises are planned; existing verified evidence above is unchanged.

Planned learning integration: [AI-assisted security operations](https://github.com/scott-renny/darkstar-labs/blob/main/docs/ai-assisted-soc.md) combines synthetic alert triage, deterministic automation, local model evaluation and human approval under existing lab IDs. No implementation or live SOC capability claimed.

Current priorities: [LT-01 endpoint assurance](https://github.com/scott-renny/darkstar-lt-01/blob/main/docs/baseline.md), workstation commissioning and recovery planning. [AUTO-01 platform assessment](https://github.com/scott-renny/darkstar-labs/blob/main/docs/automation-platform.md) documents planned Kestra orchestration; deployment and runtime acceptance are pending. HOST-01 and its proposed AI-assisted SOC are also planned, not deployed. The SOC plan includes advisory reporting to BISHOP, which is in owner-led development; no deployed interface is assumed.
