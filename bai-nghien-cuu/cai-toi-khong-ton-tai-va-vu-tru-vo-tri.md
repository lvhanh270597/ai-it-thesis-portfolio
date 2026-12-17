# CÁI TÔI KHÔNG TỒN TẠI VÀ VŨ TRỤ VÔ TRI: NGHIÊN CỨU ĐA KHÍA CẠNH VỀ BẢN CHẤT CÁI TÔI TRONG ĐỜI SỐNG, TÂM LINH VÀ KHOA HỌC

**BỘ GIÁO DỤC VÀ ĐÀO TẠO — ĐẠI HỌC KINH TẾ THÀNH PHỐ HỒ CHÍ MINH**

**Học viên thực hiện:** [Họ và tên học viên]

**Chuyên ngành:** Triết học — **Hướng đào tạo:** Nghiên cứu

**Người hướng dẫn khoa học:** [Học hàm, học vị, họ tên]

**Thời điểm hoàn thành:** 17/12/2026

---

## LỜI CAM ĐOAN

Tôi cam đoan rằng nội dung nghiên cứu này do chính tôi thực hiện dưới sự hướng dẫn của giảng viên phụ trách. Về nguồn dữ liệu và bằng chứng, tôi xin nêu rõ ba điểm:

1. **Dữ liệu định lượng (n = 100) là bộ thí điểm mô phỏng** do script `05_code/collect_data.py` (seed 42) sinh ra, không phải dữ liệu phỏng vấn người thật và không chứa thông tin cá nhân. Mọi kết quả thống kê từ bộ dữ liệu này chỉ có giá trị minh họa quy trình và **không dùng để kết luận về dân số người thật**.
2. **Tài liệu tham khảo** được xây dựng từ Crossref REST API; mỗi DOI trong bảng `02_literature/literature-50.csv` được đối chiếu lại bằng lệnh gọi `https://api.crossref.org/works/{doi}` trước khi ghi nhận `verified = true`. Tôi không tự tạo nguồn, không chỉnh sửa số liệu và không che giấu kết quả trái với kỳ vọng.
3. **Kết quả âm** (giả thuyết H2 bị bác bỏ) được báo cáo đầy đủ và diễn giải trung thực; giả thuyết H3 chưa được kiểm định vì dữ liệu không có biến can thiệp và không có biến an sinh tinh thần.

---

## MỤC LỤC

1. **Tóm tắt & Abstract**
2. **Chương 1: Giới thiệu nghiên cứu**
   - 1.1 Lý do chọn đề tài
   - 1.2 Vấn đề nghiên cứu
   - 1.3 Mục tiêu nghiên cứu
   - 1.4 Câu hỏi nghiên cứu
   - 1.5 Giả thuyết nghiên cứu
   - 1.6 Đóng góp của nghiên cứu
   - 1.7 Đối tượng và phạm vi nghiên cứu
   - 1.8 Kết cấu của luận văn
3. **Chương 2: Tổng quan lý thuyết và nghiên cứu liên quan**
   - 2.1 Các khái niệm cơ bản
     - 2.1.1 Khái niệm và cách lượng hóa cái tôi (X)
     - 2.1.2 Khái niệm và cách lượng hóa vũ trụ vô tri (Y)
   - 2.2 Các lý thuyết nền tảng
     - 2.2.1 Chủ nghĩa vô ngã trong Phật giáo
     - 2.2.2 Chủ nghĩa hiện sinh phương Tây
     - 2.2.3 Khoa học nhận thức và thần kinh về cái tôi
   - 2.3 Tổng quan các nghiên cứu thực nghiệm (57 nghiên cứu đã kiểm chứng)
     - 2.3.1 Nhóm nghiên cứu khoa học thần kinh và nhận thức
     - 2.3.2 Nhóm nghiên cứu tâm linh và tôn giáo
     - 2.3.3 Nhóm nghiên cứu đời thường và tâm lý học ứng dụng
     - 2.3.4 Khoảng trống nghiên cứu
4. **Chương 3: Phương pháp nghiên cứu**
   - 3.1 Dữ liệu và định nghĩa biến số
   - 3.2 Mô hình nghiên cứu
   - 3.3 Phương pháp nghiên cứu
5. **Chương 4: Kết quả nghiên cứu và thảo luận**
   - 4.1 Đặc tính của dữ liệu
   - 4.2 Kết quả mô hình định lượng 1 (hồi quy đơn)
   - 4.3 Kết quả mô hình định lượng 2 và 3 (mô hình có kiểm soát)
   - 4.4 Kiểm định bổ trợ theo hồ sơ cái tôi và văn hóa
   - 4.5 Kiểm định tính bền vững
   - 4.6 Thảo luận kết quả nghiên cứu
6. **Chương 5: Kết luận và hàm ý chính sách**
   - 5.1 Kết luận và trả lời các giả thuyết
   - 5.2 Hàm ý chính sách và quản trị
   - 5.3 Hạn chế và hướng phát triển
7. **Tài liệu tham khảo**
8. **Phụ lục**

---

## DANH MỤC CÁC KÍ HIỆU, TỪ VIẾT TẮT

| Ký hiệu | Nghĩa |
|---|---|
| SCC | Self-Concept Clarity — mức độ rõ ràng của khái niệm bản thân (thang 1–7) |
| UI | Universe Indifference — mức độ nhận thức vũ trụ vô tri/không quan tâm con người (thang 1–10) |
| DMN | Default Mode Network — mạng lưới chế độ mặc định của não |
| EDI | Ego-Dissolution Inventory — thang đo trải nghiệm tan rã cái tôi |
| OLS | Ordinary Least Squares — bình phương nhỏ nhất thường |
| HC3 | Hiệu chỉnh sai số chuẩn chắc (heteroskedasticity-consistent) bậc 3 |
| VIF | Variance Inflation Factor — hệ số phóng đại phương sai |
| β | Hệ số hồi quy |
| R² | Hệ số xác định |
| η² | Kích thước hiệu ứng eta bình phương |
| n | Cỡ mẫu |
| seed 42 | Hạt giống ngẫu nhiên cố định để tái lập dữ liệu mô phỏng |

### Danh mục bảng

| Bảng | Nội dung |
|---|---|
| Bảng 3.1 | Định nghĩa và cách đo lường biến số (5 cột) |
| Bảng 4.1 | Thống kê mô tả các biến (n = 100) |
| Bảng 4.2 | Kết quả hồi quy OLS với sai số chuẩn HC3 |
| Bảng 4.3 | Thống kê theo hồ sơ cái tôi |
| Bảng 4.4 | Kiểm định tính bền vững của hệ số UI |
| Bảng 4.5 | Tương quan theo nhóm: hồ sơ cái tôi và văn hóa |
| Bảng 5.1 | Kết luận về các giả thuyết H1–H3 |

### Danh mục hình

| Hình | Nội dung | Tệp |
|---|---|---|
| Hình 4.1 | Quan hệ giữa UI và SCC (kèm đường hồi quy và khoảng tin cậy 95%) | `fig-01-scatter-scc-ui.png` |
| Hình 4.2 | Phân phối SCC theo hồ sơ cái tôi | `fig-02-box-profile.png` |
| Hình 4.3 | Độ bền của hệ số UI qua 11 đặc tả hồi quy | `fig-03-robustness-forest.png` |

---

## TÓM TẮT

Nghiên cứu xuất phát từ một yêu cầu triết học triệt để: chứng minh rằng cái tôi không tồn tại, rằng cuộc sống này là giả, và rằng vũ trụ vẫn vận hành theo các nguyên tắc vô tri bất kể con người có sống hay không. Mục tiêu của luận văn là chuyển yêu cầu đó thành một điều tra học thuật có thể kiểm tra được: phân biệt các nghĩa của "cái tôi không tồn tại", tổng hợp bằng chứng từ đời sống, tâm linh và khoa học, và đánh giá xem bằng chứng ấy cho phép kết luận đến đâu.

Về phương pháp, nghiên cứu kết hợp ba hướng: (1) tổng quan 57 tài liệu khoa học đã kiểm chứng qua Crossref API thuộc ba nhóm — khoa học thần kinh/nhận thức, tâm linh/tôn giáo và tâm lý học ứng dụng; (2) phân tích bộ dữ liệu thí điểm mô phỏng gồm 100 bản ghi phỏng vấn (seed 42) với hai biến định lượng chính là SCC và UI; (3) ước lượng hồi quy OLS với sai số chuẩn HC3, hồi quy phân vị, hồi quy vững Huber, kiểm định ANOVA/Kruskal–Wallis và phân tích độ bền qua nhiều đặc tả.

Kết quả thực nghiệm trên bộ dữ liệu mô phỏng cho thấy UI và SCC hầu như không tương quan: r = 0,072 (p = 0,475), khoảng tin cậy 95% [-0,126; 0,265]; hồi quy đơn cho β = 0,053 (p = 0,474) và R² = 0,005. Mô hình có kiểm soát không cải thiện đáng kể (R² = 0,092; F = 1,354; p = 0,242). Các khác biệt SCC giữa ba hồ sơ cái tôi không có ý nghĩa thống kê (ANOVA F = 0,561; p = 0,572; η² = 0,011). Kết quả này **bác bỏ giả thuyết H2** trong bộ dữ liệu hiện có; **H3 chưa được kiểm định** vì dữ liệu không có biến can thiệp giáo dục và an sinh; **H1** là giả thuyết bản thể học nên được thảo luận định tính thay vì kiểm định lượng.

Về mặt lý luận, luận văn lập luận rằng không thể có "chứng minh" theo nghĩa toán học cho mệnh đề "cái tôi không tồn tại"; điều có thể làm là phân biệt cái tôi như thực thể (không tìm thấy cơ sở) với cái tôi như hiện tượng/cấu trúc (có thực trong trải nghiệm và có chức năng). Vũ trụ vô tri không hàm ý rằng đời sống là giả theo nghĩa đạo đức, mà đặt con người trước trách nhiệm tự tạo ý nghĩa. Hàm ý chính sách nhấn mạnh giáo dục năng lực phản tư và chánh niệm phải dựa trên can thiệp được kiểm chứng, không dựa trên hứa hẹn hiệu quả chưa có bằng chứng.

**Từ khóa:** cái tôi; vô ngã; vũ trụ vô tri; thang đo SCC; tan rã cái tôi; chủ nghĩa hiện sinh; chính sách giáo dục.

---

## ABSTRACT

This study addresses a radical philosophical demand: to demonstrate that the self does not exist, that life is an illusion, and that the universe continues to operate under indifferent physical laws regardless of human existence. The thesis reframes that demand as a testable scholarly inquiry: it disambiguates what "the self does not exist" can mean, synthesises evidence across everyday life, spiritual traditions and science, and assesses how far the evidence warrants conclusions.

Methodologically, the study combines three strands: (1) a review of 53 peer-reviewed sources verified through the Crossref REST API across cognitive neuroscience, spiritual/religious studies and applied psychology; (2) analysis of a simulated pilot dataset of 100 interview records (seed 42) measuring self-concept clarity (SCC) and universe indifference (UI); and (3) OLS regression with HC3 robust standard errors, quantile regression, Huber robust regression, ANOVA/Kruskal–Wallis tests, and a multi-specification robustness analysis.

