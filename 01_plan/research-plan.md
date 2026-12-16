# Kế hoạch nghiên cứu đa khía cạnh — AI sẽ làm thay đổi ngành IT như thế nào?

- Câu hỏi gốc: "AI sẽ làm thay đổi ngành IT như thế nào?"
- Phạm vi đã duyệt ở gate domain (15/12/2026): toàn cầu đối chiếu Việt Nam; 2020-2030 là trọng tâm,
  có nền kinh điển trước 2020 về tự động hóa và nội dung kỹ năng. Lĩnh vực chính: công nghệ thông
  tin và trí tuệ nhân tạo; lĩnh vực phụ: kinh tế lao động số, quản trị công nghệ, giáo dục nghề nghiệp.
- Sản phẩm Bước 2: bảng này + `02_literature/literature-50.csv` (54 nghiên cứu verified) +
  `02_literature/search-log.csv` + script truy vấn/đối chiếu trong `02_literature/`.

## 1. Khía cạnh đời thường (quan sát/thực tiễn — nhãn epistemic: quan sát)

Biểu hiện hằng ngày trong ngành IT toàn cầu và Việt Nam cần ghi nhận bằng quan sát, tài liệu thực
tiễn và (ở Bước 5 nếu được duyệt) phỏng vấn/khảo sát ẩn danh:

- Lập trình viên dùng trợ lý mã (Copilot/ChatGPT...) trong IDE; mã mẫu, test, tài liệu và gỡ lỗi
  thường quy được máy sinh nháp, người duyệt và sửa.
- Kiểm thử, review mã, viết tài liệu kỹ thuật, trả lời ticket hỗ trợ (helpdesk) và trực ca vận hành
  có AI hỗ trợ phân loại, tóm tắt, dự báo sự cố; con người giữ các quyết định rủi ro cao.
- Tuyển dụng và đánh giá: tin tuyển nhấn kỹ năng thực hành với AI, năng lực đọc hiểu/điều khiển mã
  máy sinh, bảo mật và giao tiếp nghiệp vụ; bằng cấp đơn độc giảm sức nặng tín hiệu.
- Đào tạo tại doanh nghiệp/trường: thực tập và đồ án có dùng AI; tranh luận về gian lận học thuật,
  phụ thuộc công cụ, mất cơ hội học nghề từ nhiệm vụ dễ.
- Tác động hằng ngày lên sinh hoạt nghề: tốc độ làm việc và kỳ vọng nộp bài nhanh hơn; áp lực kiểm
  chứng; phân cực trải nghiệm giữa người biết dùng AI hiệu quả và người bị ngập trong đầu ra máy.

Khía cạnh này tạo câu hỏi phụ và biến khảo sát (Bước 5 dự kiến), không dùng để kết luận nhân quả.

## 2. Khía cạnh tâm linh (niềm tin/giá trị/truyền thống — nhãn epistemic: diễn giải giá trị)

Trình bày trung lập, tách khỏi khẳng định thực nghiệm:

- Quan niệm về lao động, nghề nghiệp như ơn gọi và phẩm giá: tự động hóa đặt câu hỏi giá trị của
  công việc lặp lại, ý nghĩa của việc "tự tay làm" trong nghề lập trình và các nghề IT khác.
- Truyền thống sư phạm và triết lý giáo dục Việt Nam (triết lý giáo dục lấy người học làm trung tâm,
  tiếp thu tinh hoa nhân loại) khi AI thay đổi cách học, cách thi và liêm chính học thuật.
- Niềm tin tôn giáo/triết lý về máy móc, trí tuệ máy và giới hạn con người chỉ được ghi nhận như
  hệ quan niệm của chủ thể được hỏi (nếu phỏng vấn ở Bước 5), tuyệt đối không trình bày như bằng
  chứng khoa học và không dùng để kiểm định giả thuyết khoa học.
- Giá trị công bằng, bao hàm và trách nhiệm: phân bổ lợi ích AI giữa người mới và người giàu kinh
  nghiệm, giữa thành thị/nông thôn, giữa lao động có và không có điều kiện tiếp cận công cụ.

## 3. Khía cạnh khoa học (chủ lực — nhãn epistemic: bằng chứng kiểm chứng được)

