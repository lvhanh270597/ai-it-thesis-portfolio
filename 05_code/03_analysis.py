# -*- coding: utf-8 -*-
"""Step 5 analysis (stdlib only):
A) Remotive jobs: keyword flags (GenAI, AI/ML, degree, seniority), monthly shares, top tags, GenAI x degree crosstab (descriptive).
B) O*NET 31.1: IT occupations, task-codifiability PROXY (exploratory keyword heuristic, labelled as such).
Outputs: 04_data/processed/*.csv and 07_results/tables/*.csv"""
import csv, json, re, html, pathlib, collections, math, glob

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "04_data" / "raw"; PROC = ROOT / "04_data" / "processed"
TAB = ROOT / "07_results" / "tables"; LOGD = ROOT / "07_results" / "logs"
for d in (PROC, TAB, LOGD): d.mkdir(parents=True, exist_ok=True)

GENAI_RE = re.compile(r"\b(generative ai|gen ai|genai|llm|large language model|chatgpt|copilot|gpt-?4|gpt-?3|prompt engineering|ai assistant|ai tools?)\b", re.I)
AIML_RE = re.compile(r"(artificial intelligence|\bml\b|machine learning|\bnlp\b|data science)", re.I)
DEGREE_RE = re.compile(r"\b(bachelor|master'?s|ph\.?d\.?|degree|university degree|b\.?s\.? in|b\.?a\.? in)\b", re.I)
SENIOR_RE = re.compile(r"\b(senior|lead|principal|staff|architect)\b", re.I)
JUNIOR_RE = re.compile(r"\b(junior|entry[- ]level|graduate|intern|early career)\b", re.I)

def strip_html(s):
    s = re.sub(r"(?is)<(script|style).*?>.*?</\1>", " ", s or "")
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()

