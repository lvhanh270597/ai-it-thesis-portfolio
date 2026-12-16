# -*- coding: utf-8 -*-
"""Step 5 figures: PNG into 06_figures/ + figure-index.csv registration."""
import csv, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parent.parent
TAB = ROOT / "07_results" / "tables"; FIG = ROOT / "06_figures"
FIG.mkdir(parents=True, exist_ok=True)

def readcsv(p):
    with open(p, encoding="utf-8", newline="") as f: return list(csv.DictReader(f))

idx = []
def reg(fname, data_source, title, meaning):
    idx.append({"figure_file": fname, "script": "05_code/04_figures.py", "data_source": data_source, "title_in_paper": title, "meaning_one_line": meaning})

# Fig 4.1 monthly GenAI share (only months with n>=3 to avoid noise bars)
bm = [r for r in readcsv(TAB / "remotive_by_month.csv") if int(r["n"]) >= 3]
if len(bm) >= 2:
    fig, ax1 = plt.subplots(figsize=(9, 4.2))
    months = [r["month"] for r in bm]; ns = [int(r["n"]) for r in bm]; pc = [float(r["pct_genai"]) for r in bm]; pdg = [float(r["pct_degree"]) for r in bm]
    ax1.bar(months, ns, color="#c9d6e3", label="n jobs (snapshot)")
    ax1.set_ylabel("n jobs"); ax1.tick_params(axis="x", rotation=45)
    ax2 = ax1.twinx()
    ax2.plot(months, pc, color="#b03a2e", marker="o", label="% mentioning GenAI/LLM")
    ax2.plot(months, pdg, color="#2166ac", marker="s", label="% mentioning degree")
    ax2.set_ylabel("% of jobs"); ax2.set_ylim(0, 100)
    ax1.set_title("Job postings snapshot (Arbeitnow, tech board): GenAI and degree mentions by publication month\n(Snapshot bias: listing window only; not a long time series)")
    h1, l1 = ax1.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
    ax1.legend(h1 + h2, l1 + l2, fontsize=8, loc="upper left")
    fig.tight_layout(); fig.savefig(FIG / "hinh-4-1-jobs-genai-by-month.png", dpi=200); plt.close(fig)
    reg("hinh-4-1-jobs-genai-by-month.png", "07_results/tables/remotive_by_month.csv (ngguồn Arbeitnow)", "Hình 4.1", "Tỷ trọng tin tuyển nhắc GenAI/LLM và bằng cấp theo tháng đăng trong snapshot Arbeitnow")

# Fig 4.2 top tags
tags = readcsv(TAB / "remotive_top_tags.csv")[:15]
if tags:
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    labels = [r["tag"] for r in tags][::-1]; vals = [int(r["n_jobs"]) for r in tags][::-1]
    ax.barh(labels, vals, color="#2166ac"); ax.set_xlabel("n jobs with tag"); ax.set_title("Job postings (Arbeitnow tech board): most frequent tags (snapshot)")
    fig.tight_layout(); fig.savefig(FIG / "hinh-4-1-jobs-top-tags.png", dpi=200); plt.close(fig)
    reg("hinh-4-1-jobs-top-tags.png", "07_results/tables/remotive_top_tags.csv (nguồn Arbeitnow)", "Hình 4.1", "15 thẻ xuất hiện nhiều nhất trong snapshot tin tuyển Arbeitnow")

# Fig 4.3 O*NET proxy
it = readcsv(TAB / "onet_it_proxy.csv")
if it:
    fig, ax = plt.subplots(figsize=(9, max(3.2, 0.55 * len(it))))
    labels = [f"{r['title']}" for r in it][::-1]; vals = [float(r["pct_tasks_with_marker"]) for r in it][::-1]
    ax.barh(labels, vals, color="#2e7d6b"); ax.set_xlabel("% tasks with codifiability marker (exploratory proxy)")
    ax.set_title("O*NET 31.1 IT occupations: codifiability-marker share of task statements (proxy, US context)")
    fig.tight_layout(); fig.savefig(FIG / "hinh-4-2-onet-it-codifiability-proxy.png", dpi=200); plt.close(fig)
    reg("hinh-4-2-onet-it-codifiability-proxy.png", "07_results/tables/onet_it_proxy.csv", "Hình 4.2", "Proxy mã hóa được của nhiệm vụ theo nghề IT trong O*NET (chỉ mô tả, bối cảnh Mỹ)")

with open(FIG / "figure-index.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["figure_file", "script", "data_source", "title_in_paper", "meaning_one_line"]); w.writeheader()
    for r in idx: w.writerow(r)
print("figures registered:", [(r["figure_file"], (FIG / r["figure_file"]).exists()) for r in idx])
