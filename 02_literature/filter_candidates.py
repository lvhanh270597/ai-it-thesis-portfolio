# -*- coding: utf-8 -*-
import json, pathlib, re, sys
p = pathlib.Path(__file__).with_name("candidates_openalex.json")
items = json.loads(p.read_text(encoding="utf-8"))
kw = sys.argv[1].lower() if len(sys.argv) > 1 else ""
sel = [r for r in items if kw in (r["title"]+" "+r["venue"]).lower()]
sel.sort(key=lambda r: (r.get("cited_by") or 0), reverse=True)
print(f"matches={len(sel)} kw={kw!r}")
for r in sel[:60]:
    print(f"\n### {r['year']} cited={r['cited_by']} doi={r['doi']} venue={r['venue']}")
    print(r["title"])
    print(", ".join(r["authors"]))
    ab = (r.get("abstract") or "")[:700].replace("\n"," ")
    print("AB:", ab)