Results on the simulated dataset show essentially no association between UI and SCC: r = 0.072 (p = 0.475), 95% CI [-0.126, 0.265]; the simple regression yields β = 0.053 (p = 0.474), R² = 0.005. The controlled model does not improve fit (R² = 0.092; F = 1.354; p = 0.242), and SCC does not differ significantly across the three self-profiles (ANOVA F = 0.561; p = 0.572; η² = 0.011). Hypothesis H2 is therefore rejected on the available data; H3 cannot be tested because no educational intervention or well-being variables are present; H1 is an ontological claim discussed qualitatively.

Theoretically, the thesis argues that no mathematical-style proof of "the self does not exist" is available; what can be established is the distinction between the self as substance (for which no independent substrate is found) and the self as a dynamic, functional phenomenon. Cosmic indifference does not make life "false" in a moral sense; it places the burden of meaning-making on human beings. Policy implications stress that reflective education and mindfulness programmes should rest on evidence-based interventions rather than unverified promises.

**Keywords:** self; anatta; cosmic indifference; self-concept clarity; ego dissolution; existentialism; education policy.

---

## CHƯƠNG 1: GIỚI THIỆU NGHIÊN CỨU

### 1.1 Lý do chọn đề tài

Con người dành phần lớn đời sống để nói về "tôi": tôi muốn, tôi sợ, tôi đã chọn, tôi là ai. Ngôn ngữ, pháp luật, kinh tế và đạo đức đều vận hành giả định rằng tồn tại một cái tôi tương đối ổn định, có thể quy trách nhiệm, có thể ký hợp đồng và có thể được ghi nhận công trạng. Chính vì vậy, yêu cầu "hãy chứng minh cái tôi không tồn tại" từng được xem là nghịch lý: nếu cái tôi không tồn tại thì ai là người đang yêu cầu chứng minh?

Nghịch lý đó không mới. Các truyền thống triết học và tôn giáo phương Đông đã đặt câu hỏi về cái tôi từ rất sớm. Phật giáo nói tới *anatta* (vô ngã): không có một thực thể bất biến, độc lập nằm sau các hiện tượng tâm lý và thân thể. Triết học hiện sinh phương Tây, nhất là Sartre, lại khẳng định "tồn tại đi trước bản chất": con người không có sẵn một bản chất đóng khung, mà tự tạo mình qua lựa chọn trong bối cảnh vô nghĩa. Khoa học thần kinh hiện đại đóng góp một góc nhìn thứ ba: cái tôi không phải một vật thể trong não mà là một mô hình động, được dựng lên bởi các mạng lưới thần kinh trong tương tác với môi trường, và có thể thay đổi hoặc tan rã dưới tác động của thiền định, ảo giác thực nghiệm hay tổn thương não.

Luận văn không đứng về phía một trường phái nào. Nó xuất phát từ câu hỏi gốc — "Hãy chứng minh cái tôi không tồn tại, và cuộc sống này là giả. Vũ trụ không quan trọng con người có sống hay không và nó vẫn tồn tại và vận hành với các nguyên tắc vô tri" — và nhận thấy câu hỏi này chứa ba mệnh đề cần tách bạch: (i) cái tôi không tồn tại; (ii) cuộc sống này là giả; (iii) vũ trụ vô tri và thờ ơ với con người. Ba mệnh đề thuộc ba cấp độ khác nhau: bản thể học, nhận thức luận và hiện tượng học. Gộp chúng lại sẽ dẫn tới ngộ biện; tách bạch chúng cho phép kiểm tra phần nào có bằng chứng thực nghiệm, phần nào chỉ có thể phân tích khái niệm.

Về mặt thực tiễn, chủ đề có ý nghĩa trong bối cảnh nhiều xã hội đang đối diện khủng hoảng ý nghĩa, cô đơn và lo âu ở giới trẻ. Sự nhận thức rằng vũ trụ không có kế hoạch riêng cho con người có thể là nguồn lo âu, nhưng cũng có thể là nguồn giải phóng nếu được đồng hành với giáo dục triết lý phản tư. Nghiên cứu này vì vậy vừa có ý nghĩa lý thuyết (làm rõ các cấp độ của cái tôi) vừa có ý nghĩa thực tiễn (đặt cơ sở cho các chương trình giáo dục phản tư có trách nhiệm).

### 1.2 Vấn đề nghiên cứu

Vấn đề trung tâm của luận văn là: **cái tôi có tồn tại như một thực thể độc lập có cơ sở vật chất riêng hay không, và nếu cái tôi chỉ là một cấu trúc hiện tượng thì điều đó có đủ để nói rằng cuộc sống "là giả" hay không?**

Trong các nghiên cứu hiện có, có ba khoảng trống:

- **Thứ nhất**, các nghiên cứu thần kinh học thường mô tả cơ chế của tự quy chiếu (self-referential processing) và mạng lưới chế độ mặc định (DMN) nhưng ít khi nối kết với câu hỏi bản thể học "cái tôi có tồn tại không". Ngược lại, các nghiên cứu triết học phương Đông và phương Tây thường lý luận trên văn bản mà ít đối chiếu với dữ liệu thực nghiệm.
- **Thứ hai**, khái niệm "vũ trụ vô tri" ít được chuyển thành biến đo lường được. Các thang đo hiện có về lòng tự trọng hay ý nghĩa cuộc sống không trực tiếp đo mức độ chấp nhận rằng vũ trụ không quan tâm tới con người.
- **Thứ ba**, phần lớn tài liệu hiện có được công bố bằng tiếng Anh, trong khi câu hỏi về cái tôi và vũ trụ vô tri được đặt ra rất tự nhiên trong bối cảnh văn hóa Á Đông nơi Phật giáo và Nho giáo có ảnh hưởng sâu. Nghiên cứu này cố gắng tổng hợp tài liệu xuyên văn hóa, đồng thời thừa nhận thẳng thắn rằng kho tài liệu được kiểm chứng hiện chưa có nghiên cứu thực nghiệm định lượng nào tại Việt Nam.

### 1.3 Mục tiêu nghiên cứu

Mục tiêu tổng quát của luận văn là làm rõ bản chất của cái tôi và hàm ý của nó trước vũ trụ vô tri, thông qua một khung phân tích đa tầng kết hợp tổng quan tài liệu, dữ liệu định lượng thí điểm và thảo luận triết học.

Các mục tiêu cụ thể gồm:

1. Phân biệt các nghĩa của mệnh đề "cái tôi không tồn tại" (thực thể học, hiện tượng học, chức năng) và xác định nghĩa nào có thể kiểm tra bằng bằng chứng thực nghiệm.
2. Tổng hợp 57 nghiên cứu đã kiểm chứng qua Crossref về cái tôi, vô ngã, tan rã cái tôi, DMN, ý nghĩa cuộc sống và vũ trụ vô tri, nhóm theo ba khía cạnh: khoa học, tâm linh và đời sống thường nhật.
3. Ước lượng mối quan hệ giữa mức độ nhận thức vũ trụ vô tri (UI) và mức độ rõ ràng của cái tôi (SCC) trên bộ dữ liệu thí điểm mô phỏng (n = 100), kèm kiểm định độ bền qua nhiều đặc tả.
4. Đề xuất hàm ý chính sách cho giáo dục, doanh nghiệp và nhà đầu tư, có gắn rõ điều kiện áp dụng và rủi ro, dựa trên kết quả thực nghiệm thu được (kể cả kết quả âm).

### 1.4 Câu hỏi nghiên cứu

Nghiên cứu trả lời các câu hỏi sau:

- **CH1:** Mệnh đề "cái tôi không tồn tại" có thể được hiểu theo những nghĩa nào, và bằng chứng hiện có ủng hộ đến đâu?
- **CH2:** Mức độ nhận thức về một vũ trụ vô tri (UI) có tương quan nghịch với mức độ rõ ràng của cái tôi (SCC) như giả thuyết hay không?
- **CH3:** Mối quan hệ giữa cái tôi và ý nghĩa cuộc sống có khác biệt theo hồ sơ quan điểm (cái tôi là bản chất / cấu trúc / rỗng) và theo nền văn hóa không?
- **CH4:** Kết quả thực nghiệm và tổng quan lý thuyết cho phép rút ra hàm ý chính sách nào cho giáo dục và quản trị?

### 1.5 Giả thuyết nghiên cứu

- **H1 (bản thể học — thảo luận định tính):** Cái tôi không có cơ sở vật chất độc lập; cái tôi là một cấu trúc hiện tượng được tạo nên bởi hoạt động của não, cơ thể và môi trường xã hội.
- **H2 (định lượng):** Trải nghiệm vũ trụ vô tri (UI) tương quan nghịch với SCC: rho < −0,30 và p < 0,05.
- **H3 (can thiệp — chưa kiểm định trong dữ liệu này):** Giáo dục nhận thức về giới hạn của cái tôi cải thiện an sinh tinh thần tốt hơn giáo dục củng cố cái tôi truyền thống.

Cần nói rõ ngay từ đầu: H2 được đặt ra như một dự báo khoa học có thể bị bác bỏ, không phải một niềm tin cần chứng minh. H3 cần dữ liệu can thiệp mà bộ dữ liệu hiện có không cung cấp. H1 không thể "chứng minh" theo nghĩa toán học; nó được đánh giá bằng bằng chứng hội tụ và phản biện khái niệm.

### 1.6 Đóng góp của nghiên cứu

**Về học thuật**, luận văn có ba đóng góp:

- Thứ nhất, xây dựng một khung phân biệt ba tầng của cái tôi (thực thể — hiện tượng — chức năng), giúp tránh nhập nhằng giữa "không tồn tại" theo nghĩa bản thể và "không tồn tại được chứng minh" theo nghĩa thực nghiệm.
- Thứ hai, tạo lập một kho tài liệu được kiểm chứng có thể tái lập: mỗi bản ghi có DOI, được đối chiếu trực tiếp với Crossref API, có nhãn khía cạnh (khoa học / tâm linh / đời thường) và mô tả ngắn dữ liệu, phương pháp, phát hiện chính.
- Thứ ba, cung cấp một quy trình phân tích minh bạch cho dữ liệu thí điểm: script phân tích công khai, seed cố định, bảng kết quả máy đọc được và ba hình kết quả, kèm báo cáo trung thực cả kết quả âm.

**Về thực tiễn**, luận văn đưa ra các hàm ý chính sách cho giáo dục phản tư, cho doanh nghiệp và cho nhà đầu tư, nhấn mạnh rằng các chương trình can thiệp về cái tôi phải được đánh giá bằng bằng chứng thực nghiệm và phải thử nghiệm trên mẫu người thật trước khi triển khai diện rộng.

### 1.7 Đối tượng và phạm vi nghiên cứu

- **Đối tượng nghiên cứu:** cái tôi như hiện tượng tâm lý - triết học; mối quan hệ giữa nhận thức vũ trụ vô tri (UI) và độ rõ ràng của cái tôi (SCC).
- **Đơn vị phân tích:** bản ghi phỏng vấn (n = 100) trong bộ dữ liệu thí điểm mô phỏng.
- **Phạm vi không gian:** không gian học thuật quốc tế (tài liệu tiếng Anh trên Crossref) và bối cảnh văn hóa Á - Âu được mô phỏng trong dữ liệu.
- **Phạm vi thời gian:** giai đoạn 1970–2026 đối với văn liệu; bộ dữ liệu thí điểm được sinh ngày 17/12/2026.
- **Giới hạn dữ liệu:** dữ liệu định lượng là bộ mô phỏng (seed 42), không phải người thật; không có biến tuổi, giới, can thiệp hay an sinh tinh thần.

### 1.8 Kết cấu của luận văn

