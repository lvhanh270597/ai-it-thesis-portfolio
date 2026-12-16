# -*- coding: utf-8 -*-
"""Step 5 (approved scope): collect public Remotive API jobs (software-development).
Transparent UA, single category, no personal data. Raw JSON saved immutable by date."""
import json, urllib.request, urllib.parse, pathlib, datetime, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUTDIR = ROOT / "04_data" / "raw"
LOGDIR = ROOT / "07_results" / "logs"
UA = "deep-research-AI-IT/1.0 (academic research; contact hanhlv270597@gmail.com)"
BASE = "https://remotive.io/api/remote-jobs"
CATEGORIES = ["software-development"]

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.status, json.loads(r.read().decode("utf-8"))

def main():
    OUTDIR.mkdir(parents=True, exist_ok=True); LOGDIR.mkdir(parents=True, exist_ok=True)
    today = datetime.date.today().isoformat()
    meta, alljobs = {"retrieved_at": datetime.datetime.now().astimezone().isoformat(), "sources": []}, []
    for cat in CATEGORIES:
        url = BASE + "?" + urllib.parse.urlencode({"category": cat, "limit": 1000})
        try:
            status, data = fetch(url)
        except Exception as e:
            (LOGDIR / "remotive_error.txt").write_text(f"{url}\n{e}\n", encoding="utf-8")
            print("ERROR", url, e); return 3
        jobs = data.get("jobs", []) if isinstance(data, dict) else []
        meta["sources"].append({"url": url, "http_status": status, "category": cat, "job_count_in_response": len(jobs), "job_count_total_field": data.get("job_count") if isinstance(data, dict) else None})
        seen = {j.get("id") for j in alljobs}
        for j in jobs:
            if j.get("id") not in seen: alljobs.append(j); seen.add(j.get("id"))
        print(cat, "status", status, "jobs", len(jobs))
    out = OUTDIR / f"remotive_jobs_{today}.json"
    out.write_text(json.dumps({"meta": meta, "jobs": alljobs}, ensure_ascii=False, indent=1), encoding="utf-8")
    (LOGDIR / "remotive_collect.log").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + f"\nunique_jobs_saved={len(alljobs)}\nfile={out.name}\n", encoding="utf-8")
    print("saved", out, "unique", len(alljobs))
    return 0

if __name__ == "__main__":
    sys.exit(main())
