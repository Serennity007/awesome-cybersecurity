#!/usr/bin/env python3
"""Build docs/repo-index.md and data/repos.json from curation + metadata.

Usage:
    python scripts/build_data.py

The metadata snapshot lives in data/repos_meta.json and is refreshed weekly by
scripts/update_stars.py (see .github/workflows/update-stars.yml).
"""
from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
CURATION = DATA / "curation.psv"
META = DATA / "repos_meta.json"
OUT_JSON = DATA / "repos.json"
OUT_INDEX = ROOT / "docs" / "repo-index.md"
QUESTIONS_DIR = ROOT / "docs" / "questions"
PAPERS = ROOT / "docs" / "papers.md"

CATEGORIES = [
    ("roadmap", "路线图与 Awesome", "Roadmaps & Awesome Lists", "🧭", "学习路线、知识地图、面试与认证"),
    ("web", "Web 安全", "Web Security", "🕸️", "OWASP、靶场、漏洞类型、Burp/ZAP"),
    ("binary", "二进制与逆向", "Binary & Reverse Engineering", "🔬", "Pwn、逆向、符号执行、调试"),
    ("network", "网络与内网", "Network & Active Directory", "🌐", "侦察、AD、横向、C2、协议"),
    ("cloud", "云与容器", "Cloud & Container", "☁️", "AWS/K8s 安全、IaC、镜像扫描"),
    ("blue", "蓝队与 DFIR", "Blue Team & DFIR", "🛡️", "检测、威胁情报、取证、SIEM"),
    ("malware", "恶意样本分析", "Malware Analysis", "🦠", "沙箱、逆向、YARA、CAPA"),
    ("ctf", "CTF 与靶场", "CTF & Labs", "🎯", "CTF Wiki、靶场、练习平台"),
    ("tools", "侦察与利用工具", "Recon & Exploitation Tools", "🧰", "扫描、爆破、代理、提权"),
    ("bugbounty", "Bug Bounty 与 OSINT", "Bug Bounty & OSINT", "💰", "赏金、OSINT、资产发现、报告"),
]

LEVELS = {"core", "advanced", "optional"}
LEVEL_LABEL = {"core": "必读", "advanced": "进阶", "optional": "选读"}


def read_curation() -> list[dict]:
    rows: list[dict] = []
    with CURATION.open(encoding="utf-8") as fh:
        for lineno, raw in enumerate(fh, 1):
            line = raw.strip()
            if not line or line.startswith("repo|"):
                continue
            parts = line.split("|")
            if len(parts) not in (5, 6):
                raise ValueError(f"{CURATION}:{lineno}: expected 5 or 6 fields, got {len(parts)}")
            repo, category, level, lang, note = [p.strip() for p in parts[:5]]
            why = parts[5].strip() if len(parts) == 6 else ""
            if category not in {c[0] for c in CATEGORIES}:
                raise ValueError(f"{CURATION}:{lineno}: unknown category {category!r}")
            if level not in LEVELS:
                raise ValueError(f"{CURATION}:{lineno}: unknown level {level!r}")
            rows.append(
                {
                    "repo": repo,
                    "category": category,
                    "level": level,
                    "lang": lang,
                    "note_zh": note,
                    "why_zh": why,
                }
            )
    if len({r["repo"] for r in rows}) != len(rows):
        raise ValueError("duplicate repo in curation.psv")
    return rows


def read_meta() -> dict[str, dict]:
    with META.open(encoding="utf-8") as fh:
        payload = json.load(fh)
    items = payload["repos"] if isinstance(payload, dict) else payload
    out: dict[str, dict] = {}
    for item in items:
        for key in filter(None, (item.get("repo"), item.get("canonical"))):
            out[key] = item
    return out


def count_questions() -> tuple[int, int]:
    """Return (question_count, system_design_count) from the docs."""
    questions = designs = 0
    if QUESTIONS_DIR.exists():
        for path in QUESTIONS_DIR.glob("*.md"):
            text = path.read_text(encoding="utf-8")
            questions += len(re.findall(r"^## Q\d+\.", text, re.MULTILINE))
            designs += len(re.findall(r"^## S\d+\.", text, re.MULTILINE))
    return questions, designs


