# Category: Security & Compliance

Secrets scanning, vulnerability scanning and defensive tooling. Offensive tools are for authorised testing only.

- Entries: 24 | Featured: 4
- Related topics (cross-category, read these too when they match): [`evals-and-security`](../topics/evals-and-security.md), [`website-polish-ui-ux-and-motion`](../topics/website-polish-ui-ux-and-motion.md)
- Router: [ROUTER.md](../ROUTER.md)

## How to use this file (do not skip)

1. Write down the task as 2-6 needs (for example: caption, animate, render, add sound).
2. Read EVERY group heading below and the full list under each group that could touch a need. Do not stop at the first match; popular tools are not always the best fit.
3. Shortlist 1-3 candidates per need. Prefer entries marked featured in the shortlist, then compare licence, kind, maintenance and fit.
4. Answer with a TOOL PLAN table: need | chosen tool (url) | why it fits | how to use it in this workflow | fallback.
5. Add a line `Considered and rejected:` naming relevant tools you did not pick and why. This proves you read the list.
6. If a need is not covered here, say so and check the related files linked at the top before searching elsewhere.
7. Links are not installed tools. Check licence, security and cost upstream and ask the user before installing, paying or running third-party code.

## Shortlist: featured picks (read first)

- **gitleaks** (security-tool, MIT) Scans git repos and files for leaked secrets such as API keys, usable in pre-commit hooks and CI. _Use when:_ scanning repos for leaked keys before you push. <https://github.com/gitleaks/gitleaks> `id:gitleaks-gitleaks`
- **semgrep** (security-tool, LGPL-2.1) Lightweight static analysis for many languages. Find bug variants with patterns that look like source code. _Use when:_ you need fast code scanning with custom rules. <https://github.com/semgrep/semgrep> `id:semgrep-semgrep`
- **trivy** (security-tool, Apache-2.0) Find vulnerabilities, misconfigurations, secrets, SBOM in containers, Kubernetes, code repositories, clouds and more _Use when:_ scanning containers, dependencies and infrastructure code for vulnerabilities. <https://github.com/aquasecurity/trivy> `id:aquasecurity-trivy`
- **trufflehog** (security-tool, AGPL-3.0) Finds, verifies and analyzes leaked credentials across git history, files and cloud sources. _Use when:_ finding and verifying leaked credentials in code and history. <https://github.com/trufflesecurity/trufflehog> `id:trufflesecurity-trufflehog`

## Full list by group (every entry in this category)

### Agent skills and collections (2)

- **Claude Red** (agent-skill, MIT) claude-red is a curated library of offensive security skills designed for the Claude skills system. Each skill is a structured SKILL.md file that primes Claude with expert-level methodology for a specific attack surface — from SQLi to shellcode, EDR evasion to exploit development. _Use when:_ Security research and authorized red-team assessment only; do not use against systems without permission. <https://github.com/SnailSploit/Claude-Red> `id:github-snailsploit-claude-red`
- **security-audit (Cloudflare)** (agent-skill) Cloudflare's coding-agent skill that runs a six-phase security audit with isolated agents: recon, coverage-led hunting, candidate validation, structured findings, independent verification and reporting. It seeded their vulnerability-discovery harness. _Use when:_ you want an agent to audit a codebase for vulnerabilities with validated, structured findings. <https://github.com/cloudflare/security-audit-skill> `id:cloudflare-security-audit-skill`

### Frameworks, libraries and SDKs (1)

- **jest-axe** (library, MIT) Custom Jest matcher for aXe for testing accessibility ♿️🃏 _Use when:_ you want axe accessibility assertions inside Jest tests. <https://github.com/NickColley/jest-axe> `id:nickcolley-jest-axe`

### Apps, platforms, APIs and websites (10)

