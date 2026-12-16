# -*- coding: utf-8 -*-
"""Fetch OpenAlex abstracts/authors for selected DOIs lacking Crossref abstract."""
import json, urllib.request, urllib.parse, pathlib
HERE = pathlib.Path(__file__).parent
DOIS = ["10.1162/003355303322552801","10.1016/j.techfore.2016.08.019","10.1086/718327","10.1126/science.adj0998",
"10.1016/j.techfore.2025.124042","10.1787/88684e36-en","10.1596/1813-9450-9567","10.1109/icse-fose59343.2023.00008",
"10.1145/3491101.3519665","10.1145/3597503.3639187","10.1145/3597503.3639219","10.1145/3696630.3730566",
"10.1109/forge66646.2025.00033","10.1109/access.2020.2968045","10.1109/access.2022.3204171",
"10.1038/s42256-019-0109-1","10.1109/access.2020.3013145","10.5465/amr.2018.0072","10.1016/j.ssaho.2025.102294",
"10.1787/ac1bebf0-en","10.1109/tts.2025.3567143","10.21428/e4baedd9.3ad85f1c"]
def getjson(url):
    req = urllib.request.Request(url, headers={"User-Agent":"deep-research-verify/1.0 (mailto:hanhlv270597@gmail.com)"})
    with urllib.request.urlopen(req, timeout=60) as r: return json.load(r)
lines, out = [], []
for doi in DOIS:
    try:
        w = getjson("https://api.openalex.org/works/https://doi.org/"+urllib.parse.quote(doi, safe="/:")+"?mailto=hanhlv270597@gmail.com")
        inv = w.get("abstract_inverted_index") or {}; words={}
        for wd, poss in inv.items():
            for p in poss: words[p]=wd
        ab = " ".join(words[i] for i in sorted(words))
        auth = [a.get("author",{}).get("display_name","") for a in w.get("authorships",[])]
        rec = {"doi":doi,"title":w.get("title") or "","authors":auth,"year":w.get("publication_year"),"abstract":ab}
        out.append(rec)
        lines += [f"### {doi} | {rec['year']} | {'; '.join(auth[:5])}", rec["title"], "AB: "+ab[:900], ""]
    except Exception as e:
        lines.append(f"### {doi} FAIL {e}"); out.append({"doi":doi,"error":str(e)})
(HERE/"openalex_abstracts.json").write_text(json.dumps(out,ensure_ascii=False,indent=1),encoding="utf-8")
(HERE/"openalex_abstracts.txt").write_text("\n".join(lines),encoding="utf-8")
print("done", len(out))