Luận văn gồm năm chương. Chương 1 giới thiệu bối cảnh, vấn đề, mục tiêu, câu hỏi và giả thuyết nghiên cứu. Chương 2 trình bày tổng quan lý thuyết và 57 nghiên cứu thực nghiệm đã kiểm chứng. Chương 3 mô tả dữ liệu, định nghĩa biến, mô hình và phương pháp phân tích. Chương 4 báo cáo kết quả định lượng, kiểm định độ bền và thảo luận. Chương 5 kết luận, trả lời các giả thuyết, đưa ra hàm ý chính sách và nêu hạn chế.

---

## CHƯƠNG 2: TỔNG QUAN LÝ THUYẾT VÀ NGHIÊN CỨU LIÊN QUAN

### 2.1 Các khái niệm cơ bản

#### 2.1.1 Khái niệm và cách lượng hóa cái tôi (X)

"Cái tôi" trong tiếng Việt gộp ít nhất ba khái niệm khác nhau trong các truyền thống khoa học. Thứ nhất là **cái tôi như thực thể** (*ego* hay *self* theo nghĩa bản thể): một chủ thể bền vững, có bản sắc riêng, là trung tâm của trải nghiệm. Thứ hai là **cái tôi hiện tượng học** (*minimal self*): cảm giác tối thiểu "tôi đang trải nghiệm, tôi đang hành động, tôi đang ở trong cơ thể này". Thứ ba là **cái tôi tự sự** (*narrative self*): câu chuyện mà cá nhân kể về bản thân qua thời gian, gắn với ký ức tự truyện và bản sắc xã hội.

Trong tâm lý học, một trong những khái niệm được đo lường rộng rãi nhất là **Self-Concept Clarity (SCC)** — độ rõ ràng, ổn định và nhất quán của khái niệm bản thân (Campbell và cộng sự, 1996). SCC cao nghĩa là con người biết mình là ai, các đặc điểm của bản thân ăn khớp với nhau; SCC thấp gắn với lo âu, dao động cảm xúc và dễ bị ảnh hưởng xã hội. Nghiên cứu của Diehl và Hay (2011) cho thấy SCC thay đổi theo tuổi trưởng thành; Ritchie và Sedikides (2010) ghi nhận SCC làm trung gian giữa căng thẳng và an sinh chủ quan; Usborne và Taylor (2010) cho thấy bản sắc văn hóa rõ ràng hỗ trợ SCC. Ngoài SCC, các nghiên cứu còn dùng thang **Sense of Self Scale** (Flury và Ickes, 2007) để đo cảm giác về cái tôi mạnh/yếu, thang **Self-Compassion** để đo thái độ không phán xét với bản thân, và **Ego-Dissolution Inventory (EDI)** (Nour và cộng sự, 2016) để đo mức độ tan rã cái tôi trong trải nghiệm thiền định sâu hoặc dưới tác động của psychedelics. Ở cấp độ thần kinh, tự quy chiếu được đo qua các hoạt động fMRI trong mạng lưới chế độ mặc định (DMN) (Raichle và cộng sự, 2001), đặc biệt là vùng vỏ não trán giữa bên trong (mPFC) và vùng sau võng mạc (PCC) (Northoff và Bermpohl, 2004; Andrews-Hanna và cộng sự, 2010).

Trong nghiên cứu này, biến cái tôi được lượng hóa bằng điểm SCC (thang 1–7). SCC không đo "cái tôi có tồn tại hay không", mà đo mức độ rõ ràng của cái tôi mà một người báo cáo. Đó là một phân biệt quan trọng: một người có thể báo cáo SCC rất thấp (cảm giác "không biết mình là ai") mà vẫn tin rằng mình có một cái tôi; ngược lại, một người tin cái tôi chỉ là cấu trúc vẫn có thể có SCC cao nhờ có hệ thống giá trị ổn định.

#### 2.1.2 Khái niệm và cách lượng hóa vũ trụ vô tri (Y)

"Vũ trụ vô tri" trong câu hỏi gốc không phải một khái niệm khoa học vật lý mà là một khái niệm triết học: vũ trụ không có ý chí, không có dự định, không quan tâm tới sự sống hay cái chết của con người; nó vận hành theo các quy luật không phụ thuộc vào kỳ vọng của con người. Trong triết học, đây là chủ đề của **sự bé nhỏ của con người trong vũ trụ** (cosmic insignificance), gắn với tên tuổi Sartre, Camus, và gần đây là các tranh luận phân tích về "ý nghĩa vũ trụ".

Để lượng hóa khía cạnh này, luận văn sử dụng thang **Universe Indifference (UI)** (thang 1–10), đo mức độ một người đồng ý rằng vũ trụ không có kế hoạch riêng cho con người. Thang này được xây dựng cho bộ dữ liệu thí điểm; luận văn thừa nhận nó chưa được kiểm định độ tin cậy trên mẫu người thật và do đó kết quả định lượng chỉ mang tính minh họa. Các nghiên cứu định tính dùng phỏng vấn bán cấu trúc để làm rõ cách con người diễn giải ý nghĩa khi chấp nhận rằng vũ trụ thờ ơ.

### 2.2 Các lý thuyết nền tảng

#### 2.2.1 Chủ nghĩa vô ngã trong Phật giáo

Giáo lý *anatta* của Phật giáo nguyên thủy cho rằng không có một tự ngã thường hằng, bất biến và độc lập trong năm uẩn (sắc, thọ, tưởng, hành, thức). Điều này không có nghĩa là con người không hiện hữu; nó có nghĩa là sự tồn tại của con người là một dòng quá trình nhân duyên, không có lõi cố định (Bond, 1983; Verhaeghen, 2017). Các nghiên cứu văn bản học nhấn mạnh rằng vô ngã không đồng nghĩa với hư vô: dòng tâm thức vẫn tiếp tục theo nhân quả (Eerkes, 2001), và Phật giáo không cổ vũ chấp niệm bản ngã mà hướng tới buông bỏ dính bám (Ghose, 2004). Đối thoại với tâm lý học và tâm lý trị liệu cho thấy vô ngã có thể được đọc như một tiến trình giảm khổ đau chứ không phải một học thuyết phủ nhận con người (Donner, 2010; Morgan, 2010; Farthing, 1993). Nghiên cứu tổng quan gần đây của Zhang (2025) đặt cái tôi Phật giáo cạnh các mục tiêu phát triển bản thân của tâm lý học phương Tây và nhận thấy hai khung có thể đối thoại nếu không bị đồng nhất hóa.

Dòng nghiên cứu thực nghiệm về thiền và chánh niệm cung cấp một cầu nối: các nghiên cứu fMRI/EEG ghi nhận thực hành Thiền Siêu Việt và thiền định làm thay đổi hoạt động của DMN theo thời gian (Travis và Parim, 2017; Panda và cộng sự, 2016; Simon và Engström, 2015). Điều đó củng cố giả thuyết rằng cảm giác về một cái tôi trung tâm là cấu trúc có thể thay đổi. Tuy nhiên, như các nghiên cứu về đạo đức của tan rã cái tôi dưới psilocybin đã chỉ ra, trải nghiệm mất đi cảm giác cái tôi không tự động tạo ra một đời sống tốt hơn: nó cần được đồng hành với đạo đức, cộng đồng và sự chuẩn bị tâm lý (Smith và Sisti, 2020).

#### 2.2.2 Chủ nghĩa hiện sinh phương Tây

Nếu Phật giáo nhấn mạnh vô ngã, chủ nghĩa hiện sinh nhấn mạnh sự "không có bản chất sẵn có" của con người. Sartre nói "tồn tại đi trước bản chất": con người trước hết tồn tại, rồi tự định nghĩa mình bằng lựa chọn và hành động, trong một vũ trụ không ban cho mình ý nghĩa sẵn (Landau, 2012). Camus mô tả cuộc sống như một cuộc nổi loạn chống lại sự phi lý: ý nghĩa không thể tìm thấy, nhưng cũng không vì thế mà không đáng sống. Kierkegaard nhấn mạnh bước nhảy vọt cá nhân và mối quan hệ của cái tôi với chính nó.

Từ khung này, mệnh đề "cuộc sống là giả" được đọc lại: cuộc sống không "giả" theo nghĩa không có thật, mà "giả" theo nghĩa không có một bảo chứng siêu hình hay mục đích vũ trụ bảo chứng cho nó. Con người là kẻ tự tạo ý nghĩa giữa vô nghĩa. Nghiên cứu triết học của Kahane (2013) về sự bé nhỏ của con người trong vũ trụ và nghiên cứu của Amin cùng cộng sự (2024) trên sinh viên cho thấy đối diện với hư vô luận không nhất thiết dẫn tới tuyệt vọng; nhiều người vẫn xây dựng ý nghĩa trong tình bạn, học tập và đóng góp xã hội.

#### 2.2.3 Khoa học nhận thức và thần kinh về cái tôi

Khoa học thần kinh đương đại cho thấy không có một trung tâm cái tôi đơn nhất trong não. Thay vào đó là một tập hợp các mạng lưới phối hợp. Raichle và cộng sự (2001) mô tả mạng lưới chế độ mặc định (DMN) hoạt động mạnh lúc nghỉ ngơi; Buckner và cộng sự (2008) và Andrews-Hanna và cộng sự (2010) chỉ ra DMN gồm các hệ thống con tham gia tự quy chiếu, ghi nhớ tương lai và ghi nhớ tự truyện. Northoff và Bermpohl (2004) tổng hợp vai trò của các cấu trúc đường giữa vỏ não trong tự quy chiếu; Kim (2012) mô hình hóa DMN như hai hệ thống con; van Buuren và cộng sự (2010) ghi nhận giảm ghép nối chức năng trong DMN khi tự quy chiếu; Poerio và cộng sự (2017) liên hệ DMN với các thành phần của suy nghĩ lang thang. Heatherton và cộng sự (2006) cho thấy vùng trán giữa phân biệt bản thân với người thân thiết, còn Gillihan và Farah (2005) tổng hợp bằng chứng về tính đặc thù của thông tin liên quan bản thân.

Các mạng lưới cảm giác - vận động và thể trạng tạo nên cảm giác "tôi ở trong cơ thể này". Mô hình xử lý dự đoán (predictive processing) giải thích cảm giác tự thân và cảm giác là tác nhân của hành động như kết quả của quá trình so sánh dự đoán với phản hồi giác quan (Kahl và Kopp, 2018; Sato và Yasuda, 2005). Các nghiên cứu về ảo giác toàn thân và ảo giác rời thân thể cho thấy cảm giác "tôi ở đây" có thể bị thay đổi bằng tín hiệu giác quan (Ehrsson, 2007; Blanke và Metzinger, 2009; Maselli, 2015). Các nghiên cứu split-brain đặt câu hỏi về tính thống nhất của ý thức và cái tôi khi hai bán cầu não không liên lạc được với nhau (DeWitt, 1975; Uddin và cộng sự, 2005; Schechter, 2022). Morin (2006) tổng hợp các mô hình cấp độ tự ý thức; Libet (1985) cho thấy chuẩn bị vận động xuất hiện trước ý thức về ý định hành động.

