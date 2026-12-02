#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path("/Users/charlie/Documents/Google Antigravity/evmilecost.com")
ARTICLES_DIR = ROOT / "src" / "content" / "articles"
DATA_DIR = ROOT / "src" / "data"
OUT_PATH = ROOT / "public" / "search-index.json"


def main():
    categories = {
        c["slug"]: c for c in json.loads((DATA_DIR / "categories.json").read_text())
    }
    hits = [
        {
            "t": "EV & PHEV Cost-Per-Mile Calculator (US 2026)",
            "p": "/ev-cost-per-mile-calculator/",
            "c": "Calculator",
            "tr": False,
        },
        {
            "t": "Home vs. Public Charging Cost Comparator",
            "p": "/home-vs-public-charging-calculator/",
            "c": "Calculator",
            "tr": False,
        },
        {
            "t": "EV Charging Membership Break-Even Calculator",
            "p": "/ev-charging-membership-calculator/",
            "c": "Calculator",
            "tr": False,
        },
    ]

    for f in sorted(ARTICLES_DIR.glob("*.json")):
        a = json.loads(f.read_text())
        cat_name = categories.get(a.get("pillar", ""), {}).get("shortName", a.get("pillar", ""))
        hits.append(
            {
                "t": a["title"],
                "p": a["path"],
                "c": cat_name,
                "tr": bool(a.get("isTransactional", False)),
            }
        )

    OUT_PATH.write_text(json.dumps(hits, separators=(",", ":")))
    size_kb = OUT_PATH.stat().st_size / 1024.0
    print(f"Wrote {len(hits)} search hits to {OUT_PATH} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
