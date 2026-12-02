#!/usr/bin/env python3
"""Validates src/data/keyword_map.json for zero cannibalization, exact counts, and valid product/category mappings."""
import json
import pathlib
import sys
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "src/data"

CATEGORIES = {c["slug"]: c for c in json.loads((DATA / "categories.json").read_text())}
PRODUCTS = {p["id"] for p in json.loads((DATA / "amazon-products.json").read_text())}
KM = json.loads((DATA / "keyword_map.json").read_text())

errors = []
seen_slugs = set()
seen_paths = set()
seen_kws = set()
seen_titles = set()

for e in KM:
    sl = e["slug"]
    if sl in seen_slugs:
        errors.append(f"Duplicate slug: {sl}")
    seen_slugs.add(sl)

    p = e["path"]
    if p in seen_paths:
        errors.append(f"Duplicate path: {p}")
    seen_paths.add(p)

    kw = e["primaryKeyword"].strip().lower()
    if kw in seen_kws:
        errors.append(f"Duplicate primaryKeyword: {kw}")
    seen_kws.add(kw)

    t = e["targetTitle"].strip().lower()
    if t in seen_titles:
        errors.append(f"Duplicate targetTitle: {t}")
    seen_titles.add(t)

    if e["pillar"] not in CATEGORIES:
        errors.append(f"{sl}: unknown pillar {e['pillar']}")

    if not e["isPillar"] and not e["isTransactional"]:
        if t.startswith("best ") or t.startswith("top 10 "):
            errors.append(f"{sl}: informational title uses transactional phrasing: {e['targetTitle']}")

    needed = 4 if e["isTransactional"] else 2
    if len(e.get("suggestedProductIds", [])) < needed:
        errors.append(f"{sl}: fewer than {needed} suggestedProductIds")
    for pid in e.get("suggestedProductIds", []):
        if pid not in PRODUCTS:
            errors.append(f"{sl}: invalid product id {pid}")

pillars = [e for e in KM if e["isPillar"]]
info_articles = [e for e in KM if not e["isPillar"] and not e["isTransactional"]]
trans_pages = [e for e in KM if not e["isPillar"] and e["isTransactional"]]

if len(pillars) != 13:
    errors.append(f"Expected 13 pillars, got {len(pillars)}")
if len(info_articles) != 1000:
    errors.append(f"Expected 1000 informational articles, got {len(info_articles)}")
if len(trans_pages) != 200:
    errors.append(f"Expected 200 transactional pages, got {len(trans_pages)}")

for cat_slug, cat in CATEGORIES.items():
    cnt = sum(1 for e in KM if e["pillar"] == cat_slug and not e["isPillar"])
    if cnt != cat["count"]:
        errors.append(f"Category {cat_slug}: expected {cat['count']}, got {cnt}")

# Intra-silo Jaccard similarity audit on title word tokens
STOP = {"for", "and", "the", "in", "on", "to", "vs", "ev", "with", "of", "a", "an", "per", "cost", "charging"}
by_p = defaultdict(list)
for e in KM:
    if not e["isPillar"]:
        toks = set(w for w in e["targetTitle"].lower().replace(":", "").split() if (len(w) > 1 or w.isalnum()) and w not in STOP)
        by_p[e["pillar"]].append((e["slug"], toks))

high_sim = 0
for pil, items in by_p.items():
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            a, ta = items[i]
            b, tb = items[j]
            if not ta or not tb:
                continue
            jacc = len(ta & tb) / len(ta | tb)
            if jacc >= 0.85:
                high_sim += 1
                if high_sim <= 10:
                    errors.append(f"High intra-silo similarity ({jacc:.2f}): {a} vs {b}")

if errors:
    print(f"MATRIX VALIDATION FAILED ({len(errors)} errors):")
    for err in errors[:30]:
        print(" -", err)
    sys.exit(1)

print(f"SEO MATRIX VALIDATED CLEANLY: {len(KM)} entries (13 hubs + 1,000 SEO + 200 transactional), 0 duplicates, 0 cannibalization conflicts.")
