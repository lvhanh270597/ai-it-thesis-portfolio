# -*- coding: utf-8 -*-
"""Step-2 literature harvest (OpenAlex public API). Candidates only; final
selection is curated manually in literature-50.csv after DOI verification."""
import json, urllib.request, urllib.parse, collections, pathlib, datetime

OUT = pathlib.Path(__file__).with_name("candidates_openalex.json")
LOG = pathlib.Path(__file__).with_name("search-log.csv")
MAIL = "mailto:hanhlv270597@gmail.com"

QUERIES = [
 "generative AI software development productivity developers experiment",
 "AI coding assistant Copilot developer productivity",
 "large language models software engineering systematic review",
 "artificial intelligence future of work automation jobs tasks",
 "automation and new tasks labor market Acemoglu Restrepo",
 "skill biased technological change information technology workers",
 "occupational exposure artificial intelligence employment",
 "generative AI at work productivity Brynjolfsson",
 "AI AIOps DevOps operations software maintenance",
 "artificial intelligence cybersecurity software development",
 "large language models code generation evaluation developers",
 "AI impact jobs skills demand labour market study",
 "information technology workforce digital skills Vietnam",
 "artificial intelligence IT industry jobs programming",
]

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "deep-research-harvest/1.0 ("+MAIL+")"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

def abstract(inv):
    if not inv: return ""
    words = {}
    for w, poss in inv.items():
        for p in poss: words[p] = w
    return " ".join(words[i] for i in sorted(words))

found = {}
logrows = []
for q in QUERIES:
    for sort in ("relevance_search", "cited_by_count"):
        params = {"search": q, "per_page": 25, "mailto": "hanhlv270597@gmail.com"}
        if sort != "relevance_search": params["sort"] = "cited_by_count:desc"
        else: params["sort"] = "relevance_score:desc"
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
        try:
            data = get(url)
        except Exception as e:
            logrows.append([datetime.date.today().isoformat(), "OpenAlex", q+" ["+sort+"]", 0, "ERROR "+str(e)])
            print("ERR", q, sort, e); continue
        logrows.append([datetime.date.today().isoformat(), "OpenAlex", q+" ["+sort+"]", data.get("meta",{}).get("count",0), ""])
        for w in data.get("results", []):
            doi = (w.get("doi") or "").replace("https://doi.org/","")
            key = doi.lower() if doi else w.get("id","")
            if not key: continue
            authors = [a.get("author",{}).get("display_name","") for a in w.get("authorships",[])][:4]
            venue = ((w.get("primary_location") or {}).get("source") or {}).get("display_name","")
            rec = {
                "doi": doi, "title": w.get("title") or w.get("display_name") or "",
                "year": w.get("publication_year"), "authors": authors, "venue": venue,
                "type": w.get("type"), "cited_by": w.get("cited_by_count",0),
                "abstract": abstract(w.get("abstract_inverted_index")),
                "openalex": w.get("id"), "landing": ((w.get("primary_location") or {}).get("landing_page_url") or ""),
                "queries": [],
            }
            if key in found:
                if q not in found[key]["queries"]: found[key]["queries"].append(q)
                found[key]["cited_by"] = max(found[key]["cited_by"], rec["cited_by"])
                if not found[key]["abstract"] and rec["abstract"]: found[key]["abstract"] = rec["abstract"]
            else:
                rec["queries"] = [q]; found[key] = rec

items = sorted(found.values(), key=lambda r: (len(r["queries"]), r["cited_by"]), reverse=True)
OUT.write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
with open(LOG, "w", encoding="utf-8", newline="") as f:
    f.write("ngay,co_so_du_lieu,truy_van,so_ket_qua,ghi_chu\n")
    import csv
    wtr = csv.writer(f)
    for r in logrows: wtr.writerow(r)
print("candidates:", len(items), "->", OUT)
for r in items[:40]:
    print(f"- {r['year']} cited={r['cited_by']} q={len(r['queries'])} doi={r['doi']} | {r['title'][:110]} | {r['venue'][:45]}")
