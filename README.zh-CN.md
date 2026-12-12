[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

![Awesome Cybersecurity](.github/banner.svg)

# Awesome Cybersecurity

### 学攻击，建防御，守法律。

`Web · 二进制 · 云 · 蓝队 · CTF · Bug Bounty`

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-22c55e?style=flat-square)](CONTRIBUTING.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-8b5cf6?style=flat-square)](LICENSE)
[![Repos](https://img.shields.io/badge/精选仓库-72-ffb347?style=flat-square)](docs/repo-index.md)
[![Labs](https://img.shields.io/badge/靶场-30%2B-ff5c7a?style=flat-square)](docs/labs.md)
[![Roadmap](https://img.shields.io/badge/路线图-12_周-00d4ff?style=flat-square)](docs/roadmap.md)

> **最好的防御者像攻击者一样思考，最好的攻击者尊重法律。**
>
> 72 个精选仓库、30+ 靶场、12 周路线图和一份工具速查——从 Web 到二进制、云、AD 和蓝队。

**72 个仓库 · 151 万 Star · 30+ 靶场 · 12 周路线图 · 10 个分类。**

[**路线图**](docs/roadmap.md) · [**靶场**](docs/labs.md) · [**认证**](docs/certifications.md) · [**工具**](docs/tools.md) · [**仓库索引**](docs/repo-index.md)

> 仅用于授权测试、靶场和防御性教育。不要攻击你无权测试的系统。

---

## 为什么是这个仓库

- **是路线，不是工具堆。** 12 周从 Linux/网络基础到 Web、二进制、AD、云和蓝队。
- **30+ 靶场。** PortSwigger、HTB、THM、pwn.college、CloudGoat、Kubernetes Goat、Blue Team Labs 等。
- **72 个精选仓库。** 进攻工具、防御工具、靶场、Awesome 列表和学习资源。
- **认证指南。** Security+、eJPT、OSCP、BTL1、CKS、AWS Security 等。
- **攻防成对。** 每个主题都带检测或加固，而不只是利用。

## 从哪里开始

| 你是谁 | 先看 | 再看 |
|---|---|---|
| **安全新人** | [12 周路线图](docs/roadmap.md) | [PortSwigger Academy](https://portswigger.net/web-security) → [TryHackMe](https://tryhackme.com/) |
| **Web 开发** | [OWASP Top 10](https://owasp.org/www-project-top-10/) | [Juice Shop](https://github.com/juice-shop/juice-shop) → [CheatSheetSeries](https://github.com/OWASP/CheatSheetSeries) |
| **渗透测试** | [HackTricks](https://github.com/HackTricks-wiki/hacktricks) | [PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings) → [nuclei](https://github.com/projectdiscovery/nuclei) |
| **蓝队** | [Sigma](https://github.com/SigmaHQ/sigma) | [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team) → [Velociraptor](https://github.com/Velocidex/velociraptor) |
| **云安全** | [Trivy](https://github.com/aquasecurity/trivy) | [CloudGoat](https://github.com/RhinoSecurityLabs/cloudgoat) → [Prowler](https://github.com/prowler-cloud/prowler) |

## 分类

| 分类 | 数量 | 你会看到什么 |
|---|---:|---|
| 🧭 [路线图与 Awesome](docs/repo-index.md#roadmap) | 5 | Awesome Hacking、渗透/安全/Web 列表 |
| 🕸️ [Web 安全](docs/repo-index.md#web) | 9 | OWASP、Juice Shop、DVWA、Vulhub、ZAP、HackTricks |
| 🔬 [二进制与逆向](docs/repo-index.md#binary) | 7 | Ghidra、radare2、angr、pwntools、MBE、Nightmare |
| 🌐 [网络与 AD](docs/repo-index.md#network) | 7 | Impacket、BloodHound、Responder、NetExec、Rubeus |
| ☁️ [云与容器](docs/repo-index.md#cloud) | 7 | Trivy、Prowler、CloudGoat、Pacu、kube-bench |
| 🛡️ [蓝队与 DFIR](docs/repo-index.md#blue) | 10 | Sigma、YARA、Suricata、Zeek、Velociraptor、MISP |
| 🦠 [恶意分析](docs/repo-index.md#malware) | 3 | Flare VM、RPISEC Malware、分析资源 |
| 🎯 [CTF 与靶场](docs/repo-index.md#ctf) | 3 | CTF Wiki、CTF-All-In-One、awesome-ctf |
| 🧰 [侦察与利用工具](docs/repo-index.md#tools) | 15 | nmap、Wireshark、hashcat、Metasploit、sqlmap、nuclei |
| 💰 [Bug Bounty 与 OSINT](docs/repo-index.md#bugbounty) | 6 | OSINT 列表、writeup、速查、Sherlock |

## 必看仓库

完整 72 个见 [仓库索引](docs/repo-index.md)。

| 仓库 | Star | 为什么看 |
|---|---|---|
| [trimstray/the-book-of-secret-knowledge](https://github.com/trimstray/the-book-of-secret-knowledge) | [![★](https://img.shields.io/github/stars/trimstray/the-book-of-secret-knowledge?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/trimstray/the-book-of-secret-knowledge) | IT/安全命令手册 |
| [Hack-with-Github/Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking) | [![★](https://img.shields.io/github/stars/Hack-with-Github/Awesome-Hacking?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/Hack-with-Github/Awesome-Hacking) | 安全资源全景 |
| [NationalSecurityAgency/ghidra](https://github.com/NationalSecurityAgency/ghidra) | [![★](https://img.shields.io/github/stars/NationalSecurityAgency/ghidra?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/NationalSecurityAgency/ghidra) | 开源逆向套件 |
| [swisskyrepo/PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings) | [![★](https://img.shields.io/github/stars/swisskyrepo/PayloadsAllTheThings?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/swisskyrepo/PayloadsAllTheThings) | Web/CTF payload 与绕过 |
| [danielmiessler/SecLists](https://github.com/danielmiessler/SecLists) | [![★](https://img.shields.io/github/stars/danielmiessler/SecLists?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/danielmiessler/SecLists) | 安全测试字典 |
| [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | [![★](https://img.shields.io/github/stars/aquasecurity/trivy?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/aquasecurity/trivy) | 镜像/依赖/云原生扫描 |
| [rapid7/metasploit-framework](https://github.com/rapid7/metasploit-framework) | [![★](https://img.shields.io/github/stars/rapid7/metasploit-framework?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/rapid7/metasploit-framework) | 经典渗透框架 |
| [sqlmapproject/sqlmap](https://github.com/sqlmapproject/sqlmap) | [![★](https://img.shields.io/github/stars/sqlmapproject/sqlmap?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/sqlmapproject/sqlmap) | SQL 注入检测 |
| [projectdiscovery/nuclei](https://github.com/projectdiscovery/nuclei) | [![★](https://img.shields.io/github/stars/projectdiscovery/nuclei?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/projectdiscovery/nuclei) | 模板化漏洞扫描 |
| [HackTricks-wiki/hacktricks](https://github.com/HackTricks-wiki/hacktricks) | [![★](https://img.shields.io/github/stars/HackTricks-wiki/hacktricks?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/HackTricks-wiki/hacktricks) | 渗透技巧百科 |
| [juice-shop/juice-shop](https://github.com/juice-shop/juice-shop) | [![★](https://img.shields.io/github/stars/juice-shop/juice-shop?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/juice-shop/juice-shop) | 现代 Web 靶场 |
| [ctf-wiki/ctf-wiki](https://github.com/ctf-wiki/ctf-wiki) | [![★](https://img.shields.io/github/stars/ctf-wiki/ctf-wiki?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/ctf-wiki/ctf-wiki) | 中文 CTF 知识库 |

[**按分类浏览全部 72 个仓库 →**](docs/repo-index.md)

## 12 周路线图

Linux/网络/Python → Web → 侦察 → 二进制 → AD → 云 → 蓝队 → 认证/求职。

[**打开路线图 →**](docs/roadmap.md)

## 30+ 靶场

PortSwigger、HTB、TryHackMe、pwn.college、ROP Emporium、Nightmare、Vulhub、CloudGoat、Kubernetes Goat、Blue Team Labs 等。

[**打开靶场清单 →**](docs/labs.md)

## 认证指南

Security+ / eJPT → OSCP / PNPT / BTL1 → CRTP / CKS / AWS Security / GCFA。

[**打开认证指南 →**](docs/certifications.md)

## 工具速查

侦察、Web、AD、C2、云、蓝队、恶意分析，按任务分类。

[**打开工具速查 →**](docs/tools.md)

## 伦理与边界

- 只测试你拥有或获得 **书面授权** 的系统。
- 遵守 scope、时间窗、速率限制和数据保护要求。
- 不要公开未修复产品的漏洞细节。
- 部分工具是双用途的，请遵守许可证和当地法律。

## 贡献

欢迎 PR：一个仓库、靶场或工具一个 PR。先读 [CONTRIBUTING.md](CONTRIBUTING.md)。

如果这份资料帮你省了一次靶场时间，欢迎点 ⭐。

## 许可证

[MIT](LICENSE) © 2026 梁正涛 (Serennity007)

## 致谢

本仓库是索引/整理，版权归原作者所有。Star 数来自 GitHub API，每周刷新。