### 3.1 Chiến lược tìm và chọn 54 nghiên cứu
- Cơ sở dữ liệu/luồng truy vấn (ghi chi tiết trong search-log.csv): OpenAlex (14 truy vấn x 2 cách
  sắp xếp, 570 ứng viên sau khử trùng lặp) làm vòng tìm chính; Crossref đối chiếu DOI hàng loạt
  (58 DOI chọn lọc); Semantic Scholar bổ sung abstract cho 4 bài thiếu; OpenAlex title-search bổ
  sung 2 landmark (Noy & Zhang 2023; Dell'Acqua et al. 2026). UEH: văn bản trên daotao.ueh.edu.vn.
- Tiêu chí chọn: liên quan trực tiếp tới thay đổi ngành IT do AI (nhiệm vụ, kỹ năng, năng suất,
  vận hành, bảo mật, tổ chức); tín hiệu tiêu biểu = trích dẫn cao tại thời điểm truy vấn và/hoặc
  đăng tại tạp chí/hội nghị phản biện uy tín (QJE, Science, JLE, Economic Policy, CCM/CSUR/TOSEM,
  ICSE/FSE, Nature Machine Intelligence...); có mặt nghiên cứu mới trong 10 năm gần nhất làm chủ lực,
  giữ kinh điển nền tảng; đa dạng tác giả/quốc gia/kết quả trái chiều (tăng và giảm năng suất/chất
  lượng, thay thế và bổ sung).
- Tiêu chí loại: không định danh được (tác giả/năm/venue/DOI); trùng lặp bản hội nghị-tạp chí của
  cùng một nghiên cứu (chỉ tính một, ví dụ Brynjolfsson et al. chỉ tính bản QJE 2025); tạp chí săn
  mồi/yếu không có tín hiệu phản biện; DOI đoán sai không đối chiếu được metadata (đã loại 4 DOI:
  xem search-log.csv). Báo cáo OECD được giữ tối đa 3 dòng và ghi nhãn grey literature trong notes.
- Kiểm chứng: mọi dòng verified=true chỉ sau khi Crossref/OpenAlex/Semantic Scholar đối chiếu tối
  thiểu tiêu đề + tác giả + năm; doi_or_url là DOI thật. data_summary/method_summary/key_finding
  chỉ viết từ abstract truy xuất được; chỗ nguyên văn chưa đọc được ghi "(chi tiết theo nguyên văn)".
- Toàn văn hợp pháp: chưa tải PDF ở Bước 2 (chỉ thu metadata + abstract qua API công khai); ở Bước
  6 sẽ lưu bản toàn văn truy cập hợp pháp vào 02_literature/papers/ nếu cần trích sâu.

### 3.2 Nhóm bằng chứng trong bảng 50 (để Chương 2 tổng hợp)
1. Nền tảng nhiệm vụ và thay thế/bổ sung (LIT001-011): Autor-Levy-Murnane; Acemoglu-Restrepo;
   Frey-Osborne; bằng chứng tin tuyển dụng và phơi nhiễm; bằng chứng ngược chiều tại commuting zones.
2. Năng suất GenAI thực nghiệm (LIT012-017): RCT/thực địa/control experiment gồm bằng chứng
   "ngoài frontier" làm giảm chính xác và bằng chứng thực địa sơ bộ tại Microsoft/Accenture.
3. Kỹ thuật phần mềm và lập trình (LIT018-030): Codex; SLR/survey; usability; maintainability RCT
   2 pha (Borg et al.) cho thấy tăng tốc pha 1 không tạo khác biệt maintainability đo được ở pha 2.
4. Vận hành, DevOps/AIOps và bảo mật (LIT031-038): tổng quan AIOps/LLMOps; LLM4Security; XAI dao hai lưỡi.
5. Tổ chức; rủi ro; foundation models (LIT039-045): nghịch lý automation-augmentation; rủi ro xã hội
   của LM; LLMOps; phương pháp NLP trên tin tuyển dụng.
6. Việt Nam (LIT046-052): áp dụng công nghệ cấp doanh nghiệp; đào tạo số; năng lực số học sinh/giảng
   viên; đầu tư giáo dục (IV); phân tích chính sách.
7. Di chuyển nghề nghiệp và cầu đạo đức/quản trị AI (LIT053-054).

### 3.3 Khoảng trống nghiên cứu dự kiến (sẽ kiểm chứng lại ở Chương 2)
- Thiếu nghiên cứu nhân quả cấp doanh nghiệp IT tại Việt Nam về GenAI; bằng chứng Việt Nam chủ yếu
  tương quan (SEM), mô tả chính sách hoặc dữ liệu hộ (VHLSS/HATCH).
- Thiếu đo lường dài hạn: RCT ngắn hạn (bài tập/viết) khác vận hành dự án thật nhiều tháng.
- Thiếu phân rã theo loại nhiệm vụ IT (phát triển mới vs bảo trì vs vận hành vs bảo mật) trong cùng
  một nghiên cứu; thiếu số liệu Việt Nam về tin tuyển dụng IT gắn AI theo năm.

## Câu hỏi phụ / giả thuyết khởi bộ
- RQ1 (nhiệm vụ): AI thay đổi phân bổ nhiệm vụ của nghề IT như thế nào (thay thế/bổ sung/tái tạo)?
- RQ2 (năng suất và chất lượng): hiệu ứng năng suất của trợ lý mã/GenAI điều kiện hóa bởi loại nhiệm
  vụ (trong hay ngoài frontier), kinh nghiệm làm việc và workflow ra sao?
- RQ3 (kỹ năng và tuyển dụng): cầu kỹ năng AI và kỹ năng bổ trợ biến động thế nào; bằng cấp thay
  đổi tín hiệu ra sao tại toàn cầu và Việt Nam?
- RQ4 (vận hành/bảo mật): AIOps/LLM và XAI thay đổi việc làm SRE/DevOps/bảo mật ra sao, với rủi ro gì?
- RQ5 (Việt Nam): rào cản áp dụng và khoảng trống kỹ năng đặc thù Việt Nam so với bằng chứng toàn cầu?
- Giả thuyết khởi bộ (chi tiết ở Chương 3, kiểm định chỉ ở Bước 5-6 sau duyệt): H1 hiệu ứng năng suất
  dương điều kiện theo độ trong-frontier của nhiệm vụ; H2 lợi ích phân bổ ngược theo kinh nghiệm
  (người mới hưởng lợi nhiều hơn); H3 phơi nhiễm AI gắn với dịch chuyển sang nghề có bổ sung cao
  (điều tiết bởi học vấn và tuổi); H4 workflow
  tương thích điều tiết chấp nhận; H5 khoảng cách kỹ năng Việt Nam là điều kiện biên cho ngoại suy.

## Timeline và gate
Bước 1 domain (đã duyệt 15/12/2026) -> Bước 2 bảng 54 nghiên cứu (file này) -> Bước 3 đề cương
>=5000 từ (03_manuscript/00-paper-outline-UEH.md) -> gate REVIEW (người dùng duyệt/sửa/chưa duyệt
trong thread kèm gói duyệt) -> chỉ khi approve tường minh mới Bước 5 thu thập/chạy mô hình ->
Bước 6 điền kết quả và hàm ý chính sách. Không thu dữ liệu và không chạy mô hình trước gate execution.