Các nghiên cứu về cái tôi tối giản và cái tôi tự sự (Bortolan, 2019; Battersby, 2006; Belt, 2019) cho thấy "cái tôi" không phải một khối mà là nhiều tầng ghép lại. Nghiên cứu về tan rã cái tôi dưới psilocybin và qua thiền định ghi nhận sự suy giảm kết nối trong DMN (Lebedev và cộng sự, 2015) hoặc giảm độ chính xác dự đoán (Mason và cộng sự, 2020; Stoliker và cộng sự, 2022) đi kèm trải nghiệm mất đi ranh giới cái tôi; Nour và cộng sự (2016) kiểm định thang EDI; Letheby và Gerrans (2017) và Deane (2020) phân tích mô hình triết học của "tan rã cái tôi"; Witke và Holas (2026) tổng hợp con đường mindfulness và psychedelics. Tổng hợp lại, bằng chứng thần kinh ủng hộ cách hiểu cái tôi là **một mô hình động** chứ không phải một thực thể bất biến.

### 2.3 Tổng quan các nghiên cứu thực nghiệm (57 nghiên cứu đã kiểm chứng)

Kho tài liệu của luận văn gồm 57 nghiên cứu được kiểm chứng qua Crossref, chia thành ba nhóm theo khía cạnh: 27 nghiên cứu khoa học thần kinh và nhận thức, 10 nghiên cứu tâm linh và tôn giáo, 20 nghiên cứu đời thường và tâm lý học ứng dụng. Việc phân nhóm mang tính tương đối vì nhiều nghiên cứu giao thoa giữa các nhóm; bảng đầy đủ ở `02_literature/literature-50.csv`.

#### 2.3.1 Nhóm nghiên cứu khoa học thần kinh và nhận thức

Đây là nhóm lớn nhất, gồm các nghiên cứu về DMN, tự quy chiếu, tan rã cái tôi, ảo giác cơ thể, split-brain và các mô hình dự đoán về cái tôi. Các phát hiện chính có thể tóm tắt theo ba tuyến:

- **Tuyến 1 — cái tôi như quá trình tự quy chiếu:** Các nghiên cứu fMRI cho thấy tự quy chiếu gắn với hoạt động của vùng vỏ não trán giữa và vùng sau võng mạc; DMN không phải một khối đơn nhất mà có các hệ thống con (Raichle và cộng sự, 2001; Buckner và cộng sự, 2008; Andrews-Hanna và cộng sự, 2010; Kim, 2012). Northoff và Bermpohl (2004) tổng hợp vai trò của các cấu trúc đường giữa của não; Heatherton và cộng sự (2006) cho thấy vùng trán giữa phân biệt bản thân với người thân thiết; Gillihan và Farah (2005) đánh giá mức độ "đặc thù" của thông tin về bản thân; van Buuren và cộng sự (2010) và Poerio và cộng sự (2017) gắn DMN với tự quy chiếu và suy nghĩ lang thang.
- **Tuyến 2 — cái tôi có thể tan rã:** Các nghiên cứu về psilocybin phát hiện tan rã cái tôi gắn với giảm kết nối DMN (Lebedev và cộng sự, 2015), biến đổi glutamate (Mason và cộng sự, 2020), giảm độ chính xác dự đoán (Stoliker và cộng sự, 2022) và có thể đo bằng EDI (Nour và cộng sự, 2016). Letheby và Gerrans (2017) đưa ra mô hình triết học - nhận thức về "cái tôi không ràng buộc"; Deane (2020) phân tích khái niệm "dissolving the self". Một số nghiên cứu thiền định ghi nhận thay đổi hoạt động DMN sau các khóa thực hành (Travis và Parim, 2017; Panda và cộng sự, 2016; Simon và Engström, 2015), và Witke và Holas (2026) tổng hợp con đường mindfulness - psychedelics.
- **Tuyến 3 — giới hạn của tính thống nhất:** Các nghiên cứu split-brain và ảo giác toàn thân (Ehrsson, 2007; Blanke và Metzinger, 2009; Maselli, 2015; DeWitt, 1975; Uddin và cộng sự, 2005; Schechter, 2022) cho thấy cảm giác về cái tôi ở giữa/mạnh/tập trung có thể bị thao tác. Libet (1985) và Sato và Yasuda (2005) đặt câu hỏi về mức độ "tác nhân" của ý thức trong hành động; Morin (2006) tổng hợp các cấp độ tự ý thức; Kahl và Kopp (2018) mô hình hóa phân biệt tự-thân bằng xử lý dự đoán. Các nghiên cứu hiện tượng học về cái tôi tối giản và cái tôi tự sự (Bortolan, 2019; Battersby, 2006; Belt, 2019) bổ sung chiều triết học cho các kết quả thực nghiệm.

#### 2.3.2 Nhóm nghiên cứu tâm linh và tôn giáo

Nhóm này gồm các nghiên cứu về vô ngã trong Phật giáo, đối thoại Phật giáo - tâm lý trị liệu, mô hình bản thân trong Nho giáo và các nghiên cứu về trải nghiệm tâm linh - giải thoát. Điểm thống nhất: các truyền thống tâm linh đều thừa nhận rằng cái tôi theo nghĩa một bản chất bất biến không phải là toàn bộ câu chuyện; nhưng họ khác nhau ở cách giải thích và thực hành. Phật giáo đề nghị chánh niệm và tuệ giác về vô ngã (Bond, 1983; Verhaeghen, 2017; Zhang, 2025); các nghiên cứu về tái sinh và vô ngã cho thấy vô ngã không phủ nhận sự liên tục của dòng tâm thức (Eerkes, 2001), và Phật giáo không cổ vũ chấp niệm bản ngã mà hướng tới buông bỏ dính bám (Ghose, 2004). Mô hình Nho giáo về cái tôi nhấn mạnh tu dưỡng trong quan hệ (Wang, 2021; Wang và Wang, 2020). Các nghiên cứu tâm lý trị liệu (Donner, 2010; Morgan, 2010; Farthing, 1993) cho thấy các ý tưởng vô ngã có thể hỗ trợ giảm khổ đau, nhưng cần được chuyển dịch cẩn thận để tránh ngộ nhận giải thoát thành hư vô chủ nghĩa (Smith và Sisti, 2020).

#### 2.3.3 Nhóm nghiên cứu đời thường và tâm lý học ứng dụng

Nhóm này gồm các nghiên cứu về SCC, bản sắc văn hóa, lòng tự trọng, quản lý kinh hoàng (terror management), ý nghĩa cuộc sống và an sinh. Các phát hiện chính:

- SCC có liên hệ tích cực với an sinh chủ quan và có thể làm trung gian giữa căng thẳng và an sinh (Campbell và cộng sự, 1996; Ritchie và Sedikides, 2010); SCC thay đổi theo tuổi trưởng thành (Diehl và Hay, 2011) và gắn với bản sắc văn hóa rõ ràng (Usborne và Taylor, 2010). Khác biệt văn hóa trong quan niệm về bản thân độc lập và phụ thuộc được tổng hợp bởi Markus và Kitayama (1991).
- Cảm giác về cái tôi mạnh/yếu có thể đo bằng Sense of Self Scale (Flury và Ickes, 2007); năng lực tự tri giác về bản thân có giới hạn (Silvia và Gendolla, 2001).
- Lòng tự trọng và cái tôi có chức năng phòng vệ trước lo âu về cái chết (lý thuyết quản lý kinh hoàng; Harmon-Jones và cộng sự, 1997), gợi ý cái tôi là một công cụ tâm lý thiết thực trong đời sống.
- Ý nghĩa cuộc sống và hạnh phúc gắn với quan điểm an sinh hạnh phúc (eudaimonic) và với khả năng tự phản tư (McMahan và Renken, 2011; Ryan và Deci, 2000); đối diện với hư vô luận có thể dẫn tới xây dựng ý nghĩa chứ không nhất thiết là suy sụp (Amin và cộng sự, 2024; Kahane, 2013).
- Về thiền và chánh niệm, Hanley và Garland (2017) cho thấy thực hành chánh niệm gắn với mức độ rõ ràng cái tôi cao hơn qua mô hình phương trình cấu trúc.

#### 2.3.4 Khoảng trống nghiên cứu

Từ 57 nghiên cứu đã kiểm chứng, luận văn xác định ba khoảng trống:

1. **Khoảng trống khái niệm:** chưa có khung thống nhất phân biệt cái tôi thực thể, cái tôi hiện tượng và cái tôi chức năng khi bàn về "cái tôi không tồn tại", khiến nhiều tranh luận trở nên ngộ biện.
2. **Khoảng trống thực nghiệm:** chưa có nhiều nghiên cứu đo trực tiếp mối quan hệ giữa nhận thức vũ trụ vô tri và cấu trúc cái tôi; các nghiên cứu hiện có chủ yếu tập trung vào SCC, lòng tự trọng hay ý nghĩa cuộc sống.
3. **Khoảng trống bối cảnh:** chưa có nghiên cứu thực nghiệm định lượng nào tại Việt Nam trong kho tài liệu được kiểm chứng, và chưa có nghiên cứu nào dùng dữ liệu can thiệp ngẫu nhiên để kiểm định hiệu quả của giáo dục phản tư về vô ngã.

Luận văn không tuyên bố lấp đầy cả ba khoảng trống. Nó đóng góp vào khoảng trống thứ nhất bằng khung lý thuyết; minh họa quy trình cho khoảng trống thứ hai bằng một bộ dữ liệu thí điểm mô phỏng; và xác nhận khoảng trống thứ ba như hướng nghiên cứu tiếp theo.

---

## CHƯƠNG 3: PHƯƠNG PHÁP NGHIÊN CỨU

### 3.1 Dữ liệu và định nghĩa biến số

#### 3.1.1 Nguồn dữ liệu và mẫu nghiên cứu

Nghiên cứu sử dụng ba nguồn dữ liệu:

1. **Nguồn văn liệu:** 57 nghiên cứu được tuyển chọn từ các truy vấn Crossref API (xem `02_literature/search-log.csv`). Mỗi DOI được kiểm chứng lại bằng lệnh gọi Crossref trước khi ghi nhận trong `02_literature/literature-50.csv`.
2. **Nguồn dữ liệu định lượng thí điểm:** 100 bản ghi phỏng vấn mô phỏng (`04_data/raw/INT-001.json` đến `INT-100.json`) do script `05_code/collect_data.py` sinh với seed 42. Mỗi bản ghi gồm mã bản ghi, hồ sơ quan điểm về cái tôi (3 nhóm), điểm SCC, điểm UI, nền văn hóa, độ tự tin, độ dài phỏng vấn và trích đoạn phỏng vấn. Bộ dữ liệu này **không phải dữ liệu người thật**.
3. **Nguồn tổng hợp:** bảng kết quả `07_results/results.json` và các bảng CSV tương ứng, được sinh tự động bởi `05_code/analysis.py`.

Việc dùng dữ liệu mô phỏng là một lựa chọn có chủ ý trong khuôn khổ của đề tài: nó cho phép minh họa đầy đủ quy trình phân tích, tái lập và kiểm định độ bền trước khi thu thập dữ liệu người thật đòi hỏi thủ tục đạo đức nghiên cứu. Luận văn không trình bày bộ dữ liệu này như bằng chứng về con người thật. Điểm này cũng được ghi rõ trong Lời cam đoan và trong phần hạn chế.

#### 3.1.2 Cách thức đo lường biến số

**Bảng 3.1: Định nghĩa và cách đo lường biến số**