def count_papers() -> int:
    if not PAPERS.exists():
        return 0
    return len(re.findall(r"^\| \d+ \| \[", PAPERS.read_text(encoding="utf-8"), re.MULTILINE))


def human_stars(n: int) -> str:
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n / 1_000:.1f}k"
    return str(n)


def build() -> dict:
    curation = read_curation()
    meta = read_meta()

    missing = [r["repo"] for r in curation if r["repo"] not in meta]
    if missing:
        raise SystemExit(
            "missing metadata for:\n  " + "\n  ".join(missing) + "\n"
            "Run `python scripts/update_stars.py` first."
        )

    repos = []
    for row in curation:
        item = meta[row["repo"]]
        stars = int(item.get("stars", item.get("stargazers_count", 0)))
        repos.append(
            {
                **row,
                "canonical": item.get("canonical", item.get("full_name", row["repo"])),
                "url": item.get("url", f"https://github.com/{row['repo']}"),
                "stars": stars,
                "forks": int(item.get("forks", item.get("forks_count", 0))),
                "language": item.get("language") or "",
                "description": (item.get("description") or "").strip(),
                "license": item.get("license") or "",
                "pushed_at": item.get("pushed_at") or "",
                "archived": bool(item.get("archived", False)),
            }
        )

    by_category: dict[str, list[dict]] = {c[0]: [] for c in CATEGORIES}
    for repo in repos:
        by_category[repo["category"]].append(repo)
    for items in by_category.values():
        items.sort(key=lambda r: (-r["stars"], r["repo"].lower()))

    total_stars = sum(r["stars"] for r in repos)
    generated_at = date.today().isoformat()
    questions, system_designs = count_questions()
    papers = count_papers()

    categories = []
    for cid, name_zh, name_en, emoji, blurb in CATEGORIES:
        categories.append(
            {
                "id": cid,
                "name_zh": name_zh,
                "name_en": name_en,
                "emoji": emoji,
                "blurb": blurb,
                "count": len(by_category[cid]),
                "stars": sum(r["stars"] for r in by_category[cid]),
                "repos": by_category[cid],
            }
        )

    payload = {
        "generated_at": generated_at,
        "stats": {
            "repos": len(repos),
            "stars": total_stars,
            "categories": len(categories),
            "core": sum(1 for r in repos if r["level"] == "core"),
            "questions": questions,
            "system_designs": system_designs,
            "papers": papers,
        },
        "categories": categories,
    }

    DATA.mkdir(exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT_INDEX.write_text(render_index(payload), encoding="utf-8")
    print(f"wrote {OUT_JSON.relative_to(ROOT)}: {len(repos)} repos, {total_stars:,} stars")
    print(f"wrote {OUT_INDEX.relative_to(ROOT)}")
    return payload


def render_index(payload: dict) -> str:
    stats = payload["stats"]
    lines = [
        "# Repository Index",
        "",
        f"> Auto-generated by `scripts/build_data.py` on {payload['generated_at']}. "
        f"{stats['repos']} curated repositories · {human_stars(stats['stars'])} combined stars.",
        "> Star counts are a snapshot and change daily; run `python scripts/update_stars.py` to refresh.",
        "",
        "## Contents",
        "",
    ]
    for cat in payload["categories"]:
        anchor = cat["id"]
        lines.append(f"- [{cat['emoji']} {cat['name_en']} / {cat['name_zh']}](#{anchor}) — {cat['count']}")
    lines.append("")

    for cat in payload["categories"]:
        lines += [
            f'<a id="{cat["id"]}"></a>',
            "",
            f"## {cat['emoji']} {cat['name_en']} / {cat['name_zh']}",
            "",
            f"{cat['blurb']} · **{cat['count']} repos · {human_stars(cat['stars'])} stars**",
            "",
            "| Repository | Stars | What it is | Level |",
            "|---|---:|---|---|",
        ]
        for r in cat["repos"]:
            note = r["note_zh"].replace("|", "\\|")
            lines.append(
                f"| [{r['repo']}]({r['url']}) | {human_stars(r['stars'])} | {note} | {LEVEL_LABEL[r['level']]} |"
            )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


if __name__ == "__main__":
    build()
