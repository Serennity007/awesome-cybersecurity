# Tools Cheatsheet · 按任务分类

> 只列用途和代表工具；具体命令请查官方文档。所有测试需授权。

## 侦察 / 资产发现

| 工具 | 用途 |
|---|---|
| [nmap](https://github.com/nmap/nmap) | 端口/服务/OS 发现 |
| [subfinder](https://github.com/projectdiscovery/subfinder) | 子域名枚举 |
| [amass](https://github.com/owasp-amass/amass) | 资产/攻击面映射 |
| [httpx](https://github.com/projectdiscovery/httpx) | HTTP 探活/指纹 |
| [theHarvester](https://github.com/laramies/theHarvester) | OSINT/邮箱/域名 |
| [SpiderFoot](https://github.com/smicallef/spiderfoot) | OSINT 自动化 |
| [Sherlock](https://github.com/sherlock-project/sherlock) | 用户名 OSINT |

## Web

| 工具 | 用途 |
|---|---|
| [Burp Suite](https://portswigger.net/burp) | 代理/扫描/重放 |
| [OWASP ZAP](https://github.com/zaproxy/zaproxy) | 开源 Web 扫描 |
| [ffuf](https://github.com/ffuf/ffuf) | 目录/参数 fuzz |
| [gobuster](https://github.com/OJ/gobuster) | 目录/DNS/VHost |
| [dirsearch](https://github.com/maurosoria/dirsearch) | 目录扫描 |
| [sqlmap](https://github.com/sqlmapproject/sqlmap) | SQL 注入检测（授权） |
| [XSStrike](https://github.com/s0md3v/XSStrike) | XSS 检测 |
| [nuclei](https://github.com/projectdiscovery/nuclei) | 模板化漏洞扫描 |
| [WPScan](https://github.com/wpscanteam/wpscan) | WordPress 扫描 |

## AD / 内网

| 工具 | 用途 |
|---|---|
| [BloodHound](https://github.com/SpecterOps/BloodHound) | AD 攻击路径 |
| [Impacket](https://github.com/fortra/impacket) | 协议/凭据利用 |
| [Responder](https://github.com/lgandx/Responder) | LLMNR/NBT-NS 欺骗 |
| [NetExec](https://github.com/Pennyw0rth/NetExec) | 横向/协议执行 |
| [Rubeus](https://github.com/GhostPack/Rubeus) | Kerberos 操作 |
| [Certipy](https://github.com/ly4k/Certipy) | AD CS 滥用 |
| [Mimikatz](https://github.com/gentilkiwi/mimikatz) | 凭据提取（授权） |

## C2 / 红队

| 工具 | 用途 |
|---|---|
| [Sliver](https://github.com/BishopFox/sliver) | C2 框架 |
| [Havoc](https://github.com/HavocFramework/Havoc) | C2 框架 |
| [Empire](https://github.com/BC-SECURITY/Empire) | 后渗透框架 |
| [Metasploit](https://github.com/rapid7/metasploit-framework) | 渗透框架 |

## 云 / 容器

| 工具 | 用途 |
|---|---|
| [Prowler](https://github.com/prowler-cloud/prowler) | 云安全评估 |
| [ScoutSuite](https://github.com/nccgroup/ScoutSuite) | 多云审计 |
| [CloudGoat](https://github.com/RhinoSecurityLabs/cloudgoat) | AWS 靶场 |
| [Trivy](https://github.com/aquasecurity/trivy) | 镜像/依赖扫描 |
| [kube-bench](https://github.com/aquasecurity/kube-bench) | K8s CIS 检查 |
| [kube-hunter](https://github.com/aquasecurity/kube-hunter) | K8s 渗透测试 |
| [Falco](https://github.com/falcosecurity/falco) | 运行时检测 |

## 蓝队 / DFIR

| 工具 | 用途 |
|---|---|
| [Sigma](https://github.com/SigmaHQ/sigma) | 通用检测规则 |
| [YARA](https://github.com/VirusTotal/yara) | 样本特征匹配 |
| [Suricata](https://github.com/OISF/suricata) | 网络 IDS/IPS |
| [Zeek](https://github.com/zeek/zeek) | 网络安全监控 |
| [Velociraptor](https://github.com/Velocidex/velociraptor) | 终端取证/响应 |
| [TheHive](https://github.com/TheHive-Project/TheHive) | 事件响应平台 |
| [MISP](https://github.com/MISP/MISP) | 威胁情报共享 |
| [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team) | ATT&CK 检测测试 |
| [Caldera](https://github.com/apache/caldera) | 对手模拟 |

## 恶意分析 / 逆向

| 工具 | 用途 |
|---|---|
| [Ghidra](https://github.com/NationalSecurityAgency/ghidra) | 反汇编/反编译 |
| [radare2](https://github.com/radareorg/radare2) | 逆向框架 |
| [angr](https://github.com/angr/angr) | 符号执行 |
| [CAPA](https://github.com/mandiant/capa) | 恶意能力识别 |
| [FLARE VM](https://github.com/mandiant/flare-vm) | Windows 分析环境 |
| [REMnux](https://remnux.org/) | Linux 分析环境 |

## 选择原则

- 先会用 1 个代理 + 1 个扫描器 + 1 个脚本语言，再扩展。
- 工具输出要能解释成“漏洞链 + 影响 + 修复”。
- 不要用工具替代基础：HTTP、TCP、Linux、权限模型。

---

[← 认证指南](certifications.md) · [靶场清单](labs.md) · [返回首页](../README.md)
