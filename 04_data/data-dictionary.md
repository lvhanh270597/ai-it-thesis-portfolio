# Từ điển dữ liệu — Bước 5

## A. Tin tuyển Arbeitnow (`04_data/processed/remotive_jobs_clean.csv`, tên file giữ theo script phân tích)

| Biến | Định nghĩa | Cách đo | Nguồn |
|---|---|---|---|
| id | Định danh tin (slug) | Trường slug của API, khử trùng | Arbeitnow API |
| title, company_name, url | Chức danh, công ty, đường dẫn tin gốc | Nguyên văn API | Arbeitnow API |
| publication_date, month | Ngày/tháng đăng | created_at (epoch UTC) chuyển ngày ISO; month = YYYY-MM | Arbeitnow API |
| candidate_required_location | Địa điểm/yêu cầu ứng viên | Trường location | Arbeitnow API |
| tags | Thẻ kỹ năng/lĩnh vực | Chuỗi tags nối bằng `;` | Arbeitnow API |
| flag_genai | Tin có nhắc GenAI/LLM | Tìm từ khóa (không phân biệt hoa thường) trong title+tags+description đã bỏ HTML: generative ai, genai, llm, large language model, chatgpt, copilot, gpt-4/3, prompt engineering, ai assistant/tools | Suy từ `05_code/03_analysis.py` |
| flag_ai_ml | Tin có nhắc AI/ML nói chung | Từ khóa: artificial intelligence, machine learning, ml, nlp, data science (từ điển hẹp hơn flag_genai; hai cờ không cộng dồn) | Suy từ script |
| flag_degree | Tin có nhắc bằng cấp | bachelor, master's, phd, degree, university degree... | Suy từ script |
| flag_senior / flag_junior | Tín hiệu thâm niên | Từ khóa senior/lead/principal/staff/architect hoặc junior/entry-level/graduate/intern trong title + 400 ký tự đầu mô tả | Heuristic tự chế, độ tin cậy thấp — chỉ mô tả |
| desc_word_count | Độ dài mô tả (từ) | Đếm từ sau khi bỏ HTML | Suy từ script |

Giới hạn bắt buộc ghi kèm mọi số liệu: snapshot một tháng (mọi tin trang 1-3 có created_at tháng
12/2026), board tech/startup của Arbeitnow gồm cả vai trò phi phát triển phần mềm, thẻ do nhà tuyển
dụng tự gắn nên thưa.

## B. O*NET 31.1 (`04_data/processed/onet_it_occupations.csv`)

| Biến | Định nghĩa | Cách đo |
|---|---|---|
| onet_soc_code, title | Mã và tên nghề O*NET-SOC | occupation_data.csv |
| n_tasks | Số mô tả nhiệm vụ của nghề | task_statements.csv |
| n_tasks_with_codifiability_marker | Số nhiệm vụ chứa marker "mã hóa được" | Từ khóa khám phá: routine; follow(ing) procedures; standard procedures/methods/guidelines; enter data/information; process data/transactions; according to established/standard/written; menu-driven; housekeeping |
| pct_tasks_with_marker | Tỷ lệ phần trăm nhiệm vụ có marker | n_tasks_with_codifiability_marker / n_tasks × 100 |

Nghề IT trong mẫu: mã bắt đầu 15-12 hoặc 15-20, hoặc tiêu đề chứa software develop / computer
systems / information security / data scientist / network architect / computer network / web develop.
Proxy này là heuristic tự chế theo tinh thần nhiệm vụ tuần tự có quy tắc tường minh của Autor–Levy–
Murnane (LIT001), KHÔNG phải chỉ số phơi nhiễm đã kiểm chứng (AIOE của Felten et al. LIT009); sàn
marker rất thấp (hầu hết nghề = 0%) cho thấy từ điển từ khóa không phân biệt được nhiệm vụ IT —
giới hạn được báo cáo như kết quả phương pháp, không diễn giải như "nghề không bị phơi nhiễm".

## C. Khảo sát (chưa thu thập)

Chưa có hàng dữ liệu nào. Bộ câu hỏi dự kiến tại `04_data/survey-questionnaire.md`; khi có đáp án
thật được duyệt thu thập, dữ liệu sẽ vào `04_data/raw/` theo ngày và từ điển này sẽ bổ sung biến
thang đo kèm nguồn từng thang.
