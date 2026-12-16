#!/usr/bin/env python3
"""bom.json -> docs/PARCA_ADLARI.md (grup başlıklı ad tablosu). Eksik alanlı düğümleri uyarır."""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bom = json.load(open(os.path.join(R, "params/bom.json"), encoding="utf-8"))
out, warn, n = ["# Parça Adları", "", "Kaynak: params/bom.json (tools/adlar_tablo.py ile üretilir; elle düzenleme).", ""], [], 0
HDR = ["| ID | Türkçe ad | İngilizce ad | Adet | İşlev |", "|---|---|---|---|---|"]
def esc(s): return str(s).replace("|", "\\|")
def walk(nodes, rows):
    global n
    for x in nodes:
        if "script" in x:
            miss = [k for k in ("ad_tr", "ad_en", "islev") if not x.get(k)]
            if miss: warn.append(f"UYARI: {x.get('id')} eksik alan: {miss}")
            else: n += 1
            rows.append(f"| {x.get('id')} | {esc(x.get('ad_tr',''))} | {esc(x.get('ad_en',''))} | {x.get('qty','')} | {esc(x.get('islev',''))} |")
        if x.get("children"): walk(x["children"], rows)
for g in bom["tree"]:
    rows = []
    if "script" in g: walk([g], rows)
    else: walk(g.get("children", []), rows)
    out += [f"## {g.get('id')} {g.get('ad_tr') or g.get('name')}", ""] + HDR + rows + [""]
open(os.path.join(R, "docs/PARCA_ADLARI.md"), "w", encoding="utf-8").write("\n".join(out))

# Ürün ağacı: her düğüm "ID: Türkçe ad (adet)" biçiminde (kullanıcı kararı 2026-12-16)
agac = ["# Ürün Ağacı", "", "Kaynak: params/bom.json (tools/adlar_tablo.py ile üretilir; elle düzenleme).", "", "```"]
def dal(nodes, on):
    for i, x in enumerate(nodes):
        son = i == len(nodes) - 1
        adet = f" ×{x['qty']}" if x.get("qty", 1) not in (1, None) else ""
        agac.append(f"{on}{'└── ' if son else '├── '}{x.get('id')}: {x.get('ad_tr') or x.get('name')}{adet}")
        if x.get("children"):
            dal(x["children"], on + ("    " if son else "│   "))
agac.append("HPDC-400 Dijital İkiz")
dal(bom["tree"], "")
agac.append("```")
open(os.path.join(R, "docs/URUN_AGACI.md"), "w", encoding="utf-8").write("\n".join(agac) + "\n")
print(f"{n} düğüm adlı -> docs/PARCA_ADLARI.md")
for w in warn: print(w)
