# -*- coding: utf-8 -*-
"""Step 5 fallback (approved 15/12/2026): collect Arbeitnow public job-board API.
Supersedes 01_collect_remotive.py after Remotive HTTP 526 (3 retries).
Normalizes items to the common fields consumed by 03_analysis.py.
Transparent UA, pages 1-3, dedupe by slug, no personal data."""
import json, urllib.request, pathlib, datetime, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUTDIR = ROOT / "04_data" / "raw"; LOGDIR = ROOT / "07_results" / "logs"
UA = "deep-research-AI-IT/1.0 (academic research; contact hanhlv270597@gmail.com)"
BASE = "https://www.arbeitnow.com/api/job-board-api"
PAGES = [1, 2, 3]

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return r.status, json.loads(r.read().decode("utf-8"))

def norm(j):
    ca = j.get("created_at")
    if isinstance(ca, (int, float)):
        pub = datetime.datetime.fromtimestamp(ca, tz=datetime.timezone.utc).date().isoformat()
    else:
        pub = str(ca or "")[:10]
    return {
        "id": j.get("slug") or j.get("id") or "",
        "title": j.get("title", ""), "company_name": j.get("company_name", ""),
        "category": "arbeitnow", "job_type": ";".join(j.get("job_types", []) or []),
        "publication_date": pub,
        "candidate_required_location": j.get("location", ""),
        "tags": j.get("tags", []) or [], "url": j.get("url", ""),
        "description": j.get("description", ""),
    }

def main():
    OUTDIR.mkdir(parents=True, exist_ok=True); LOGDIR.mkdir(parents=True, exist_ok=True)
    today = datetime.date.today().isoformat()
    meta = {"retrieved_at": datetime.datetime.now().astimezone().isoformat(), "fallback_reason": "Remotive API HTTP 526 after 3 retries; approved fallback Arbeitnow", "sources": []}
    seen, alljobs = set(), []
    for p in PAGES:
        url = f"{BASE}?page={p}"
        try:
            status, data = fetch(url)
        except Exception as e:
            (LOGDIR / "arbeitnow_error.txt").write_text(f"{url}\n{e}\n", encoding="utf-8")
            print("ERROR", url, e); return 3
        items = data.get("data", []) if isinstance(data, dict) else []
        meta["sources"].append({"url": url, "http_status": status, "page": p, "n_items": len(items)})
        for j in items:
            nj = norm(j)
            if nj["id"] and nj["id"] not in seen:
                seen.add(nj["id"]); alljobs.append(nj)
        print("page", p, "status", status, "items", len(items), "unique_so_far", len(alljobs))
        if not items: break
    out = OUTDIR / f"arbeitnow_jobs_{today}.json"
    out.write_text(json.dumps({"meta": meta, "jobs": alljobs}, ensure_ascii=False, indent=1), encoding="utf-8")
    (LOGDIR / "arbeitnow_collect.log").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + f"\nunique_jobs_saved={len(alljobs)}\nfile={out.name}\n", encoding="utf-8")
    print("saved", out, "unique", len(alljobs))
    return 0

if __name__ == "__main__":
    sys.exit(main())
