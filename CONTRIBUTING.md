# Contributing

This is a curated map of cybersecurity learning resources, labs and tools.

## What we accept

| Type | Examples | Bar |
|---|---|---|
| Roadmaps & awesome lists | Awesome Hacking, pentest/web/security lists | Public, maintained, high signal |
| Labs | PortSwigger, HTB, THM, CloudGoat, Blue Team Labs | Legal, reproducible, clear scope |
| Offensive tools | recon, web, AD, cloud, C2 | Authorized testing only; no malware |
| Defensive tools | SIEM, EDR, DFIR, detection rules | Real adoption, docs |
| Learning resources | books, courses, writeups | Accurate, no paywall |

## Quality bar

- **Practical:** can someone learn or do something with it?
- **Legal:** no ready-to-use malware or instructions against third parties.
- **Substance:** docs, code, labs — not just a landing page.
- **Freshness:** maintained within the last 18 months, or a classic.

## Add a repository

1. Add a row to [`data/curation.psv`](data/curation.psv):

```text
owner/name|web|core|en|一句话说明|为什么值得看
```

2. Run:

```bash
python scripts/build_data.py
python scripts/validate_data.py
python scripts/check_links.py
```

3. Open a PR. One repository per PR.

## Add a lab

- Add it to [`docs/labs.md`](docs/labs.md) with: platform, topic, difficulty, authorization note.
- Prefer free or low-cost labs with clear scope.

## Disclosure

If you find a vulnerability in a listed project, report it privately to that project. Do not open a public issue with exploit details.

## Code of conduct

By participating you agree to follow our [Code of Conduct](CODE_OF_CONDUCT.md).
