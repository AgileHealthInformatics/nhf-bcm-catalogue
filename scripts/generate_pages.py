#!/usr/bin/env python3
from pathlib import Path
import pandas as pd, re, yaml

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "capabilities.csv"
OUT = ROOT / "capabilities"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(SRC).fillna('')
by_id = {row['id']: row for _, row in df.iterrows()}
children = {}
for _, row in df.iterrows():
    pid = row['parent_id']
    children.setdefault(pid, []).append(row['id'])

for pid in list(children):
    children[pid] = sorted(children[pid], key=lambda x: [int(p) if p.isdigit() else p for p in re.split(r'(\d+)', x)])

for _, row in df.iterrows():
    cid = row['id']
    parent_id = row['parent_id']
    parent_link = ""
    if parent_id:
        parent_row = by_id[parent_id]
        parent_link = f"[{parent_row['name']}](../capabilities/{parent_id}.qmd)"
    child_ids = children.get(cid, [])
    child_lines = "\n".join([f"- [{by_id[ch]['id']} {by_id[ch]['name']}](../capabilities/{ch}.qmd)" for ch in child_ids]) if child_ids else "None."
    desc = row['description'].strip() or "No description has yet been supplied for this capability."
    domain = row['domain'] or row['name']
    path = row['path']
    page = f"""---
title: "{row['id']} {row['name']}"
---

**Capability ID:** {row['id']}  
**Level:** {int(row['level'])}  
**Domain:** {domain}  
**Parent:** {parent_link if parent_link else "None"}  
**Has children:** {"Yes" if str(row['has_children']).upper()=="Y" else "No"}  

## Description

{desc}

## Child capabilities

{child_lines}

## Path

`{path}`

## Source metadata

- **EA key:** `{row['ea_key']}`
- **Parent EA key:** `{row['parent_ea_key']}`
"""
    (OUT / f"{cid}.qmd").write_text(page, encoding="utf-8")

print(f"Generated {len(df)} capability pages.")