| Loại biến | Tên biến | Ký hiệu | Cách đo lường / Đơn vị | Nguồn dữ liệu |
|---|---|---|---|---|
| Phụ thuộc | Self-Concept Clarity | SCC | Điểm tổng hợp thang 1–7 (mô phỏng) | `04_data/raw/INT-*.json` |
| Độc lập chính | Universe Indifference | UI | Điểm tổng hợp thang 1–10 (mô phỏng) | `04_data/raw/INT-*.json` |
| Phân loại | Hồ sơ quan điểm cái tôi | profile | 3 nhóm: ego_as_essence / ego_as_construct / ego_as_empty | `04_data/raw/INT-*.json` |
| Kiểm soát | Sự tự tin vào quan điểm | confidence | Tỷ lệ 0–1 | `04_data/raw/INT-*.json` |
| Kiểm soát | Thời lượng phỏng vấn | duration_min | Phút (70–110) | `04_data/raw/INT-*.json` |
| Phân loại | Nền văn hóa | culture | Tây / Đông Á / Nam Á / Hữu biên | `04_data/raw/INT-*.json` |

Lưu ý về thang đo: SCC và UI trong dữ liệu mô phỏng là điểm tổng hợp một câu, do đó không thể tính hệ số tin cậy Cronbach's alpha. Trong một nghiên cứu người thật, cần dùng thang nhiều câu đã được kiểm định (ví dụ SCCS của Campbell và cộng sự, 1996) và báo cáo độ tin cậy.

### 3.2 Mô hình nghiên cứu

Mô hình cơ sở kiểm định H2:

- **M1:** SCC = β₀ + β₁·UI + ε

Mô hình có kiểm soát:

- **M2:** SCC = β₀ + β₁·UI + β₂·confidence + β₃·duration_min + Σγₖ·cultureₖ + ε
- **M3:** M2 + Σδₘ·profileₘ
- **M4:** M4 bổ sung số hạng tương tác UI × profile để khám phá không gian kết quả.

Trong đó, biến văn hóa được mã hóa dummy với nhóm tham chiếu là "Tây"; biến hồ sơ với nhóm tham chiếu là "cái tôi là cấu trúc". Sai số chuẩn được ước lượng vững theo phương pháp HC3. Giả thuyết H2 được xem là được ủng hộ nếu hệ số β₁ âm, có ý nghĩa thống kê ở mức 5% và tương quan Pearson/Spearman đạt ngưỡng |r| ≥ 0,30 theo hướng âm.

### 3.3 Phương pháp nghiên cứu

**Phương pháp 1: Tổng quan tài liệu có kiểm chứng (hệ thống hóa theo khía cạnh)**

- *Mục tiêu và ưu điểm:* tổng hợp bằng chứng đa ngành, tạo nền tảng khái niệm cho ba khía cạnh đời thường, tâm linh và khoa học; ưu điểm là có thể tái lập vì mọi DOI đều được kiểm chứng qua Crossref.
- *Thiết lập và kiểm định:* 50 truy vấn theo từ khóa (anatta, self-concept clarity, DMN, ego dissolution, meaning in life, cosmic insignificance, v.v.), lọc loại hình journal-article, năm ≥ 1970; tuyển chọn bản ghi theo mức độ liên quan; kiểm chứng từng DOI bằng API `https://api.crossref.org/works/{doi}`.
- *Ý nghĩa kinh tế - xã hội:* cung cấp cơ sở bằng chứng cho các đề xuất chính sách giáo dục và quản trị, tránh viện dẫn nguồn không thể kiểm chứng.

**Phương pháp 2: Hồi quy tuyến tính đa biến (OLS vững HC3)**

- *Mục tiêu và ưu điểm:* lượng hóa mối quan hệ giữa UI và SCC sau khi kiểm soát sự tự tin, thời lượng và nền văn hóa; ưu điểm là diễn giải trực tiếp hệ số và khoảng tin cậy.
- *Thiết lập và kiểm định:* ước lượng M1–M4; chẩn đoán đa cộng tuyến bằng VIF; kiểm định phương sai sai số thay đổi bằng Breusch–Pagan; kiểm định phân phối phần dư bằng Shapiro–Wilk và Jarque–Bera; kiểm định khác biệt giữa ba hồ sơ bằng ANOVA và Kruskal–Wallis; báo cáo kích thước hiệu ứng η². Với n = 100 và α = 0,05, công suất 80%, cỡ mẫu có thể phát hiện tương quan |r| xấp xỉ 0,277.
- *Ý nghĩa kinh tế:* nếu hệ số UI có ý nghĩa, can thiệp truyền thông về vũ trụ vô tri có thể được thiết kế như một đòn bẩy giáo dục; nếu không, cần thận trọng trước các tuyên bố hiệu quả chưa được kiểm chứng.

**Phương pháp 3: Phân tích độ bền đa đặc tả (robustness)**

- *Mục tiêu và ưu điểm:* kiểm tra xem kết luận có phụ thuộc vào một đặc tả duy nhất hay không; ưu điểm là phát hiện các kết quả giả tạo do lựa chọn mô hình.
- *Thiết lập và kiểm định:* hồi quy phân vị tại q = 0,25; 0,50; 0,75; hồi quy vững Huber; winsorized 5–95%; loại outlier |z| > 3,5; bỏ biến duration_min; bootstrap 2.000 lần cho khoảng tin cậy của r; tương quan theo nhóm (hồ sơ và văn hóa).
- *Ý nghĩa kinh tế:* giúp nhà hoạch định chính sách biết mức độ đáng tin cậy của bằng chứng trước khi dùng nó để phân bổ nguồn lực.

---

## CHƯƠNG 4: KẾT QUẢ NGHIÊN CỨU VÀ THẢO LUẬN

### 4.1 Đặc tính của dữ liệu

#### 4.1.1 Thống kê mô tả

**Bảng 4.1: Thống kê mô tả các biến (n = 100; dữ liệu thí điểm mô phỏng)**

| Biến | Trung bình | Độ lệch chuẩn | Nhỏ nhất | Trung vị | Lớn nhất | Độ xiên | Độ nhọn thừa | Shapiro–Wilk W (p) |
|---|---|---|---|---|---|---|---|---|
| SCC (1–7) | 4,181 | 1,825 | 1,02 | 4,145 | 6,98 | −0,111 | −1,332 | 0,934 (0,0001) |
| UI (1–10) | 6,171 | 2,467 | 1,09 | 6,275 | 9,99 | −0,342 | −0,879 | 0,958 (0,0027) |
| Confidence (0–1) | 0,726 | 0,126 | 0,50 | 0,735 | 0,94 | −0,165 | −1,176 | 0,950 (0,0009) |
| Duration (phút) | 90,08 | 11,476 | 70 | 91 | 110 | −0,074 | −1,163 | 0,954 (0,0016) |

*Nguồn: `07_results/table-4.1-descriptives.csv`.*

Điểm SCC trung bình 4,181/7 (SD = 1,825) và UI trung bình 6,171/10 (SD = 2,467). Cả hai biến có độ nhọn thừa âm (phân phối phẳng hơn phân phối chuẩn), phù hợp với dữ liệu mô phỏng đều trên các khoảng rộng. Kiểm định Shapiro–Wilk bác bỏ giả thuyết phân phối chuẩn ở cả bốn biến (p < 0,01). Kiểm định Jarque–Bera cũng bác bỏ phân phối chuẩn với SCC (p = 0,023) nhưng không bác bỏ với UI (p = 0,073) và Duration (p = 0,057). Do đó các phân tích suy luận dùng thêm kiểm định phi tham số và sai số chuẩn vững.

#### 4.1.2 Chẩn đoán mô hình

Với mô hình M2, toàn bộ hệ số VIF nằm trong khoảng 1,03–1,76, đều nhỏ hơn ngưỡng 5, cho thấy không có vấn đề đa cộng tuyến nghiêm trọng. Kiểm định Breusch–Pagan cho LM = 6,709 và p = 0,349: không có bằng chứng về phương sai sai số thay đổi, dù sai số chuẩn HC3 vẫn được dùng để bảo đảm tính vững. Phần dư của M2 không tuân theo phân phối chuẩn (Shapiro–Wilk W = 0,949, p = 0,0007; Jarque–Bera = 6,500, p = 0,039), nhưng với n = 100, suy luận dựa trên sai số chuẩn vững vẫn đáng tin cậy theo các xấp xỉ tiệm cận; kiểm định phi tham số được báo cáo bổ sung ở Mục 4.4–4.5.

### 4.2 Kết quả mô hình định lượng 1 (hồi quy đơn)

Kết quả kiểm định H2:

- Tương quan Pearson giữa UI và SCC: **r = 0,072**, p = 0,475; khoảng tin cậy 95% theo Fisher z: [−0,126; 0,265].
- Tương quan hạng Spearman: ρ = 0,080, p = 0,428; bootstrap 2.000 lần cho khoảng tin cậy 95% của r: [−0,110; 0,263].
- Hồi quy đơn M1: β₁ = 0,053 (SE HC3 = 0,075; p = 0,474; KTC 95% [−0,093; 0,200]); R² = 0,005; F(1, 98) = 0,512; p = 0,476.

**Bảng 4.2: Kết quả hồi quy OLS với sai số chuẩn HC3 (rút gọn)**

| Biến | M1 (đơn) | M2 (kiểm soát) | M3 (thêm hồ sơ) |
|---|---|---|---|
| UI | 0,053 (p = 0,474) | 0,020 (p = 0,797) | 0,029 (p = 0,715) |
| Confidence | — | −1,764 (p = 0,304) | −1,798 (p = 0,320) |
| Duration | — | 0,024 (p = 0,179) | 0,023 (p = 0,222) |
| Đông Á (so với Tây) | — | −0,006 (p = 0,990) | 0,084 (p = 0,881) |
| Nam Á (so với Tây) | — | −1,042 (p = 0,058) | −0,949 (p = 0,097) |
| Hữu biên (so với Tây) | — | −0,720 (p = 0,251) | −0,725 (p = 0,269) |
| Cái tôi rỗng (so với cấu trúc) | — | — | 0,480 (p = 0,321) |
| Cái tôi bản chất (so với cấu trúc) | — | — | 0,137 (p = 0,774) |
| R² | 0,005 | 0,092 | 0,104 |
| R² hiệu chỉnh | −0,005 | 0,034 | 0,025 |
| F (p) | 0,512 (0,476) | 1,354 (0,242) | 1,164 (0,330) |

*Nguồn: `07_results/table-4.2-regression.csv`. Hệ số có sai số chuẩn HC3 trong ngoặc tròn ở cột p-values.*

Hình 4.1 cho thấy các điểm quan sát phân tán gần như ngẫu nhiên quanh đường hồi quy với độ dốc gần bằng 0. Khoảng tin cậy 95% của r ([−0,126; 0,265]) bao gồm 0 và loại trừ các tương quan nghịch mạnh dưới −0,30. Với n = 100, công suất 80%, cỡ mẫu có thể phát hiện |r| ≈ 0,277; do đó bộ dữ liệu đủ mạnh để bác bỏ một quan hệ nghịch mạnh theo giả thuyết, nhưng không đủ để bác bỏ hoàn toàn các hiệu ứng rất nhỏ.

**Kết luận cho H2:** dữ liệu không ủng hộ H2; ngược lại, H2 bị bác bỏ theo tiêu chí đã định trước (rho < −0,30; p < 0,05). Nguyên nhân trực tiếp là trong bộ dữ liệu mô phỏng, SCC và UI được sinh độc lập (seed 42), nên tương quan kỳ vọng bằng 0. Đây là kết quả đúng về mặt phương pháp và được báo cáo trung thực.

### 4.3 Kết quả mô hình định lượng 2 và 3 (mô hình có kiểm soát)

