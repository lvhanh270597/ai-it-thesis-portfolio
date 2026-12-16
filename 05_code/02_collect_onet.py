# -*- coding: utf-8 -*-
"""Step 5 (approved scope): download O*NET 31.1 individual CSVs from official listing.
URLs taken from https://www.onetcenter.org/database.html (checked 15/12/2026).
O*NET Database: Creative Commons licensed (see license_db.html)."""
import urllib.request, pathlib, datetime, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUTDIR = ROOT / "04_data" / "raw"
LOGDIR = ROOT / "07_results" / "logs"
UA = "deep-research-AI-IT/1.0 (academic research; contact hanhlv270597@gmail.com)"
FILES = {
    "onet31_occupation_data.csv": "https://www.onetcenter.org/dl_files/database/db_31_1_csv/occupation_data.csv",
    "onet31_task_statements.csv": "https://www.onetcenter.org/dl_files/database/db_31_1_csv/task_statements.csv",
}

def main():
    OUTDIR.mkdir(parents=True, exist_ok=True); LOGDIR.mkdir(parents=True, exist_ok=True)
    lines = [f"retrieved_at={datetime.datetime.now().astimezone().isoformat()}"]
    for name, url in FILES.items():
        dest = OUTDIR / name
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=300) as r:
            data = r.read()
        dest.write_bytes(data)
        header = data.decode("utf-8", errors="replace").splitlines()[0][:300]
        nlines = data.decode("utf-8", errors="replace").count("\n")
        lines.append(f"{name} url={url} bytes={len(data)} lines~{nlines} header={header}")
        print(name, len(data), header[:160])
    (LOGDIR / "onet_collect.log").write_text("\n".join(lines), encoding="utf-8")
    return 0

if __name__ == "__main__":
    sys.exit(main())