def write_csv(path, fields, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
        for r in rows: w.writerow({k: r.get(k, "") for k in fields})

# ---------- A) Remotive ----------
rawfiles = sorted(glob.glob(str(RAW / "arbeitnow_jobs_*.json"))) or sorted(glob.glob(str(RAW / "remotive_jobs_*.json")))
assert rawfiles, "missing arbeitnow/remotive raw json"
raw = json.loads(pathlib.Path(rawfiles[-1]).read_text(encoding="utf-8"))
jobs = raw.get("jobs", [])
clean = []
for j in jobs:
    desc = strip_html(j.get("description", ""))
    text = " ".join([j.get("title", ""), " ".join(j.get("tags", []) or []), desc])
    pub = (j.get("publication_date") or "")[:10]
    clean.append({
        "id": j.get("id", ""), "title": j.get("title", ""), "company_name": j.get("company_name", ""),
        "category": j.get("category", ""), "job_type": j.get("job_type", ""),
        "publication_date": pub, "month": pub[:7],
        "candidate_required_location": j.get("candidate_required_location", ""),
        "tags": ";".join(j.get("tags", []) or []), "url": j.get("url", ""),
        "flag_genai": int(bool(GENAI_RE.search(text))),
        "flag_ai_ml": int(bool(AIML_RE.search(text))),
        "flag_degree": int(bool(DEGREE_RE.search(text))),
        "flag_senior": int(bool(SENIOR_RE.search(j.get("title", "") + " " + desc[:400]))),
        "flag_junior": int(bool(JUNIOR_RE.search(j.get("title", "") + " " + desc[:400]))),
        "desc_word_count": len(desc.split()),
    })
write_csv(PROC / "remotive_jobs_clean.csv", list(clean[0].keys()) if clean else ["id"], clean)

n = len(clean)
def pct(k): return round(100.0 * sum(r[k] for r in clean) / n, 2) if n else 0.0
summary = [{"metric": "n_jobs", "value": n},
           {"metric": "pct_genai_mentions", "value": pct("flag_genai")},
           {"metric": "pct_ai_ml_mentions", "value": pct("flag_ai_ml")},
           {"metric": "pct_degree_mentions", "value": pct("flag_degree")},
           {"metric": "pct_senior_title_or_intro", "value": pct("flag_senior")},
           {"metric": "pct_junior_title_or_intro", "value": pct("flag_junior")}]
write_csv(TAB / "remotive_summary.csv", ["metric", "value"], summary)

bymonth = collections.defaultdict(list)
for r in clean: bymonth[r["month"]].append(r)
bmrows = []
for m in sorted(bymonth):
    g = bymonth[m]
    bmrows.append({"month": m, "n": len(g), "n_genai": sum(x["flag_genai"] for x in g),
                   "pct_genai": round(100 * sum(x["flag_genai"] for x in g) / len(g), 2),
                   "pct_degree": round(100 * sum(x["flag_degree"] for x in g) / len(g), 2)})
write_csv(TAB / "remotive_by_month.csv", ["month", "n", "n_genai", "pct_genai", "pct_degree"], bmrows)

# GenAI x degree crosstab + chi-square (df=1, p via erfc) — descriptive only
def cell(genai, degree): return sum(1 for r in clean if r["flag_genai"] == genai and r["flag_degree"] == degree)
a, b, c, d = cell(1, 1), cell(1, 0), cell(0, 1), cell(0, 0)
N = a + b + c + d
chi2 = (N * (a * d - b * c) ** 2) / (((a + b) * (c + d) * (a + c) * (b + d)) or 1)
pval = math.erfc(math.sqrt(chi2 / 2))
from fractions import Fraction
def fr(x, y): return round(100.0 * x / y, 2) if y else 0.0
ct = [{"group": "genai_mentions", "n": a + b, "pct_degree": fr(a, a + b)},
      {"group": "no_genai_mentions", "n": c + d, "pct_degree": fr(c, c + d)},
      {"group": "chi2_df1", "n": "", "pct_degree": round(chi2, 4)},
      {"group": "p_value_chi2", "n": "", "pct_degree": pval}]
write_csv(TAB / "remotive_genai_x_degree.csv", ["group", "n", "pct_degree"], ct)

tagc = collections.Counter()
for r in clean:
    for t in [x.strip() for x in r["tags"].split(";") if x.strip()]: tagc[t.lower()] += 1
write_csv(TAB / "remotive_top_tags.csv", ["tag", "n_jobs"],
          [{"tag": t, "n_jobs": c} for t, c in tagc.most_common(40)])

# ---------- B) O*NET proxy ----------
occpath = RAW / "onet31_occupation_data.csv"; taskpath = RAW / "onet31_task_statements.csv"
occs = {}
with open(occpath, encoding="utf-8", errors="replace", newline="") as f:
    for row in csv.DictReader(f):
        code = (row.get("O*NET-SOC Code") or "").strip()
        if code: occs[code] = (row.get("Title") or "").strip()
# codifiability markers: explicit-rule / routine-processing language (exploratory proxy, NOT a validated exposure index)
MARKERS = [r"\broutine\b", r"\bfollow(ing)? (established |standard |defined )?procedures?\b", r"\bstandard(ized)? (procedures?|methods?|guidelines?)\b",
           r"\benter(ing)? (data|information)\b", r"\bprocess(ing)? (data|transactions?|information)\b", r"\baccording to (established|standard|written|provided)\b",
           r"\bmenu(-| )driven\b", r"\bhousekeeping\b"]
MRE = [re.compile(p, re.I) for p in MARKERS]
tasks = collections.defaultdict(list)
with open(taskpath, encoding="utf-8", errors="replace", newline="") as f:
    for row in csv.DictReader(f):
        code = (row.get("O*NET-SOC Code") or "").strip()
        task = (row.get("Task") or "").strip()
        if code and task: tasks[code].append(task)

def is_it(code, title):
    return code.startswith("15-12") or code.startswith("15-20") or any(k in title.lower() for k in ["software develop", "computer systems", "information security", "data scientist", "network architect", "computer network", "web develop"])

itrows = []
for code, title in sorted(occs.items()):
    if not is_it(code, title): continue
    ts = tasks.get(code, [])
    if not ts: continue
    marked = sum(1 for t in ts if any(r.search(t) for r in MRE))
    itrows.append({"onet_soc_code": code, "title": title, "n_tasks": len(ts), "n_tasks_with_codifiability_marker": marked,
                   "pct_tasks_with_marker": round(100.0 * marked / len(ts), 2)})
itrows.sort(key=lambda r: r["pct_tasks_with_marker"], reverse=True)
write_csv(PROC / "onet_it_occupations.csv", ["onet_soc_code", "title", "n_tasks", "n_tasks_with_codifiability_marker", "pct_tasks_with_marker"], itrows)
write_csv(TAB / "onet_it_proxy.csv", ["onet_soc_code", "title", "n_tasks", "n_tasks_with_codifiability_marker", "pct_tasks_with_marker"], itrows)

log = [f"jobs_raw={rawfiles[-1]} n={n} pct_genai={pct('flag_genai')} pct_degree={pct('flag_degree')}",
       f"crosstab genai&degree a={a} b={b} c={c} d={d} chi2={chi2:.4f} p={pval:.6g}",
       f"onet_it_occupations={len(itrows)} total_occupations={len(occs)}"]
(LOGD / "analysis.log").write_text("\n".join(log), encoding="utf-8")
print("\n".join(log))
print("IT occupations:", [(r["onet_soc_code"], r["title"][:38], r["pct_tasks_with_marker"]) for r in itrows])