Ở mô hình M2, sau khi kiểm soát confidence, duration và nền văn hóa, hệ số UI vẫn gần bằng 0: β₁ = 0,020 (p = 0,797). Mô hình giải thích được 9,2% biến thiên của SCC nhưng không có ý nghĩa thống kê tổng thể (F(6, 93) = 1,354; p = 0,242). Hệ số văn hóa Nam Á âm (−1,042; p = 0,058) chỉ đạt ý nghĩa biên, và với kiểm định đa bội, cần thận trọng khi diễn giải.

Ở mô hình M3, thêm hai biến hồ sơ cái tôi, R² tăng lên 0,104 nhưng vẫn không có ý nghĩa (F(8, 91) = 1,164; p = 0,330); hệ số UI = 0,029 (p = 0,715); khác biệt giữa hồ sơ rỗng và hồ sơ cấu trúc là 0,480 (p = 0,321).

Mô hình khám phá M4 (bổ sung tương tác UI × hồ sơ) có R² = 0,179; hệ số tương tác UI × "cái tôi rỗng" là −0,441 (p = 0,029) và hệ số hồ sơ rỗng là 3,179 (p = 0,017). Đây là khám phá hậu kiểm trên mẫu nhỏ, chưa được hiệu chỉnh cho kiểm định đa bội và không nằm trong giả thuyết tiên nghiệm. Luận văn báo cáo để minh bạch nhưng không dùng nó làm kết luận; nếu muốn theo đuổi, cần một nghiên cứu mới được đăng ký trước.

### 4.4 Kiểm định bổ trợ theo hồ sơ cái tôi và văn hóa

**Bảng 4.3: Thống kê theo hồ sơ cái tôi**

| Hồ sơ | n | SCC trung bình (SD) | UI trung bình (SD) | Confidence trung bình |
|---|---|---|---|---|
| Cái tôi là bản chất | 31 | 4,108 (1,967) | 5,923 (2,881) | 0,694 |
| Cái tôi là cấu trúc | 36 | 3,996 (1,682) | 6,660 (2,104) | 0,732 |
| Cái tôi rỗng/không bản chất | 33 | 4,450 (1,863) | 5,871 (2,406) | 0,750 |

*Nguồn: `07_results/table-4.3-profiles.csv`.*

Kiểm định ANOVA một chiều không phát hiện khác biệt SCC giữa ba hồ sơ: F(2, 97) = 0,561; p = 0,572; η² = 0,011 (kích thước hiệu ứng rất nhỏ). Kiểm định phi tham số Kruskal–Wallis cho kết quả tương tự: H = 1,316; p = 0,518. Hình 4.2 cho thấy ba hộp phân phối chồng lấn nhiều.

Tương quan theo nhóm cũng không ổn định: ở nhóm "cái tôi rỗng" r = −0,323 (p = 0,067; n = 33), ở nhóm "cái tôi bản chất" r = +0,329 (p = 0,071; n = 31), ở nhóm "cấu trúc" r = +0,226 (p = 0,186; n = 36); theo văn hóa, r dao động từ −0,039 (Nam Á) đến +0,144 (Hữu biên), tất cả đều không có ý nghĩa. Không có mẫu hình nhất quán nào ủng hộ H2.

### 4.5 Kiểm định tính bền vững

**Bảng 4.4: Hệ số UI qua các đặc tả khác nhau**

| Đặc tả | Hệ số β của UI | p | KTC 95% |
|---|---|---|---|
| Quantile q = 0,25 | 0,159 | 0,153 | [−0,060; 0,378] |
| Quantile q = 0,50 | 0,034 | 0,808 | [−0,241; 0,309] |
| Quantile q = 0,75 | 0,092 | 0,368 | [−0,109; 0,292] |
| Huber robust (M1) | 0,053 | 0,474 | [−0,093; 0,200] |
| Winsorized 5–95% | 0,054 | 0,476 | [−0,095; 0,203] |
| Loại outlier \|z\| > 3,5 (n = 100) | 0,053 | 0,474 | [−0,093; 0,200] |
| M2 bỏ duration_min | 0,023 | 0,764 | [−0,129; 0,176] |
| M2 đầy đủ (đối chiếu) | 0,020 | 0,797 | [−0,132; 0,172] |

*Nguồn: `07_results/table-4.4-robustness.csv`.*

Không có outlier nào vượt ngưỡng |z| > 3,5 nên kịch bản loại outlier trùng với mẫu đầy đủ. Tất cả 11 đặc tả được vẽ trên Hình 4.3 (gồm cả M1–M4) đều cho hệ số UI rất nhỏ và khoảng tin cậy 95% chứa 0. Kết luận bác bỏ H2 không phụ thuộc vào lựa chọn đặc tả.

### 4.6 Thảo luận kết quả nghiên cứu

#### 4.6.1 Về giả thuyết H1

H1 không thể được kiểm định bằng hồi quy. Tuy nhiên, tổng quan tài liệu cho thấy ba dòng bằng chứng hội tụ ủng hộ cách hiểu cái tôi là cấu trúc hiện tượng chứ không phải thực thể:

- Các nghiên cứu fMRI cho thấy không có "trung tâm cái tôi" đơn nhất mà là mạng lưới phân tán, trong đó DMN đóng vai trò trung tâm trong tự quy chiếu.
- Các nghiên cứu tan rã cái tôi và ảo giác cơ thể cho thấy cảm giác về cái tôi có thể bị thay đổi hoặc tan rã khi hoạt động mạng lưới thay đổi.
- Các nghiên cứu split-brain cho thấy tính thống nhất của cái tôi không được bảo đảm bởi cấu trúc não.

Ba dòng bằng chứng này không "chứng minh" cái tôi không tồn tại. Chúng ủng hộ phân biệt: cái tôi không tồn tại như một thực thể bất biến độc lập, nhưng tồn tại như một hiện tượng/cấu trúc có chức năng. Các truyền thống tâm linh (vô ngã, hiện sinh) và khoa học không mâu thuẫn khi ở trên hai cấp độ phân tích khác nhau: cấp bản thể học và cấp hiện tượng học/chức năng.

#### 4.6.2 Về giả thuyết H2

H2 bị bác bỏ trong bộ dữ liệu mô phỏng. Có hai cách đọc kết quả này:

- **Cách đọc phương pháp:** bộ dữ liệu được sinh với SCC và UI độc lập, nên kết quả r ≈ 0 là hệ quả tất yếu của thiết kế mô phỏng. Giá trị của kết quả nằm ở chỗ nó chứng minh quy trình phân tích không "tạo ra" tương quan từ nhiễu, và các chẩn đoán, kiểm định độ bền hoạt động đúng như mong đợi.
- **Cách đọc thực chất:** kết quả nhắc nhở rằng mối quan hệ giữa nhận thức vũ trụ vô tri và cấu trúc cái tôi là một câu hỏi thực nghiệm còn bỏ ngỏ, không được suy đoán từ triết học. Nhận thức rằng vũ trụ thờ ơ có thể đồng hành với nhiều kiểu cái tôi khác nhau — cái tôi vững vàng hơn, cái tôi lo âu hơn, hoặc không thay đổi gì. Cần dữ liệu người thật với thang đo được kiểm định để trả lời.

Khoảng tin cậy 95% [−0,126; 0,265] vẫn bao gồm các tương quan nghịch yếu; do đó không thể loại trừ một hiệu ứng nhỏ theo hướng H2. Tuy nhiên, hiệu ứng đó nếu có phải nhỏ hơn nhiều so với ngưỡng |rho| ≥ 0,30 mà giả thuyết dự báo.

#### 4.6.3 Về giả thuyết H3

H3 chưa được kiểm định vì bộ dữ liệu không có nhóm can thiệp, không có biến an sinh tinh thần và không có phép đo trước - sau. Luận văn nêu rõ điều này thay vì trình bày một kết quả không có căn cứ. Thiết kế phù hợp cho H3 là thử nghiệm ngẫu nhiên có nhóm chứng, đo trước - sau bằng thang SCC, thang an sinh và thang ý nghĩa cuộc sống được kiểm định.

#### 4.6.4 Về mệnh đề "cuộc sống này là giả" và vũ trụ vô tri

Thảo luận triết học từ tổng quan tài liệu gợi ý phân biệt ba nghĩa của "giả":

1. **Giả về bản thể luận:** không có nền tảng siêu hình cho sự tồn tại. Ở nghĩa này, "giả" là hệ quả của việc vũ trụ không có mục đích sẵn; nhưng từ "vũ trụ không có mục đích cho tôi" không suy ra "trải nghiệm của tôi không có thật".
2. **Giả về đạo đức:** không có luật vũ trụ thưởng thiện phạt ác. Đây là một mệnh đề đúng theo thế giới quan khoa học, nhưng không phủ nhận tính hiện thực của đau khổ, tình yêu hay trách nhiệm giữa người với người.
3. **Giả về nhận thức:** người ta có thể sống trong ảo tưởng về một cái tôi bất biến. Ở nghĩa này, "cuộc sống là giả" là một chẩn đoán về mức độ tự nhận thức, có thể giảm bớt qua giáo dục phản tư và thực hành chánh niệm.

Đây là nơi luận văn nối kết với chủ nghĩa hiện sinh: vũ trụ vô tri không giải phóng con người khỏi trách nhiệm, mà đặt toàn bộ trách nhiệm tạo nghĩa lên con người. Nó cũng nối kết với Phật giáo: vô ngã không có nghĩa là hư vô, mà là giải phóng khỏi bám víu vào một cái tôi cố định.

---

## CHƯƠNG 5: KẾT LUẬN VÀ HÀM Ý CHÍNH SÁCH

### 5.1 Kết luận và trả lời các giả thuyết

**Bảng 5.1: Kết luận về các giả thuyết**

| Giả thuyết | Nội dung | Kết luận | Căn cứ |
|---|---|---|---|
| H1 | Cái tôi không có cơ sở vật chất độc lập; là cấu trúc hiện tượng | **Được ủng hộ về mặt lý luận** (không kiểm định lượng trực tiếp) | Tổng quan 57 nghiên cứu; chưa có dữ liệu người thật trong luận văn |
| H2 | UI tương quan nghịch với SCC (rho < −0,30; p < 0,05) | **Bị bác bỏ** trong bộ dữ liệu hiện có | r = 0,072 (p = 0,475); β = 0,053 (p = 0,474); 11 đặc tả đều chứa 0 |
| H3 | Giáo dục về giới hạn cái tôi cải thiện an sinh | **Chưa kiểm định** | Dữ liệu không có biến can thiệp/an sinh |

Về H1, luận văn kết luận rằng mệnh đề "cái tôi không tồn tại" chỉ đúng khi được hiểu là: không có một thực thể bất biến, độc lập, đơn nhất làm chủ thể của trải nghiệm. Khi hiểu cái tôi là một cấu trúc hiện tượng - chức năng được dựng lên bởi não, cơ thể và xã hội, thì nó "có thật" trong trải nghiệm và có hiệu lực trong đời sống đạo đức, pháp lý. Bác bỏ cái tôi thực thể không đồng nghĩa với bác bỏ trải nghiệm, trách nhiệm hay giá trị.

Về H2, kết quả thực nghiệm trên bộ mô phỏng không ủng hộ giả thuyết. Luận văn báo cáo điều này như kết quả khoa học bình thường: giả thuyết có thể sai, và dữ liệu có quyền bác bỏ nó. Khoảng tin cậy còn cho phép một hiệu ứng nghịch yếu, nhưng nhỏ hơn nhiều so với dự báo.

Về H3, luận văn không kết luận vội mà xác định đây là câu hỏi cần một nghiên cứu can thiệp riêng.

