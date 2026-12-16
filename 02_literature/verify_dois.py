# -*- coding: utf-8 -*-
"""Verify selected DOIs against Crossref (fallback OpenAlex/arXiv via OpenAlex).
Writes verified_meta.json + verify_report.txt. Does NOT invent summaries."""
import json, urllib.request, urllib.parse, pathlib, re, datetime

HERE = pathlib.Path(__file__).parent
DOIS = [
 # A labor/automation/skills foundations
 "10.1162/003355303322552801","10.1126/science.1251868","10.1257/jep.29.3.3","10.1257/jep.33.2.3",
 "10.1016/j.techfore.2016.08.019","10.1086/718327","10.1093/epolic/eiae059","10.1126/science.adj0998",
 "10.1016/j.techfore.2025.124042","10.1787/88684e36-en","10.1002/smj.3286",
 # B GenAI productivity experiments
 "10.1093/qje/qjae044","10.1126/science.adh2586","10.1287/orsc.2025.21838",
 "10.48550/arXiv.2302.06590","10.21428/e4baedd9.3ad85f1c","10.3390/su16031166",
 # C software engineering / coding
 "10.48550/arXiv.2107.03374","10.1109/icse-fose59343.2023.00008","10.1145/3695988","10.1145/3747588",
 "10.1109/sp46214.2022.00127","10.48550/arXiv.2108.01650","10.1145/3586030","10.1145/3626278",
 "10.1145/3491101.3519665","10.1145/3597503.3639187","10.1145/3597503.3639219","10.1145/3652154",
 "10.1145/3696630.3730566","10.1109/forge66646.2025.00033","10.1145/3708523","10.1007/s10664-026-10889-1",
 # D AIOps / DevOps / security
 "10.1145/3746635","10.1145/3625289","10.48550/arXiv.2304.04661","10.1145/3769676",
 "10.1109/access.2020.2968045","10.1109/access.2022.3204171","10.1038/s42256-019-0109-1","10.1109/access.2020.3013145",
 # E organization/risk/foundation
 "10.48550/arXiv.2108.07258","10.5465/amr.2018.0072","10.1177/0019793919872050",
 "10.1007/s12525-023-00680-1","10.48550/arXiv.2112.04359","10.1111/1748-8583.12524","10.3390/info16020087",
 # F Vietnam
 "10.1596/1813-9450-9567","10.1177/21582440251395698","10.3390/data4020069","10.1002/ffo2.70000",
 "10.1016/j.ssaho.2025.102294","10.18178/ijiet.2022.12.10.1724","10.25073/2588-1116/vnupam.4415",
 # G exposure/mobility/ethics demand
 "10.31389/eco.451","10.1787/ac1bebf0-en","10.1109/tts.2025.3567143",
]
MAIL = "hanhlv270597@gmail.com"

def getjson(url):
    req = urllib.request.Request(url, headers={"User-Agent": "deep-research-verify/1.0 (mailto:"+MAIL+")", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

def clean(s):
    s = re.sub(r"<[^>]+>", " ", s or "")
    return re.sub(r"\s+", " ", s).strip()

def cr_year(m):
    for k in ("published-print","published-online","published","issued","created"):
        v = (m.get(k) or {}).get("date-parts")
        if v and v[0] and v[0][0]: return v[0][0]
    return None

out, lines = [], []
for doi in DOIS:
    rec = {"doi": doi, "source": None, "title": "", "authors": [], "year": None, "venue": "", "abstract": "", "type": ""}
    # Crossref first
    try:
        m = getjson("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="") + "?mailto=" + MAIL)["message"]
        rec.update(source="Crossref", title=clean((m.get("title") or [""])[0]),
                   authors=[clean(a.get("name") or ((a.get("given","")+" "+a.get("family","")).strip())) for a in m.get("author",[])],
                   year=cr_year(m), venue=clean((m.get("container-title") or [""])[0]),
                   abstract=clean(m.get("abstract","")), type=m.get("type",""))
    except Exception as e:
        lines.append(f"Crossref FAIL {doi}: {e}")
    if not rec["title"]:
        try:
            w = getjson("https://api.openalex.org/works/https://doi.org/" + urllib.parse.quote(doi, safe="/:") + "?mailto=" + MAIL)
            inv = w.get("abstract_inverted_index") or {}
            words = {}
            for wd, poss in inv.items():
                for p in poss: words[p] = wd
            rec.update(source="OpenAlex", title=w.get("title") or w.get("display_name") or "",
                       authors=[a.get("author",{}).get("display_name","") for a in w.get("authorships",[])],
                       year=w.get("publication_year"),
                       venue=((w.get("primary_location") or {}).get("source") or {}).get("display_name",""),
                       abstract=" ".join(words[i] for i in sorted(words)), type=w.get("type",""))
        except Exception as e:
            lines.append(f"OpenAlex FAIL {doi}: {e}")
    out.append(rec)
    lines.append(f"[{rec['source']}] {doi} | {rec['year']} | {'; '.join(rec['authors'][:4])} | {rec['title']}")
    lines.append(f"  venue={rec['venue']} type={rec['type']} abstract_len={len(rec['abstract'])}")
    lines.append("  AB: " + rec["abstract"][:650])
    lines.append("")

(HERE/"verified_meta.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(HERE/"verify_report.txt").write_text("\n".join(lines), encoding="utf-8")
ok = sum(1 for r in out if r["title"])
print(f"input={len(DOIS)} verified_meta={ok} -> verified_meta.json / verify_report.txt")
for r in out:
    if not r["title"]: print("FAILED:", r["doi"])
