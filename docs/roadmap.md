# Cybersecurity Roadmap · 0 → Job

> 目标：能独立完成授权范围内的 Web/内网/云安全评估，能写清楚报告，能讲清检测与防御。
>
> 只做合法授权测试。所有练习在自己的靶场/平台完成。

## 0. 地基（1-2 周）

- Linux：文件/权限/进程/网络/包管理/日志
- 网络：TCP/IP、HTTP、DNS、TLS、代理
- Python：脚本、requests、解析、自动化
- Web：HTML/JS、Cookie/Session、同源策略、SQL
- Git + Markdown：写 writeup/报告

**产出：** 一份 Linux/网络笔记；一个 Python 小工具。

## 1. Web 安全（3-4 周）

- OWASP Top 10：注入、XSS、CSRF、SSRF、XXE、反序列化、访问控制
- 认证/会话/JWT/OAuth
- 文件上传/路径穿越/命令注入
- Burp Suite / ZAP 基础
- PortSwigger Academy 全部 Apprentice + 部分 Practitioner
- DVWA / Juice Shop / WebGoat

**产出：** 10 篇 writeup；一份 Web 漏洞检查清单。

## 2. 侦察与工具（1-2 周）

- 资产发现：subfinder、amass、httpx
- 端口/服务：nmap、naabu
- 目录/参数：ffuf、gobuster、dirsearch
- 漏洞扫描：nuclei
- 代理/抓包：Burp、mitmproxy、Wireshark
- 注意：扫描要授权、限速、可回滚。

**产出：** 一个自动化 recon 脚本；一份资产清单模板。

## 3. 二进制 / Pwn / 逆向（4-6 周）

- C/汇编/ELF/栈/堆
- 缓冲区溢出、ROP、格式化字符串
- pwntools、GDB/pwndbg、checksec
- Ghidra/radare2/IDA Free
- pwn.college、ROP Emporium、Nightmare、RPISEC MBE
- 了解符号执行（angr/manticore）

**产出：** 5 道 pwn writeup；一个漏洞利用脚本（靶场）。

## 4. 内网 / AD（3-4 周）

- AD 基础：域、OU、组、Kerberos、ACL
- 侦察：BloodHound、PowerView
- 凭据：Responder、Impacket、Rubeus、Certipy
- 横向：WinRM/SMB/WMI、NetExec
- C2 概念：Sliver/Havoc（仅授权环境）
- HTB/THM AD 路径

**产出：** 一份 AD 攻击路径图；检测规则。

## 5. 云与容器（2-3 周）

- AWS/GCP/Azure IAM、S3、元数据服务
- 容器：Docker/K8s 基础、RBAC、NetworkPolicy
- 工具：CloudGoat、Prowler、ScoutSuite、Trivy、kube-bench、kube-hunter
- IaC 安全：Terraform/CloudFormation 扫描

**产出：** 一个云靶场报告；K8s 加固清单。

## 6. 蓝队 / DFIR（3-4 周）

- 日志：Windows Event、Sysmon、Linux audit
- 检测：Sigma、YARA、Suricata、Zeek
- 威胁情报：MISP、ATT&CK
- 取证：Velociraptor、TheHive、KAPE
- 演练：Atomic Red Team、Caldera
- 指标：MTTD/MTTR、误报率

**产出：** 3 条检测规则；一份事件响应流程。

## 7. 认证与求职（2-4 周）

- 入门：Security+ / eJPT
- 渗透：OSCP / PNPT / CPTS
- 蓝队：BTL1 / GCIH / CySA+
- 云：AWS Security Specialty / CKS
- 作品集：writeup、工具、检测规则、报告
- 简历：项目 + 证书 + 博客 + GitHub

## 12 周计划

| 周 | 主题 | 产出 |
|---|---|---|
| 1 | Linux/网络/Python | 笔记 + 小工具 |
| 2 | Web 基础 | OWASP Top 10 笔记 |
| 3-4 | Web 漏洞 + Burp | 10 篇 writeup |
| 5 | 侦察工具 | recon 脚本 |
| 6-7 | 二进制基础 | 5 道 pwn |
| 8 | 逆向 | Ghidra 分析报告 |
| 9-10 | AD/内网 | 攻击路径图 |
| 11 | 云/容器 | 云靶场报告 |
| 12 | 蓝队/认证/求职 | 检测规则 + 简历 |

## 学习原则

- **靶场优先**：不要在真实系统上练手。
- **写 writeup**：能复现、能解释、能修复。
- **攻防成对**：每学一个攻击，写一条检测/修复。
- **授权与边界**：scope、时间窗、速率、数据保护。
- **别做工具收集癖**：会用 10 个工具，不如讲清 1 个漏洞链。

---

[← 返回首页](../README.md) · [靶场清单 →](labs.md) · [认证指南 →](certifications.md) · [工具速查 →](tools.md)