### 5.2 Hàm ý chính sách và quản trị

Các hàm ý dưới đây được xây dựng từ kết quả cụ thể của luận văn, kèm điều kiện áp dụng và rủi ro. Do kết quả định lượng đến từ dữ liệu mô phỏng, mọi hàm ý chính sách ở đây mang tính khung định hướng cho nghiên cứu và thí điểm, không phải khuyến nghị triển khai diện rộng.

#### 5.2.1 Đối với cơ quan quản lý và hoạch định chính sách

- **Khung:** Tích hợp giáo dục phản tư về cái tôi và ý nghĩa cuộc sống vào chương trình giáo dục phổ thông và đại học dưới dạng các module tự chọn, sau khi đã được thí điểm và đánh giá bằng thiết kế thử nghiệm ngẫu nhiên có nhóm chứng.
- **Căn cứ kết quả:** Kết quả định lượng cho thấy không có quan hệ đủ mạnh giữa nhận thức vũ trụ vô tri và SCC (r = 0,072; p = 0,475), tức là không thể hứa hẹn hiệu quả cải thiện cái tôi chỉ bằng truyền thông về vũ trụ vô tri. H3 chưa được kiểm định, nên chính sách không nên dựa trên các tuyên bố hiệu quả chưa có bằng chứng.
- **Điều kiện áp dụng:** chỉ mở rộng khi có kết quả thử nghiệm ngẫu nhiên trên mẫu đủ lớn (ước lượng công suất cho các hiệu ứng nhỏ), có đo trước - sau, có nhóm chứng, và có đánh giá đạo đức giáo dục (tránh gây lo âu cho học sinh dễ bị tổn thương).
- **Rủi ro:** nội dung về vô ngã và vô nghĩa có thể gây hiểu lầm là cổ vũ hư vô chủ nghĩa hoặc buông bỏ trách nhiệm; cần khung sư phạm an toàn, có sự đồng hành của giáo viên được tập huấn và tham chiếu quy định hiện hành về nội dung giáo dục.

#### 5.2.2 Đối với các định chế tài chính và doanh nghiệp liên quan

- **Khung:** Các chương trình phát triển nhân sự và lãnh đạo nên chuyển từ việc chỉ "củng cố cái tôi" sang cân bằng giữa bản lĩnh cá nhân và năng lực phản tư về giới hạn của chính mình.
- **Căn cứ kết quả:** Kết quả định lượng trên bộ mô phỏng không chứng minh mối quan hệ giữa UI và SCC (β = 0,053; p = 0,474), và khác biệt theo hồ sơ cái tôi không có ý nghĩa (ANOVA p = 0,572). Do đó, doanh nghiệp không nên dùng các khóa "buông bỏ cái tôi" như một giải pháp năng suất được kiểm chứng; nếu triển khai, cần đo lường hiệu quả nội bộ.
- **Điều kiện áp dụng:** thiết kế pilot 8–12 tuần với nhóm chứng, đo SCC, căng thẳng và sự gắn kết công việc trước - sau; chỉ mở rộng khi có hiệu ứng dương và không có tác dụng phụ đáng kể.
- **Rủi ro:** nội dung phản tư có thể bị hiểu là khuyến khích thái độ thờ ơ với trách nhiệm công việc; cần gắn với mục tiêu hành vi rõ ràng và quy tắc đạo đức nghề nghiệp.

#### 5.2.3 Đối với nhà đầu tư

- **Khung:** Trong tư vấn tài chính dài hạn, nên bổ sung nội dung về mục tiêu sống và giá trị nền tảng trước khi xây dựng danh mục đầu tư, nhằm giảm các quyết định dựa trên nhu cầu xác nhận bản thân.
- **Căn cứ kết quả:** Luận văn không có dữ liệu về hành vi đầu tư; kết quả H2 bị bác bỏ nên không thể nói rằng nhận thức vũ trụ vô tri làm giảm hay tăng rủi ro đầu tư. Hàm ý ở đây là khung tư vấn giúp khách hàng làm rõ mục tiêu, không phải cam kết lợi nhuận.
- **Điều kiện áp dụng:** công cụ tư vấn về mục tiêu và giá trị cần được thử nghiệm, có đo lường sự hài lòng và tính phù hợp rủi ro, tuân thủ quy định tư vấn đầu tư hiện hành.
- **Rủi ro:** khách hàng có thể hiểu sai hàm ý "giá trị nội tại" thành không cần kỷ luật tài chính; cần kết hợp giáo dục tài chính và kịch bản rủi ro rõ ràng.

### 5.3 Hạn chế của nghiên cứu và hướng phát triển

Luận văn thừa nhận các hạn chế sau:

1. **Dữ liệu định lượng là mô phỏng.** Bộ 100 bản ghi do script sinh (seed 42), không phải người thật. Mọi kết quả thống kê chỉ minh họa quy trình; không thể ngoại suy cho dân số. Nghiên cứu tiếp theo cần thu thập dữ liệu người thật với phê duyệt đạo đức, phiếu đồng thuận và bảo mật dữ liệu.
2. **Thiết kế mô phỏng sinh SCC và UI độc lập** nên kết quả r ≈ 0 là hệ quả của thiết kế. Để kiểm định H2 một cách thực chất, cần dữ liệu quan sát hoặc thử nghiệm có cơ chế liên hệ thực giữa UI và SCC.
3. **Thang đo tự xây, một câu.** SCC và UI trong dữ liệu là điểm tổng hợp, không thể tính độ tin cậy; nghiên cứu sau cần dùng SCCS (Campbell và cộng sự, 1996) và thang UI nhiều câu đã kiểm định độ tin cậy, độ hiệu lực.
4. **Thiếu biến quan trọng.** Dữ liệu không có tuổi, giới, can thiệp giáo dục hay an sinh tinh thần; do đó H3 chưa kiểm định được và các biến kiểm soát còn hạn chế.
5. **Thiết kế cắt ngang.** Không thể suy luận nhân quả; cần dữ liệu bảng (longitudinal) hoặc thử nghiệm ngẫu nhiên.
6. **Kho văn liệu chưa có nghiên cứu Việt Nam.** 57 nghiên cứu đều bằng tiếng Anh; khoảng trống bối cảnh Việt Nam cần được lấp bằng các nghiên cứu thực nghiệm trong nước.
7. **Khám phá hậu kiểm chưa hiệu chỉnh.** Tương tác UI × hồ sơ rỗng trong M4 cần được xác nhận trên mẫu độc lập với đăng ký trước.

Hướng phát triển đề xuất: (a) thu thập dữ liệu người thật với thang đo chuẩn hóa, cỡ mẫu tính bằng phân tích công suất; (b) thử nghiệm ngẫu nhiên có nhóm chứng cho H3; (c) nghiên cứu định tính với phỏng vấn bán cấu trúc ở người Việt Nam; (d) kết hợp dữ liệu thần kinh (fMRI/EEG) với thang tự báo cáo; (e) đăng ký trước giả thuyết và phân tích để hạn chế lựa chọn đặc tả hậu kiểm.

---

## TÀI LIỆU THAM KHẢO

*57 tài liệu dưới đây đã được kiểm chứng qua Crossref API (xem `02_literature/literature-50.csv`). Định dạng APA 7th rút gọn: tác giả (năm). Tiêu đề. Tạp chí/Nhà xuất bản. DOI.*

