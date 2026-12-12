[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

![Awesome Cybersecurity](.github/banner.svg)

# Awesome Cybersecurity

### 攻撃を学び、防御を作り、法を守る。

`Web · バイナリ · クラウド · ブルーチーム · CTF · Bug Bounty`

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-22c55e?style=flat-square)](CONTRIBUTING.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-8b5cf6?style=flat-square)](LICENSE)
[![Repos](https://img.shields.io/badge/repos-72-ffb347?style=flat-square)](docs/repo-index.md)
[![Labs](https://img.shields.io/badge/labs-30%2B-ff5c7a?style=flat-square)](docs/labs.md)
[![Roadmap](https://img.shields.io/badge/roadmap-12_weeks-00d4ff?style=flat-square)](docs/roadmap.md)

> **最高の防御者は攻撃者のように考え、最高の攻撃者は法を守る。**
>
> 72 の厳選リポジトリ、30+ のラボ、12 週間ロードマップ、ツールチートシート。Web からバイナリ、クラウド、AD、ブルーチームまで。

**72 リポジトリ · 151 万 Star · 30+ ラボ · 12 週間 · 10 カテゴリ。**

[**ロードマップ**](docs/roadmap.md) · [**ラボ**](docs/labs.md) · [**資格**](docs/certifications.md) · [**ツール**](docs/tools.md) · [**リポジトリ一覧**](docs/repo-index.md)

> 許可されたテスト、ラボ、防御的教育のみ。所有していないシステムを攻撃しないでください。

---

## このリポジトリの特徴

- **道筋がある。** Linux/ネットワークから Web、バイナリ、AD、クラウド、ブルーチームまで 12 週間。
- **30+ ラボ。** PortSwigger、HTB、THM、pwn.college、CloudGoat、Kubernetes Goat など。
- **72 リポジトリ。** 攻撃ツール、防御ツール、ラボ、Awesome リスト。
- **資格ガイド。** Security+、eJPT、OSCP、BTL1、CKS、AWS Security。
- **攻撃と防御をセットで。** 各トピックに検知/強化も含む。

## はじめに

| あなた | 最初に | 次に |
|---|---|---|
| **初心者** | [12 週間ロードマップ](docs/roadmap.md) | [PortSwigger Academy](https://portswigger.net/web-security) → [TryHackMe](https://tryhackme.com/) |
| **Web 開発** | [OWASP Top 10](https://owasp.org/www-project-top-10/) | [Juice Shop](https://github.com/juice-shop/juice-shop) → [CheatSheetSeries](https://github.com/OWASP/CheatSheetSeries) |
| **ペネトレ** | [HackTricks](https://github.com/HackTricks-wiki/hacktricks) | [PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings) → [nuclei](https://github.com/projectdiscovery/nuclei) |
| **ブルーチーム** | [Sigma](https://github.com/SigmaHQ/sigma) | [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team) → [Velociraptor](https://github.com/Velocidex/velociraptor) |
| **クラウド** | [Trivy](https://github.com/aquasecurity/trivy) | [CloudGoat](https://github.com/RhinoSecurityLabs/cloudgoat) → [Prowler](https://github.com/prowler-cloud/prowler) |

## カテゴリ

| カテゴリ | 件数 | 内容 |
|---|---:|---|
| 🧭 [ロードマップ](docs/repo-index.md#roadmap) | 5 | Awesome Hacking、ペネトレ/セキュリティ |
| 🕸️ [Web](docs/repo-index.md#web) | 9 | OWASP、Juice Shop、DVWA、Vulhub、ZAP |
| 🔬 [バイナリ/リバース](docs/repo-index.md#binary) | 7 | Ghidra、radare2、angr、pwntools、MBE |
| 🌐 [ネットワーク/AD](docs/repo-index.md#network) | 7 | Impacket、BloodHound、Responder、NetExec |
| ☁️ [クラウド](docs/repo-index.md#cloud) | 7 | Trivy、Prowler、CloudGoat、Pacu |
| 🛡️ [ブルーチーム](docs/repo-index.md#blue) | 10 | Sigma、YARA、Suricata、Zeek、MISP |
| 🦠 [マルウェア分析](docs/repo-index.md#malware) | 3 | Flare VM、RPISEC Malware |
| 🎯 [CTF](docs/repo-index.md#ctf) | 3 | CTF Wiki、CTF-All-In-One |
| 🧰 [ツール](docs/repo-index.md#tools) | 15 | nmap、Wireshark、hashcat、Metasploit |
| 💰 [Bug Bounty/OSINT](docs/repo-index.md#bugbounty) | 6 | OSINT、writeup、チートシート |

## 注目リポジトリ

| リポジトリ | Star | なぜ重要か |
|---|---|---|
| [trimstray/the-book-of-secret-knowledge](https://github.com/trimstray/the-book-of-secret-knowledge) | [![★](https://img.shields.io/github/stars/trimstray/the-book-of-secret-knowledge?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/trimstray/the-book-of-secret-knowledge) | IT/セキュリティのワンライナー集 |
| [Hack-with-Github/Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking) | [![★](https://img.shields.io/github/stars/Hack-with-Github/Awesome-Hacking?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/Hack-with-Github/Awesome-Hacking) | セキュリティ資源の地図 |
| [NationalSecurityAgency/ghidra](https://github.com/NationalSecurityAgency/ghidra) | [![★](https://img.shields.io/github/stars/NationalSecurityAgency/ghidra?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/NationalSecurityAgency/ghidra) | オープンソース逆解析 |
| [danielmiessler/SecLists](https://github.com/danielmiessler/SecLists) | [![★](https://img.shields.io/github/stars/danielmiessler/SecLists?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/danielmiessler/SecLists) | セキュリティテスト用リスト |
| [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | [![★](https://img.shields.io/github/stars/aquasecurity/trivy?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/aquasecurity/trivy) | コンテナ/依存関係スキャン |
| [projectdiscovery/nuclei](https://github.com/projectdiscovery/nuclei) | [![★](https://img.shields.io/github/stars/projectdiscovery/nuclei?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/projectdiscovery/nuclei) | テンプレート型スキャン |
| [HackTricks-wiki/hacktricks](https://github.com/HackTricks-wiki/hacktricks) | [![★](https://img.shields.io/github/stars/HackTricks-wiki/hacktricks?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/HackTricks-wiki/hacktricks) | ペネトレ技術 Wiki |
| [juice-shop/juice-shop](https://github.com/juice-shop/juice-shop) | [![★](https://img.shields.io/github/stars/juice-shop/juice-shop?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/juice-shop/juice-shop) | モダンな Web ラボ |
| [ctf-wiki/ctf-wiki](https://github.com/ctf-wiki/ctf-wiki) | [![★](https://img.shields.io/github/stars/ctf-wiki/ctf-wiki?style=flat-square&label=%E2%98%85&color=ffb347)](https://github.com/ctf-wiki/ctf-wiki) | 中国語 CTF 知識ベース |

[**72 件をカテゴリ別に見る →**](docs/repo-index.md)

## ロードマップ / ラボ / 資格 / ツール

- [12 週間ロードマップ](docs/roadmap.md)
- [30+ ラボ](docs/labs.md)
- [資格ガイド](docs/certifications.md)
- [ツールチートシート](docs/tools.md)

## 倫理と範囲

- 所有している、または **書面で許可された** システムのみテストする。
- スコープ、時間、レート制限、データ保護を守る。
- 未修正製品の脆弱性詳細を公開しない。
- デュアルユースツールはライセンスと法令に従う。

## 貢献

1 リポジトリ / 1 ラボ / 1 ツール単位の PR を歓迎します。[CONTRIBUTING.md](CONTRIBUTING.md) を先にお読みください。

## ライセンス

[MIT](LICENSE) © 2026 Liang Zhengtao (Serennity007)

## 謝辞

本リポジトリはキュレーションであり、著作権は各原作者に帰属します。Star 数は GitHub API から取得し、週次で更新しています。
