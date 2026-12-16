# Cách chạy lại pipeline Bước 5

Từ thư mục đề tài, trên Windows (PowerShell):

```powershell
py -X utf8 -B 05_code\01_collect_arbeitnow.py
py -X utf8 -B 05_code\02_collect_onet.py
py -X utf8 -B 05_code\03_analysis.py
py -X utf8 -B 05_code\04_figures.py
```

- `01_collect_arbeitnow.py`: gọi Arbeitnow public API (trang 1-3, khử trùng theo slug), lưu raw
  JSON theo ngày vào `04_data/raw/`, log vào `07_results/logs/`. Đây là nguồn thay thế đã được
  duyệt bổ sung sau khi Remotive trả HTTP 526 (xem `00_admin/approvals.md` và `sources.csv`).
  File `01_collect_remotive.py` cũ giữ lại làm vết thử thất bại, không chạy trong pipeline.
- `02_collect_onet.py`: tải 2 CSV O*NET 31.1 từ trang danh mục chính thức vào `04_data/raw/`.
- `03_analysis.py`: chỉ đọc raw, ghi `04_data/processed/` và `07_results/tables/`.
- `04_figures.py`: đọc bảng kết quả, xuất PNG vào `06_figures/` và ghi `figure-index.csv`.

Thư viện: xem `requirements.txt` (matplotlib; còn lại dùng thư viện chuẩn). Không sửa tay dữ liệu
trong raw/processed/results; mọi con số trong bài đầy đủ phải truy ngược về bảng/log ở đây.