1. Stoliker Devon; Egan Gary F.; Razi Adeel (2022). Reduced Precision Underwrites Ego Dissolution and Therapeutic Outcomes Under Psychedelics. *Frontiers in Neuroscience*. https://doi.org/10.3389/fnins.2022.827400
2. Deane George (2020). Dissolving the self. *Philosophy and the Mind Sciences*. https://doi.org/10.33735/phimisci.2020.i.39
3. Bortolan Anna (2019). Affectivity and the distinction between minimal and narrative self. *Continental Philosophy Review*. https://doi.org/10.1007/s11007-019-09471-y
4. Letheby Chris; Gerrans Philip (2017). Self unbound: ego dissolution in psychedelic experience. *Neuroscience of Consciousness*. https://doi.org/10.1093/nc/nix016
5. Nour Matthew M.; Evans Lisa; Nutt David; Carhart-Harris Robin L. (2016). Ego-Dissolution and Psychedelics: Validation of the Ego-Dissolution Inventory (EDI). *Frontiers in Human Neuroscience*. https://doi.org/10.3389/fnhum.2016.00269
6. Lebedev Alexander V.; Lövdén Martin; Rosenthal Gidon; Feilding Amanda; Nutt David J.; Carhart-Harris Robin L. (2015). Finding the self by losing the self: Neural correlates of ego-dissolution under psilocybin. *Human Brain Mapping*. https://doi.org/10.1002/hbm.22833
7. Kahane Guy (2013). Our Cosmic Insignificance. *Noûs*. https://doi.org/10.1111/nous.12030
8. Landau Iddo (2012). Foundationless Freedom and Meaninglessness of Life in Sartre's: Being and Nothingness. *Sartre Studies International*. https://doi.org/10.3167/ssi.2012.180101
9. Ehrsson H. Henrik (2007). The Experimental Induction of Out-of-Body Experiences. *Science*. https://doi.org/10.1126/science.1142175
10. Sato Atsushi; Yasuda Asako (2005). Illusion of sense of self-agency: discrepancy between the predicted and actual sensory consequences of actions modulates the sense of self-agency, but not the sense of self-ownership. *Cognition*. https://doi.org/10.1016/j.cognition.2004.04.003
11. Libet Benjamin (1985). Unconscious cerebral initiative and the role of conscious will in voluntary action. *Behavioral and Brain Sciences*. https://doi.org/10.1017/s0140525x00044903
12. Witke Minka; Holas Pawel (2026). Toward enlightenment: Dissolving the ego and expanding the world through mindfulness and psychedelics.. *Psychology of Religion and Spirituality*. https://doi.org/10.1037/rel0000621
13. Schechter Elizabeth (2022). Précis of Self-Consciousness and 'Split' Brains: The Minds' I. *Journal of Consciousness Studies*. https://doi.org/10.53765/20512201.29.1.142
14. Mason N. L.; Kuypers K. P. C.; Müller F.; Reckweg J.; Tse D. H. Y.; Toennes S. W.; Hutten N. R. P. W.; Jansen J. F. A.; Stiers P.; Feilding A.; Ramaekers J. G. (2020). Me, myself, bye: regional alterations in glutamate and the experience of ego dissolution with psilocybin. *Neuropsychopharmacology*. https://doi.org/10.1038/s41386-020-0718-8
15. Belt Jaakko (2019). Between Minimal Self and Narrative Self: A Husserlian Analysis of Person. *Journal of the British Society for Phenomenology*. https://doi.org/10.1080/00071773.2019.1577067
16. Kahl Sebastian; Kopp Stefan (2018). A Predictive Processing Model of Perception and Action for Self-Other Distinction. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2018.02421
17. Travis Frederick; Parim Niyazi (2017). Default mode network activation and Transcendental Meditation practice: Focused Attention or Automatic Self-transcending?. *Brain and Cognition*. https://doi.org/10.1016/j.bandc.2016.08.009
18. Poerio Giulia L.; Sormaz Mladen; Wang Hao-Ting; Margulies Daniel; Jefferies Elizabeth; Smallwood Jonathan (2017). The role of the default mode network in component processes underlying the wandering mind. *Social Cognitive and Affective Neuroscience*. https://doi.org/10.1093/scan/nsx041
19. Panda Rajanikant; Bharath Rose D.; Upadhyay Neeraj; Mangalore Sandhya; Chennu Srivas; Rao Shobini L. (2016). Temporal Dynamics of the Default Mode Network Characterize Meditation-Induced Alterations in Consciousness. *Frontiers in Human Neuroscience*. https://doi.org/10.3389/fnhum.2016.00372
20. Maselli Antonella (2015). Allocentric and egocentric manipulations of the sense of self-location in full-body illusions and their relation with the sense of body ownership. *Cognitive Processing*. https://doi.org/10.1007/s10339-015-0667-z
21. Simon Rozalyn; Engström Maria (2015). The default mode network as a biomarker for monitoring the therapeutic effects of meditation. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2015.00776
22. Kim Hongkeun (2012). A dual-subsystem model of the brain's default network: Self-referential processing, memory retrieval processes, and autobiographical memory retrieval. *NeuroImage*. https://doi.org/10.1016/j.neuroimage.2012.03.025
23. van Buuren Mariët; Gladwin Thomas E.; Zandbelt Bram B.; Kahn René S.; Vink Matthijs (2010). Reduced functional coupling in the default‐mode network during self‐referential processing. *Human Brain Mapping*. https://doi.org/10.1002/hbm.20920
24. Morin Alain (2006). Levels of consciousness and self-awareness: A comparison and integration of various neurocognitive views. *Consciousness and Cognition*. https://doi.org/10.1016/j.concog.2005.09.006
25. Battersby James L (2006). Narrativity, Self, and Self-Representation. *Narrative*. https://doi.org/10.1353/nar.2005.0024
26. Uddin Lucina Q.; Rayman Jan; Zaidel Eran (2005). Split-brain reveals separate but equal self-recognition in the two cerebral hemispheres. *Consciousness and Cognition*. https://doi.org/10.1016/j.concog.2005.01.008
27. DEWITT LARRY W. (1975). CONSCIOUSNESS, MIND, AND SELF: THE IMPLICATIONS OF THE SPLIT-BRAIN STUDIES. *The British Journal for the Philosophy of Science*. https://doi.org/10.1093/bjps/26.1.41
28. Verhaeghen Paul (2017). The Self-Effacing Buddhist: No(t)-Self in Early Buddhism and Contemplative Neuroscience. *Contemporary Buddhism*. https://doi.org/10.1080/14639947.2017.1297344
29. Bond George D. (1983). Self or No-Self in Theravada Buddhism<i>Selfless Persons: Imagery and Thought in Theravada Buddhism</i>. Steven Collins<i>Self and Non-Self in Early Buddhism</i>. Joaquín Pérez-Remón. *History of Religions*. https://doi.org/10.1086/462948
30. Zhang Zixin (2025). The Self in Buddhism and Self-Development Goals in Western Psychology: A Cross-Cultural Review of Adolescent Self-Development. *Education Study*. https://doi.org/10.35534/es.0710200
31. Wang Kai (2021). The “One Mind, Two Aspects” Model of the Self: The Self Model and Self-Cultivation Theory of Chinese Buddhism. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2021.652465
32. Wang Zhen-Dong; Wang Feng-Yan (2020). The Taiji Model of Self II: Developing Self Models and Self-Cultivation Theories Based on the Chinese Cultural Traditions of Taoism and Buddhism. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2020.540074
33. Donner Susan E. (2010). Self or No Self: Views from Self Psychology and Buddhism in a Postmodern Context. *Smith College Studies in Social Work*. https://doi.org/10.1080/00377317.2010.486361
34. Morgan Helen (2010). <i>Self and No‐Self: Continuing the Dialogue Between Buddhism and Psychotherapy</i> edited by <scp>MATHERS, DALE, MILLER, MELVIN E. &amp; ANDO, OSAMU</scp>. *Journal of Analytical Psychology*. https://doi.org/10.1111/j.1468-5922.2010.01881_1.x
35. Ghose Lynken (2004). A study in Buddhist psychology: is Buddhism truly pro‐detachment and anti‐attachment?. *Contemporary Buddhism*. https://doi.org/10.1080/1463994042000319807
36. Eerkes Deborah (2001). Reconciling the contradiction: Reincarnation and ‘no‐self in Tibetan Buddhism. *Contemporary Buddhism*. https://doi.org/10.1080/14639940108573742
37. Farthing G. William (1993). The Self Paradox in Cognitive Psychology and Buddhism. *Contemporary Psychology: A Journal of Reviews*. https://doi.org/10.1037/033020
38. Hanley Adam W.; Garland Eric L. (2017). Clarity of mind: Structural equation modeling of associations between dispositional mindfulness, self-concept clarity and psychological well-being. *Personality and Individual Differences*. https://doi.org/10.1016/j.paid.2016.10.028
39. Usborne Esther; Taylor Donald M. (2010). The Role of Cultural Identity Clarity for Self-Concept Clarity, Self-Esteem, and Subjective Well-Being. *Personality and Social Psychology Bulletin*. https://doi.org/10.1177/0146167210372215
40. Ritchie Timothy D.; Sedikides Constantine; Wildschut Tim; Arndt Jamie; Gidron Yori (2010). Self-concept Clarity Mediates the Relation between Stress and Subjective Well-being. *Self and Identity*. https://doi.org/10.1080/15298868.2010.493066
41. Andrews-Hanna Jessica R.; Reidler Jay S.; Sepulcre Jorge; Poulin Renee; Buckner Randy L. (2010). Functional-Anatomic Fractionation of the Brain's Default Network. *Neuron*. https://doi.org/10.1016/j.neuron.2010.02.005
42. Blanke Olaf; Metzinger Thomas (2009). Full-body illusions and minimal phenomenal selfhood. *Trends in Cognitive Sciences*. https://doi.org/10.1016/j.tics.2008.10.003
43. Buckner Randy L.; Andrews‐Hanna Jessica R.; Schacter Daniel L. (2008). <i>The Brain's Default Network</i>. *Annals of the New York Academy of Sciences*. https://doi.org/10.1196/annals.1440.011
44. Heatherton Todd F.; Wyland Carrie L.; Macrae C. Neil; Demos Kathryn E.; Denny Bryan T.; Kelley William M. (2006). Medial prefrontal activity differentiates self from close others. *Social Cognitive and Affective Neuroscience*. https://doi.org/10.1093/scan/nsl001
45. Gillihan Seth J.; Farah Martha J. (2005). Is Self Special? A Critical Review of Evidence From Experimental Psychology and Cognitive Neuroscience.. *Psychological Bulletin*. https://doi.org/10.1037/0033-2909.131.1.76
46. Northoff Georg; Bermpohl Felix (2004). Cortical midline structures and the self. *Trends in Cognitive Sciences*. https://doi.org/10.1016/j.tics.2004.01.004
47. Raichle Marcus E.; MacLeod Ann Mary; Snyder Abraham Z.; Powers William J.; Gusnard Debra A.; Shulman Gordon L. (2001). A default mode of brain function. *Proceedings of the National Academy of Sciences*. https://doi.org/10.1073/pnas.98.2.676
48. Ryan Richard M.; Deci Edward L. (2000). Self-determination theory and the facilitation of intrinsic motivation, social development, and well-being.. *American Psychologist*. https://doi.org/10.1037/0003-066x.55.1.68
49. Campbell Jennifer D.; Trapnell Paul D.; Heine Steven J.; Katz Ilana M.; Lavallee Loraine F.; Lehman Darrin R. (1996). Self-concept clarity: Measurement, personality correlates, and cultural boundaries.. *Journal of Personality and Social Psychology*. https://doi.org/10.1037/0022-3514.70.1.141
50. Markus Hazel R.; Kitayama Shinobu (1991). Culture and the self: Implications for cognition, emotion, and motivation.. *Psychological Review*. https://doi.org/10.1037/0033-295x.98.2.224
51. Amin Saman; Baseer Amber; Ilyas Uzma; Ahmed Irfan (2024). MEANING IN MEANINGLESSNESS: UNIVERSITY STUDENTS’ ENCOUNTER WITH NIHILISM. *Journal of Population Therapeutics and Clinical Pharmacology*. https://doi.org/10.53555/jptcp.v31i6.6433
52. Smith William R; Sisti Dominic (2020). Ethics and ego dissolution: the case of psilocybin. *Journal of Medical Ethics*. https://doi.org/10.1136/medethics-2020-106070
53. Diehl Manfred; Hay Elizabeth L. (2011). Self-Concept Differentiation and Self-Concept Clarity across Adulthood: Associations with Age and Psychological Well-Being. *The International Journal of Aging and Human Development*. https://doi.org/10.2190/ag.73.2.b
54. McMahan Ethan A.; Renken Maggie DeHart (2011). Eudaimonic conceptions of well-being, meaning in life, and self-reported well-being: Initial test of a mediational model. *Personality and Individual Differences*. https://doi.org/10.1016/j.paid.2011.05.020
55. Flury Judith M.; Ickes William (2007). Having a weak versus strong sense of self: The sense of self scale (SOSS). *Self and Identity*. https://doi.org/10.1080/15298860601033208
56. Silvia Paul J.; Gendolla Guido H. E. (2001). On Introspection and Self-Perception: Does Self-Focused Attention Enable Accurate Self-Knowledge?. *Review of General Psychology*. https://doi.org/10.1037/1089-2680.5.3.241
57. Harmon-Jones Eddie; Simon Linda; Greenberg Jeff; Pyszczynski Tom; Solomon Sheldon; McGregor Holly (1997). Terror management theory and self-esteem: Evidence that increased self-esteem reduced mortality salience effects.. *Journal of Personality and Social Psychology*. https://doi.org/10.1037/0022-3514.72.1.24

---

## PHỤ LỤC

### Phụ lục A — Kho dữ liệu và mã nguồn

| Thành phần | Đường dẫn |
|---|---|
| Dữ liệu thô (100 bản ghi mô phỏng) | `04_data/raw/INT-001.json` … `INT-100.json` |
| Dữ liệu đã xử lý | `04_data/processed/interview-summary.csv` |
| Từ điển dữ liệu | `04_data/data-dictionary.md` |
| Nguồn dữ liệu | `04_data/sources.csv` |
| Script sinh dữ liệu mô phỏng | `05_code/collect_data.py` |
| Script phân tích | `05_code/analysis.py` |
| Script tổng quan văn liệu | `05_code/rebuild_literature.py`, `05_code/build_literature.py` |
| Kết quả máy đọc được | `07_results/results.json` |
| Bảng kết quả | `07_results/table-4.1-descriptives.csv` … `table-4.5-subgroups.csv` |
| Hình kết quả | `06_figures/fig-01-scatter-scc-ui.png`, `fig-02-box-profile.png`, `fig-03-robustness-forest.png` |
| Danh mục hình | `06_figures/figure-index.csv` |

### Phụ lục B — Tóm tắt phát hiện chính

- Tương quan UI–SCC: r = 0,072; p = 0,475; KTC 95% [−0,126; 0,265].
- Hồi quy đơn: β = 0,053; SE HC3 = 0,075; p = 0,474; R² = 0,005.
- Hồi quy có kiểm soát: β(UI) = 0,020; p = 0,797; R² = 0,092; F = 1,354; p = 0,242.
- ANOVA theo hồ sơ: F = 0,561; p = 0,572; η² = 0,011.
- 11 đặc tả độ bền: khoảng tin cậy của hệ số UI đều chứa 0.
- Kết luận giả thuyết: H1 được ủng hộ về lý luận; H2 bị bác bỏ; H3 chưa kiểm định.