- **Comp AI** (platform, AGPL-3.0) Open-source compliance automation platform aimed at helping organizations prepare and manage compliance workflows, similar in category to Vanta or Drata. _Use when:_ Research compliance workflow automation and audit evidence management; verify scope and enterprise requirements. <https://github.com/trycompai/comp> `id:trycompai-comp`
- **Infisical** (platform) Open-source-oriented secrets management platform for secrets, credentials, certificates, identity and agent access; inspect current license and edition restrictions. _Use when:_ Centralize sensitive application secrets and access policies across projects and environments. <https://github.com/Infisical/infisical> `id:infisical-infisical`
- **Kali Linux** (website) Official site for the Kali Linux distribution for penetration testing and digital forensics, with docs, metapackages and official Docker images. _Use when:_ you need the standard toolbox image or its documentation for authorised security work. <https://www.kali.org/> `id:kali-linux`
- **motion** (app, GPL-2.0) Motion, a software motion detector _Use when:_ you want a software motion detector for camera feeds. <https://github.com/sackmotion/motion> `id:sackmotion-motion`
- **motioneye** (app, GPL-3.0) A web frontend for the motion daemon. _Use when:_ you want a web front end to manage and view cameras running the motion daemon. <https://github.com/motioneye-project/motioneye> `id:motioneye-project-motioneye`
- **pa11y** (utility, LGPL-3.0) Pa11y is your automated accessibility testing pal _Use when:_ you want an automated accessibility test from the command line; automated tools catch only part of WCAG issues. <https://github.com/pa11y/pa11y> `id:pa11y-pa11y`
- **pa11y-ci** (utility, LGPL-3.0) Pa11y CI is a CI-centric accessibility test runner, built using Pa11y _Use when:_ you want accessibility checks to run in CI over a list of URLs. <https://github.com/pa11y/pa11y-ci> `id:pa11y-pa11y-ci`
- **pa11y-dashboard** (app, GPL-3.0) Pa11y Dashboard is a web interface which helps you monitor the accessibility of your websites _Use when:_ you want a dashboard that monitors the accessibility of your pages over time. <https://github.com/pa11y/pa11y-dashboard> `id:pa11y-pa11y-dashboard`
- **Vaultwarden** (platform, AGPL-3.0) Unofficial Bitwarden-compatible self-hosted password-manager server, implemented in Rust. _Use when:_ Host password vault synchronization for personal or team credentials; review security, update and backup requirements. <https://github.com/dani-garcia/vaultwarden> `id:dani-garcia-vaultwarden`
- **Wazuh** (platform) Open-source XDR and SIEM platform for threat detection, log analysis, file integrity and incident response. _Use when:_ you need self-hosted security monitoring and alerting. <https://github.com/wazuh/wazuh> `id:wazuh-wazuh`

### Learning, examples and other (11)

- **gitleaks** (security-tool, MIT) Scans git repos and files for leaked secrets such as API keys, usable in pre-commit hooks and CI. _Use when:_ scanning repos for leaked keys before you push. <https://github.com/gitleaks/gitleaks> `id:gitleaks-gitleaks`
- **semgrep** (security-tool, LGPL-2.1) Lightweight static analysis for many languages. Find bug variants with patterns that look like source code. _Use when:_ you need fast code scanning with custom rules. <https://github.com/semgrep/semgrep> `id:semgrep-semgrep`
- **trivy** (security-tool, Apache-2.0) Find vulnerabilities, misconfigurations, secrets, SBOM in containers, Kubernetes, code repositories, clouds and more _Use when:_ scanning containers, dependencies and infrastructure code for vulnerabilities. <https://github.com/aquasecurity/trivy> `id:aquasecurity-trivy`
- **trufflehog** (security-tool, AGPL-3.0) Finds, verifies and analyzes leaked credentials across git history, files and cloud sources. _Use when:_ finding and verifying leaked credentials in code and history. <https://github.com/trufflesecurity/trufflehog> `id:trufflesecurity-trufflehog`
- **BloodHound** (security-tool) Maps and analyses Active Directory relationships to reveal attack paths, used by both red and blue teams. _Use when:_ Use in authorised assessments to find and fix privilege-escalation paths in Active Directory. <https://github.com/SpecterOps/BloodHound> `id:specterops-bloodhound`
- **EyeWitness** (security-tool) Takes screenshots of websites, collects server header info and identifies default credentials where known, now powered by headless Chromium on Windows, Linux and macOS. _Use when:_ Use in authorised assessments to screenshot many web hosts quickly and triage them visually. <https://github.com/RedSiege/EyeWitness> `id:redsiege-eyewitness`
- **Metasploit Framework** (security-tool) Penetration-testing framework for developing, testing and running exploits, payloads and post-exploitation modules. _Use when:_ Use in authorised security testing when you need a standard exploit and payload framework. <https://github.com/rapid7/metasploit-framework> `id:rapid7-metasploit-framework`
- **motion** (repository, GPL-3.0) Motion, a software motion detector. Home page: https://motion-project.github.io/ _Use when:_ you want to detect motion in camera video with a software motion-detection daemon. <https://github.com/Motion-Project/motion> `id:motion-project-motion`
- **Nuclei** (security-tool) Fast vulnerability scanner driven by simple YAML templates contributed by the security community. _Use when:_ you want template-based scanning for known vulnerabilities across many targets. <https://github.com/projectdiscovery/nuclei> `id:projectdiscovery-nuclei`
- **Sherlock** (security-tool) Command-line tool that hunts for a username across hundreds of social networks to build an OSINT picture of an account. _Use when:_ an agent needs to check where a username exists across social sites during research. <https://github.com/sherlock-project/sherlock> `id:sherlock-project-sherlock`
- **Suricata** (security-tool) High-performance network threat detection engine providing IDS, IPS and network security monitoring. _Use when:_ you want to inspect network traffic for intrusions and malicious patterns. <https://github.com/OISF/suricata> `id:oisf-suricata`

