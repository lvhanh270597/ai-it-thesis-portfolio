# CÁI TÔI KHÔNG TỒN TẠI VÀ VŨ TRỤ VÔ TRI: NGHIÊN CỨU ĐA KHÍA CẠNH VỀ BẢN CHẤT CÁI TÔI TRONG ĐỜI SỐNG, TÂM LINH VÀ KHOA HỌC

**BỘ GIÁO DỤC VÀ ĐÀO TẠO — ĐẠI HỌC KINH TẾ THÀNH PHỐ HỒ CHÍ MINH**

**Bài nghiên cứu trình bày theo format luận văn hướng ứng dụng UEH**

**Chuyên ngành:** Triết học — **Hướng đào tạo:** Nghiên cứu

**Thời điểm hoàn thành:** 17/12/2026

---

## LỜI CAM ĐOAN

Tôi cam đoan rằng nội dung nghiên cứu này do chính tôi thực hiện. Về nguồn dữ liệu và bằng chứng, tôi xin nêu rõ ba điểm:

1. **Dữ liệu định lượng trong Phụ lục A (n = 100) là bộ thí điểm mô phỏng** (seed 42), không phải dữ liệu phỏng vấn người thật và không chứa thông tin cá nhân. Mọi kết quả thống kê từ bộ dữ liệu này chỉ có giá trị minh họa quy trình và **không dùng để kết luận về dân số người thật**.
2. **Tài liệu tham khảo** được xây dựng từ Crossref REST API; mỗi DOI được đối chiếu lại trước khi ghi nhận. Tôi không tự tạo nguồn, không chỉnh sửa số liệu và không che giấu kết quả trái với kỳ vọng.
3. **Kết quả trên dữ liệu mô phỏng** (bao gồm việc H2 không được ủng hộ) được báo cáo đầy đủ và diễn giải trung thực; H2 chưa được kiểm định trên dữ liệu người thật, H3 chưa được kiểm định vì dữ liệu không có biến can thiệp và không có biến an sinh tinh thần.

---

## MỤC LỤC

1. **Tóm tắt**
2. **Abstract**
3. **Chương 1: Giới thiệu nghiên cứu**
   - 1.1 Lý do chọn đề tài
   - 1.2 Vấn đề nghiên cứu
   - 1.3 Mục tiêu nghiên cứu
   - 1.4 Câu hỏi nghiên cứu
   - 1.5 Giả thuyết nghiên cứu
   - 1.6 Đóng góp của nghiên cứu
   - 1.7 Đối tượng và phạm vi nghiên cứu
   - 1.8 Kết cấu của bài nghiên cứu
4. **Chương 2: Tổng quan lý thuyết và nghiên cứu liên quan**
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
5. **Chương 3: Phương pháp nghiên cứu**
   - 3.1 Dữ liệu và định nghĩa biến số
   - 3.2 Mô hình nghiên cứu
   - 3.3 Phương pháp nghiên cứu
6. **Chương 4: Thảo luận và tổng hợp kết quả**
   - 4.1 Tổng hợp bằng chứng về cái tôi từ ba khía cạnh
   - 4.2 Thảo luận về giả thuyết H1
   - 4.3 Thảo luận về giả thuyết H2
   - 4.4 Thảo luận về giả thuyết H3
   - 4.5 Về mệnh đề "cuộc sống này là giả" và vũ trụ vô tri
7. **Chương 5: Kết luận và hàm ý**
   - 5.1 Kết luận và trả lời các giả thuyết
   - 5.2 Hàm ý cho giáo dục, quản trị và đời sống cá nhân
   - 5.3 Hạn chế và hướng phát triển
8. **Tài liệu tham khảo**
9. **Phụ lục A — Thí điểm phương pháp trên dữ liệu mô phỏng (không phải kết quả thực nghiệm)**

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
| Bảng A.1 | Thống kê mô tả các biến mô phỏng (n = 100) |
| Bảng A.2 | Kết quả hồi quy OLS với sai số chuẩn HC3 (rút gọn) |
| Bảng A.3 | Thống kê theo hồ sơ cái tôi |
| Bảng A.4 | Kiểm định tính bền vững của hệ số UI |
| Bảng 5.1 | Kết luận về các giả thuyết H1–H3 |

### Danh mục hình

| Hình | Nội dung | Tệp |
|---|---|---|
| Hình A.1 | Quan hệ giữa UI và SCC (kèm đường hồi quy và khoảng tin cậy 95%) | `hinh/cai-toi/fig-01-scatter-scc-ui.png` |
| Hình A.2 | Phân phối SCC theo hồ sơ cái tôi | `hinh/cai-toi/fig-02-box-profile.png` |
| Hình A.3 | Độ bền của hệ số UI qua 11 đặc tả hồi quy | `hinh/cai-toi/fig-03-robustness-forest.png` |

---

## TÓM TẮT

Nghiên cứu xuất phát từ một yêu cầu triết học triệt để: chứng minh rằng cái tôi không tồn tại, rằng cuộc sống này là giả, và rằng vũ trụ vẫn vận hành theo các nguyên tắc vô tri bất kể con người có sống hay không. Mục tiêu của bài nghiên cứu là chuyển yêu cầu đó thành một điều tra học thuật có thể kiểm tra được: phân biệt các nghĩa của "cái tôi không tồn tại", tổng hợp bằng chứng từ đời sống, tâm linh và khoa học, và đánh giá xem bằng chứng ấy cho phép kết luận đến đâu.

Về phương pháp, nghiên cứu kết hợp ba hướng: (1) tổng quan 57 tài liệu khoa học đã kiểm chứng qua Crossref API thuộc ba nhóm — khoa học thần kinh/nhận thức, tâm linh/tôn giáo và tâm lý học ứng dụng; (2) minh họa quy trình phân tích trên bộ dữ liệu thí điểm mô phỏng gồm 100 bản ghi phỏng vấn giả lập (seed 42) với hai biến định lượng SCC và UI, trình bày tại Phụ lục A như minh họa phương pháp, không phải kết quả thực nghiệm; (3) thảo luận triết học theo ba tầng thực thể — hiện tượng — chức năng và các thang đo SCC, UI.

Trên bộ dữ liệu mô phỏng ở Phụ lục A, UI và SCC hầu như không tương quan: r = 0,072 (p = 0,475), khoảng tin cậy 95% [−0,126; 0,265]; hồi quy đơn cho β = 0,053 (p = 0,474) và R² = 0,005; mô hình có kiểm soát không cải thiện đáng kể (R² = 0,092; F = 1,354; p = 0,242); khác biệt SCC giữa ba hồ sơ cái tôi không có ý nghĩa thống kê (ANOVA F = 0,561; p = 0,572; η² = 0,011). Vì SCC và UI được sinh độc lập trong mô phỏng, kết quả này chỉ xác nhận quy trình phân tích không tạo ra tương quan từ nhiễu; **H2 chưa được kiểm định trên dữ liệu người thật**, **H3 chưa được kiểm định** vì thiếu dữ liệu can thiệp và an sinh, còn **H1** là giả thuyết bản thể học nên được thảo luận định tính.

Về mặt lý luận, bài nghiên cứu lập luận rằng không thể có "chứng minh" theo nghĩa toán học cho mệnh đề "cái tôi không tồn tại"; điều có thể làm là phân biệt cái tôi như thực thể (không tìm thấy cơ sở) với cái tôi như hiện tượng/cấu trúc (có thực trong trải nghiệm và có chức năng). Vũ trụ vô tri không hàm ý rằng đời sống là giả theo nghĩa đạo đức, mà đặt con người trước trách nhiệm tự tạo ý nghĩa. Hàm ý nhấn mạnh giáo dục năng lực phản tư và chánh niệm phải dựa trên can thiệp được kiểm chứng, không dựa trên hứa hẹn hiệu quả chưa có bằng chứng.

**Từ khóa:** cái tôi; vô ngã; vũ trụ vô tri; thang đo SCC; tan rã cái tôi; chủ nghĩa hiện sinh; giáo dục phản tư.

---

## ABSTRACT

This study addresses a radical philosophical demand: to demonstrate that the self does not exist, that life is an illusion, and that the universe continues to operate under indifferent physical laws regardless of human existence. The study reframes that demand as a testable scholarly inquiry: it disambiguates what "the self does not exist" can mean, synthesises evidence across everyday life, spiritual traditions and science, and assesses how far the evidence warrants conclusions.

Methodologically, the study combines three strands: (1) a review of 57 peer-reviewed sources verified through the Crossref REST API across cognitive neuroscience, spiritual/religious studies and applied psychology; (2) an illustration of the analytical procedure on a simulated pilot dataset of 100 interview records (seed 42) measuring self-concept clarity (SCC) and universe indifference (UI), reported in Appendix A as a methodological illustration rather than empirical evidence; and (3) philosophical discussion across the substance–phenomenon–function distinction.

On the simulated dataset in Appendix A, UI and SCC show essentially no association: r = 0.072 (p = 0.475), 95% CI [-0.126, 0.265]; the simple regression yields β = 0.053 (p = 0.474), R² = 0.005. The controlled model does not improve fit (R² = 0.092; F = 1.354; p = 0.242), and SCC does not differ significantly across the three self-profiles (ANOVA F = 0.561; p = 0.572; η² = 0.011). Because SCC and UI were generated independently in the simulation, this result only confirms that the analytical pipeline does not manufacture correlation from noise; H2 remains untested on human data, H3 cannot be tested because no educational intervention or well-being variables are present, and H1 is an ontological claim discussed qualitatively.

Theoretically, the study argues that no mathematical-style proof of "the self does not exist" is available; what can be established is the distinction between the self as substance (for which no independent substrate is found) and the self as a dynamic, functional phenomenon. Cosmic indifference does not make life "false" in a moral sense; it places the burden of meaning-making on human beings. Implications stress that reflective education and mindfulness programmes should rest on evidence-based interventions rather than unverified promises.

**Keywords:** self; anatta; cosmic indifference; self-concept clarity; ego dissolution; existentialism; reflective education.

---

## CHƯƠNG 1: GIỚI THIỆU NGHIÊN CỨU

### 1.1 Lý do chọn đề tài

Con người dành phần lớn đời sống để nói về "tôi": tôi muốn, tôi sợ, tôi đã chọn, tôi là ai. Ngôn ngữ, pháp luật, kinh tế và đạo đức đều vận hành giả định rằng tồn tại một cái tôi tương đối ổn định, có thể quy trách nhiệm, có thể ký hợp đồng và có thể được ghi nhận công trạng. Chính vì vậy, yêu cầu "hãy chứng minh cái tôi không tồn tại" từng được xem là nghịch lý: nếu cái tôi không tồn tại thì ai là người đang yêu cầu chứng minh?

Nghịch lý đó không mới. Các truyền thống triết học và tôn giáo phương Đông đã đặt câu hỏi về cái tôi từ rất sớm. Phật giáo nói tới *anatta* (vô ngã): không có một thực thể bất biến, độc lập nằm sau các hiện tượng tâm lý và thân thể. Triết học hiện sinh phương Tây, nhất là Sartre, lại khẳng định "tồn tại đi trước bản chất": con người không có sẵn một bản chất đóng khung, mà tự tạo mình qua lựa chọn trong bối cảnh vô nghĩa. Khoa học thần kinh hiện đại đóng góp một góc nhìn thứ ba: cái tôi không phải một vật thể trong não mà là một mô hình động, được dựng lên bởi các mạng lưới thần kinh trong tương tác với môi trường, và có thể thay đổi hoặc tan rã dưới tác động của thiền định, ảo giác thực nghiệm hay tổn thương não.

Bài nghiên cứu không đứng về phía một trường phái nào. Nó xuất phát từ câu hỏi gốc — "Hãy chứng minh cái tôi không tồn tại, và cuộc sống này là giả. Vũ trụ không quan trọng con người có sống hay không và nó vẫn tồn tại và vận hành với các nguyên tắc vô tri" — và nhận thấy câu hỏi này chứa ba mệnh đề cần tách bạch: (i) cái tôi không tồn tại; (ii) cuộc sống này là giả; (iii) vũ trụ vô tri và thờ ơ với con người. Ba mệnh đề thuộc ba cấp độ khác nhau: bản thể học, nhận thức luận và hiện tượng học. Gộp chúng lại sẽ dẫn tới ngộ biện; tách bạch chúng cho phép kiểm tra phần nào có bằng chứng thực nghiệm, phần nào chỉ có thể phân tích khái niệm.

Về mặt thực tiễn, chủ đề có ý nghĩa trong bối cảnh nhiều xã hội đang đối diện khủng hoảng ý nghĩa, cô đơn và lo âu ở giới trẻ. Sự nhận thức rằng vũ trụ không có kế hoạch riêng cho con người có thể là nguồn lo âu, nhưng cũng có thể là nguồn giải phóng nếu được đồng hành với giáo dục triết lý phản tư. Nghiên cứu này vì vậy vừa có ý nghĩa lý thuyết (làm rõ các cấp độ của cái tôi) vừa có ý nghĩa thực tiễn (đặt cơ sở cho các chương trình giáo dục phản tư có trách nhiệm).

### 1.2 Vấn đề nghiên cứu

Vấn đề trung tâm của bài nghiên cứu là: **cái tôi có tồn tại như một thực thể độc lập có cơ sở vật chất riêng hay không, và nếu cái tôi chỉ là một cấu trúc hiện tượng thì điều đó có đủ để nói rằng cuộc sống "là giả" hay không?**

Trong các nghiên cứu hiện có, có ba khoảng trống:

- **Thứ nhất**, các nghiên cứu thần kinh học thường mô tả cơ chế của tự quy chiếu (self-referential processing) và mạng lưới chế độ mặc định (DMN) nhưng ít khi nối kết với câu hỏi bản thể học "cái tôi có tồn tại không". Ngược lại, các nghiên cứu triết học phương Đông và phương Tây thường lý luận trên văn bản mà ít đối chiếu với dữ liệu thực nghiệm.
- **Thứ hai**, khái niệm "vũ trụ vô tri" ít được chuyển thành biến đo lường được. Các thang đo hiện có về lòng tự trọng hay ý nghĩa cuộc sống không trực tiếp đo mức độ chấp nhận rằng vũ trụ không quan tâm tới con người.
- **Thứ ba**, phần lớn tài liệu hiện có được công bố bằng tiếng Anh, trong khi câu hỏi về cái tôi và vũ trụ vô tri được đặt ra rất tự nhiên trong bối cảnh văn hóa Á Đông nơi Phật giáo và Nho giáo có ảnh hưởng sâu. Nghiên cứu này cố gắng tổng hợp tài liệu xuyên văn hóa, đồng thời thừa nhận thẳng thắn rằng kho tài liệu được kiểm chứng hiện chưa có nghiên cứu thực nghiệm định lượng nào tại Việt Nam.

### 1.3 Mục tiêu nghiên cứu

Mục tiêu tổng quát của bài nghiên cứu là làm rõ bản chất của cái tôi và hàm ý của nó trước vũ trụ vô tri, thông qua một khung phân tích đa tầng kết hợp tổng quan tài liệu, dữ liệu định lượng thí điểm và thảo luận triết học.

Các mục tiêu cụ thể gồm:

1. Phân biệt các nghĩa của mệnh đề "cái tôi không tồn tại" (thực thể học, hiện tượng học, chức năng) và xác định nghĩa nào có thể kiểm tra bằng bằng chứng thực nghiệm.
2. Tổng hợp 57 nghiên cứu đã kiểm chứng qua Crossref về cái tôi, vô ngã, tan rã cái tôi, DMN, ý nghĩa cuộc sống và vũ trụ vô tri, nhóm theo ba khía cạnh: khoa học, tâm linh và đời sống thường nhật.
3. Minh họa quy trình ước lượng mối quan hệ giữa mức độ nhận thức vũ trụ vô tri (UI) và mức độ rõ ràng của cái tôi (SCC) trên bộ dữ liệu thí điểm mô phỏng (n = 100) tại Phụ lục A, kèm kiểm định độ bền qua nhiều đặc tả, như minh họa phương pháp chứ không phải kết quả thực nghiệm.
4. Đề xuất hàm ý cho giáo dục phản tư, cho doanh nghiệp và cho cá nhân người thực hành, có gắn rõ điều kiện áp dụng và rủi ro, dựa trên tổng quan tài liệu và minh họa phương pháp (kể cả kết quả âm).

### 1.4 Câu hỏi nghiên cứu

Nghiên cứu trả lời các câu hỏi sau:

- **CH1:** Mệnh đề "cái tôi không tồn tại" có thể được hiểu theo những nghĩa nào, và bằng chứng hiện có ủng hộ đến đâu?
- **CH2:** Mức độ nhận thức về một vũ trụ vô tri (UI) có tương quan nghịch với mức độ rõ ràng của cái tôi (SCC) như giả thuyết hay không?
- **CH3:** Mối quan hệ giữa cái tôi và ý nghĩa cuộc sống có khác biệt theo hồ sơ quan điểm (cái tôi là bản chất / cấu trúc / rỗng) và theo nền văn hóa không?
- **CH4:** Tổng quan lý thuyết và minh họa phương pháp cho phép rút ra hàm ý nào cho giáo dục phản tư và quản trị?

### 1.5 Giả thuyết nghiên cứu

- **H1 (bản thể học — thảo luận định tính):** Cái tôi không có cơ sở vật chất độc lập; cái tôi là một cấu trúc hiện tượng được tạo nên bởi hoạt động của não, cơ thể và môi trường xã hội.
- **H2 (định lượng — chưa kiểm định trên dữ liệu người thật):** Trải nghiệm vũ trụ vô tri (UI) tương quan nghịch với SCC: rho < −0,30 và p < 0,05.
- **H3 (can thiệp — chưa kiểm định trong dữ liệu này):** Giáo dục nhận thức về giới hạn của cái tôi cải thiện an sinh tinh thần tốt hơn giáo dục củng cố cái tôi truyền thống.

Cần nói rõ ngay từ đầu: H2 được đặt ra như một dự báo khoa học có thể bị bác bỏ, không phải một niềm tin cần chứng minh. H2 chưa được kiểm định trên dữ liệu người thật; bộ dữ liệu mô phỏng ở Phụ lục A chỉ minh họa quy trình phân tích. H3 cần dữ liệu can thiệp mà bộ dữ liệu hiện có không cung cấp. H1 không thể "chứng minh" theo nghĩa toán học; nó được đánh giá bằng bằng chứng hội tụ và phản biện khái niệm.

### 1.6 Đóng góp của nghiên cứu

**Về học thuật**, bài nghiên cứu có ba đóng góp:

- Thứ nhất, xây dựng một khung phân biệt ba tầng của cái tôi (thực thể — hiện tượng — chức năng), giúp tránh nhập nhằng giữa "không tồn tại" theo nghĩa bản thể và "không tồn tại được chứng minh" theo nghĩa thực nghiệm.
- Thứ hai, tạo lập một kho tài liệu được kiểm chứng có thể tái lập: mỗi bản ghi có DOI, được đối chiếu trực tiếp với Crossref API, có nhãn khía cạnh (khoa học / tâm linh / đời thường) và mô tả ngắn dữ liệu, phương pháp, phát hiện chính.
- Thứ ba, cung cấp một quy trình phân tích minh bạch cho dữ liệu thí điểm: quy trình phân tích công khai, seed cố định, bảng kết quả máy đọc được và ba hình kết quả, kèm báo cáo trung thực cả kết quả âm.

**Về thực tiễn**, bài nghiên cứu đưa ra các hàm ý cho giáo dục phản tư, cho doanh nghiệp và cho cá nhân người thực hành, nhấn mạnh rằng các chương trình can thiệp về cái tôi phải được đánh giá bằng bằng chứng thực nghiệm và phải thử nghiệm trên mẫu người thật trước khi triển khai diện rộng.

### 1.7 Đối tượng và phạm vi nghiên cứu

- **Đối tượng nghiên cứu:** cái tôi như hiện tượng tâm lý - triết học; mối quan hệ giữa nhận thức vũ trụ vô tri (UI) và độ rõ ràng của cái tôi (SCC).
- **Đơn vị phân tích:** tài liệu khoa học và bản ghi phỏng vấn mô phỏng (n = 100; Phụ lục A).
- **Phạm vi không gian:** không gian học thuật quốc tế (tài liệu tiếng Anh trên Crossref) và bối cảnh văn hóa Á - Âu được mô phỏng trong dữ liệu.
- **Phạm vi thời gian:** giai đoạn 1970–2026 đối với văn liệu; bộ dữ liệu thí điểm được sinh ngày 17/12/2026.
- **Giới hạn dữ liệu:** dữ liệu định lượng là bộ mô phỏng (seed 42), không phải người thật; không có biến tuổi, giới, can thiệp hay an sinh tinh thần.

### 1.8 Kết cấu của bài nghiên cứu

Bài nghiên cứu gồm năm chương. Chương 1 giới thiệu bối cảnh, vấn đề, mục tiêu, câu hỏi và giả thuyết nghiên cứu. Chương 2 trình bày tổng quan lý thuyết và 57 nghiên cứu thực nghiệm đã kiểm chứng. Chương 3 mô tả dữ liệu, định nghĩa biến, mô hình và phương pháp phân tích. Chương 4 thảo luận và tổng hợp kết quả từ tổng quan tài liệu, gồm thảo luận H1–H3 và mệnh đề về vũ trụ vô tri; phần minh họa quy trình phân tích trên dữ liệu mô phỏng được đặt tại Phụ lục A. Chương 5 kết luận, trả lời các giả thuyết, đưa ra hàm ý và nêu hạn chế.

---

## CHƯƠNG 2: TỔNG QUAN LÝ THUYẾT VÀ NGHIÊN CỨU LIÊN QUAN

### 2.1 Các khái niệm cơ bản

#### 2.1.1 Khái niệm và cách lượng hóa cái tôi (X)

"Cái tôi" trong tiếng Việt gộp ít nhất ba khái niệm khác nhau trong các truyền thống khoa học. Thứ nhất là **cái tôi như thực thể** (*ego* hay *self* theo nghĩa bản thể): một chủ thể bền vững, có bản sắc riêng, là trung tâm của trải nghiệm. Thứ hai là **cái tôi hiện tượng học** (*minimal self*): cảm giác tối thiểu "tôi đang trải nghiệm, tôi đang hành động, tôi đang ở trong cơ thể này". Thứ ba là **cái tôi tự sự** (*narrative self*): câu chuyện mà cá nhân kể về bản thân qua thời gian, gắn với ký ức tự truyện và bản sắc xã hội.

Trong tâm lý học, một trong những khái niệm được đo lường rộng rãi nhất là **Self-Concept Clarity (SCC)** — độ rõ ràng, ổn định và nhất quán của khái niệm bản thân (Campbell và cộng sự, 1996). SCC cao nghĩa là con người biết mình là ai, các đặc điểm của bản thân ăn khớp với nhau; SCC thấp gắn với lo âu, dao động cảm xúc và dễ bị ảnh hưởng xã hội. Nghiên cứu của Diehl và Hay (2011) cho thấy SCC thay đổi theo tuổi trưởng thành; Ritchie và Sedikides (2010) ghi nhận SCC làm trung gian giữa căng thẳng và an sinh chủ quan; Usborne và Taylor (2010) cho thấy bản sắc văn hóa rõ ràng hỗ trợ SCC. Ngoài SCC, các nghiên cứu còn dùng thang **Sense of Self Scale** (Flury và Ickes, 2007) để đo cảm giác về cái tôi mạnh/yếu, thang **Self-Compassion** để đo thái độ không phán xét với bản thân, và **Ego-Dissolution Inventory (EDI)** (Nour và cộng sự, 2016) để đo mức độ tan rã cái tôi trong trải nghiệm thiền định sâu hoặc dưới tác động của psychedelics. Ở cấp độ thần kinh, tự quy chiếu được đo qua các hoạt động fMRI trong mạng lưới chế độ mặc định (DMN) (Raichle và cộng sự, 2001), đặc biệt là vùng vỏ não trán giữa bên trong (mPFC) và vùng sau võng mạc (PCC) (Northoff và Bermpohl, 2004; Andrews-Hanna và cộng sự, 2010).

Trong nghiên cứu này, biến cái tôi được lượng hóa bằng điểm SCC (thang 1–7). SCC không đo "cái tôi có tồn tại hay không", mà đo mức độ rõ ràng của cái tôi mà một người báo cáo. Đó là một phân biệt quan trọng: một người có thể báo cáo SCC rất thấp (cảm giác "không biết mình là ai") mà vẫn tin rằng mình có một cái tôi; ngược lại, một người tin cái tôi chỉ là cấu trúc vẫn có thể có SCC cao nhờ có hệ thống giá trị ổn định.

#### 2.1.2 Khái niệm và cách lượng hóa vũ trụ vô tri (Y)

"Vũ trụ vô tri" trong câu hỏi gốc không phải một khái niệm khoa học vật lý mà là một khái niệm triết học: vũ trụ không có ý chí, không có dự định, không quan tâm tới sự sống hay cái chết của con người; nó vận hành theo các quy luật không phụ thuộc vào kỳ vọng của con người. Trong triết học, đây là chủ đề của **sự bé nhỏ của con người trong vũ trụ** (cosmic insignificance), gắn với tên tuổi Sartre, Camus, và gần đây là các tranh luận phân tích về "ý nghĩa vũ trụ".

Để lượng hóa khía cạnh này, bài nghiên cứu sử dụng thang **Universe Indifference (UI)** (thang 1–10), đo mức độ một người đồng ý rằng vũ trụ không có kế hoạch riêng cho con người. Thang này được xây dựng cho bộ dữ liệu thí điểm; bài nghiên cứu thừa nhận nó chưa được kiểm định độ tin cậy trên mẫu người thật và do đó kết quả định lượng chỉ mang tính minh họa. Các nghiên cứu định tính dùng phỏng vấn bán cấu trúc để làm rõ cách con người diễn giải ý nghĩa khi chấp nhận rằng vũ trụ thờ ơ.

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

Kho tài liệu của bài nghiên cứu gồm 57 nghiên cứu được kiểm chứng qua Crossref, chia thành ba nhóm theo khía cạnh: 27 nghiên cứu khoa học thần kinh và nhận thức, 10 nghiên cứu tâm linh và tôn giáo, 20 nghiên cứu đời thường và tâm lý học ứng dụng. Việc phân nhóm mang tính tương đối vì nhiều nghiên cứu giao thoa giữa các nhóm; danh mục đầy đủ ở phần Tài liệu tham khảo.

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

Từ 57 nghiên cứu đã kiểm chứng, bài nghiên cứu xác định ba khoảng trống:

1. **Khoảng trống khái niệm:** chưa có khung thống nhất phân biệt cái tôi thực thể, cái tôi hiện tượng và cái tôi chức năng khi bàn về "cái tôi không tồn tại", khiến nhiều tranh luận trở nên ngộ biện.
2. **Khoảng trống thực nghiệm:** chưa có nhiều nghiên cứu đo trực tiếp mối quan hệ giữa nhận thức vũ trụ vô tri và cấu trúc cái tôi; các nghiên cứu hiện có chủ yếu tập trung vào SCC, lòng tự trọng hay ý nghĩa cuộc sống.
3. **Khoảng trống bối cảnh:** chưa có nghiên cứu thực nghiệm định lượng nào tại Việt Nam trong kho tài liệu được kiểm chứng, và chưa có nghiên cứu nào dùng dữ liệu can thiệp ngẫu nhiên để kiểm định hiệu quả của giáo dục phản tư về vô ngã.

Bài nghiên cứu không tuyên bố lấp đầy cả ba khoảng trống. Nó đóng góp vào khoảng trống thứ nhất bằng khung lý thuyết; minh họa quy trình cho khoảng trống thứ hai bằng một bộ dữ liệu thí điểm mô phỏng tại Phụ lục A; và xác nhận khoảng trống thứ ba như hướng nghiên cứu tiếp theo.

---

## CHƯƠNG 3: PHƯƠNG PHÁP NGHIÊN CỨU

### 3.1 Dữ liệu và định nghĩa biến số

#### 3.1.1 Nguồn dữ liệu và mẫu nghiên cứu

Nghiên cứu sử dụng ba nguồn dữ liệu:

1. **Nguồn văn liệu:** 57 nghiên cứu được tuyển chọn từ các truy vấn Crossref API. Mỗi DOI được kiểm chứng lại bằng lệnh gọi Crossref trước khi ghi nhận.
2. **Nguồn minh họa phương pháp:** bộ dữ liệu thí điểm mô phỏng gồm 100 bản ghi phỏng vấn giả lập (seed 42), trình bày tại Phụ lục A. Mỗi bản ghi gồm mã bản ghi, hồ sơ quan điểm về cái tôi (3 nhóm), điểm SCC, điểm UI, nền văn hóa, độ tự tin, độ dài phỏng vấn và trích đoạn phỏng vấn. Bộ dữ liệu này **không phải dữ liệu người thật**.
3. **Nguồn tổng hợp:** bảng thống kê và hình mô tả quy trình trong Phụ lục A.

Việc dùng dữ liệu mô phỏng chỉ nhằm mục đích minh họa quy trình phân tích, tái lập và kiểm định độ bền trước khi thu thập dữ liệu người thật đòi hỏi thủ tục đạo đức nghiên cứu. Bài nghiên cứu không trình bày bộ dữ liệu này như bằng chứng về con người thật. Điểm này được ghi rõ trong Lời cam đoan, Phụ lục A và phần hạn chế.

#### 3.1.2 Cách thức đo lường biến số

**Bảng 3.1: Định nghĩa và cách đo lường biến số**

| Loại biến | Tên biến | Ký hiệu | Cách đo lường / Đơn vị | Nguồn dữ liệu |
|---|---|---|---|---|
| Phụ thuộc | Self-Concept Clarity | SCC | Điểm tổng hợp thang 1–7 (mô phỏng) | Dữ liệu mô phỏng (Phụ lục A) |
| Độc lập chính | Universe Indifference | UI | Điểm tổng hợp thang 1–10 (mô phỏng) | Dữ liệu mô phỏng (Phụ lục A) |
| Phân loại | Hồ sơ quan điểm cái tôi | profile | 3 nhóm: ego_as_essence / ego_as_construct / ego_as_empty | Dữ liệu mô phỏng (Phụ lục A) |
| Kiểm soát | Sự tự tin vào quan điểm | confidence | Tỷ lệ 0–1 | Dữ liệu mô phỏng (Phụ lục A) |
| Kiểm soát | Thời lượng phỏng vấn | duration_min | Phút (70–110) | Dữ liệu mô phỏng (Phụ lục A) |
| Phân loại | Nền văn hóa | culture | Tây / Đông Á / Nam Á / Hữu biên | Dữ liệu mô phỏng (Phụ lục A) |

Lưu ý về thang đo: SCC và UI trong dữ liệu mô phỏng là điểm tổng hợp một câu, do đó không thể tính hệ số tin cậy Cronbach's alpha. Trong một nghiên cứu người thật, cần dùng thang nhiều câu đã được kiểm định (ví dụ SCCS của Campbell và cộng sự, 1996) và báo cáo độ tin cậy.

### 3.2 Mô hình nghiên cứu

Mô hình cơ sở kiểm định H2:

- **M1:** SCC = β₀ + β₁·UI + ε

Mô hình có kiểm soát:

- **M2:** SCC = β₀ + β₁·UI + β₂·confidence + β₃·duration_min + Σγₖ·cultureₖ + ε
- **M3:** M2 + Σδₘ·profileₘ
- **M4:** M4 bổ sung số hạng tương tác UI × profile để khám phá không gian kết quả.

Trong đó, biến văn hóa được mã hóa dummy với nhóm tham chiếu là "Tây"; biến hồ sơ với nhóm tham chiếu là "cái tôi là cấu trúc". Sai số chuẩn được ước lượng vững theo phương pháp HC3. Giả thuyết H2 được xem là được ủng hộ nếu hệ số β₁ âm, có ý nghĩa thống kê ở mức 5% và tương quan Pearson/Spearman đạt ngưỡng |r| ≥ 0,30 theo hướng âm. Các mô hình M1–M4 được dùng để minh họa quy trình trên dữ liệu mô phỏng ở Phụ lục A; kết quả không mang tính suy luận về người thật.

### 3.3 Phương pháp nghiên cứu

**Phương pháp 1: Tổng quan tài liệu có kiểm chứng (hệ thống hóa theo khía cạnh)**

- *Mục tiêu và ưu điểm:* tổng hợp bằng chứng đa ngành, tạo nền tảng khái niệm cho ba khía cạnh đời thường, tâm linh và khoa học; ưu điểm là có thể tái lập vì mọi DOI đều được kiểm chứng qua Crossref.
- *Thiết lập và kiểm định:* 50 truy vấn theo từ khóa (anatta, self-concept clarity, DMN, ego dissolution, meaning in life, cosmic insignificance, v.v.), lọc loại hình journal-article, năm ≥ 1970; tuyển chọn bản ghi theo mức độ liên quan; kiểm chứng từng DOI bằng API `https://api.crossref.org/works/{doi}`.
- *Ý nghĩa thực tiễn:* cung cấp cơ sở bằng chứng cho các đề xuất chính sách giáo dục và quản trị, tránh viện dẫn nguồn không thể kiểm chứng.

**Phương pháp 2: Hồi quy tuyến tính đa biến (OLS vững HC3)**

- *Mục tiêu và ưu điểm:* lượng hóa mối quan hệ giữa UI và SCC sau khi kiểm soát sự tự tin, thời lượng và nền văn hóa; ưu điểm là diễn giải trực tiếp hệ số và khoảng tin cậy.
- *Thiết lập và kiểm định:* ước lượng M1–M4; chẩn đoán đa cộng tuyến bằng VIF; kiểm định phương sai sai số thay đổi bằng Breusch–Pagan; kiểm định phân phối phần dư bằng Shapiro–Wilk và Jarque–Bera; kiểm định khác biệt giữa ba hồ sơ bằng ANOVA và Kruskal–Wallis; báo cáo kích thước hiệu ứng η². Với n = 100 và α = 0,05, công suất 80%, cỡ mẫu có thể phát hiện tương quan |r| xấp xỉ 0,277.
- *Ý nghĩa thực tiễn:* nếu hệ số UI có ý nghĩa, can thiệp truyền thông về vũ trụ vô tri có thể được thiết kế như một đòn bẩy giáo dục; nếu không, cần thận trọng trước các tuyên bố hiệu quả chưa được kiểm chứng.

**Phương pháp 3: Phân tích độ bền đa đặc tả (robustness)**

- *Mục tiêu và ưu điểm:* kiểm tra xem kết luận có phụ thuộc vào một đặc tả duy nhất hay không; ưu điểm là phát hiện các kết quả giả tạo do lựa chọn mô hình.
- *Thiết lập và kiểm định:* hồi quy phân vị tại q = 0,25; 0,50; 0,75; hồi quy vững Huber; winsorized 5–95%; loại outlier |z| > 3,5; bỏ biến duration_min; bootstrap 2.000 lần cho khoảng tin cậy của r; tương quan theo nhóm (hồ sơ và văn hóa).
- *Ý nghĩa thực tiễn:* giúp nhà hoạch định chính sách biết mức độ đáng tin cậy của bằng chứng trước khi dùng nó để phân bổ nguồn lực.

---

## CHƯƠNG 4: THẢO LUẬN VÀ TỔNG HỢP KẾT QUẢ

### 4.1 Tổng hợp bằng chứng về cái tôi từ ba khía cạnh

Kết quả tổng quan 57 nghiên cứu được kiểm chứng cho thấy ba khía cạnh của câu hỏi "cái tôi" không phủ định nhau mà bổ sung cho nhau ở các cấp độ phân tích khác nhau.

**Khía cạnh khoa học.** Khoa học thần kinh nhận thức không tìm thấy một trung tâm cái tôi đơn nhất trong não. Thay vào đó, cảm giác về cái tôi gắn với mạng lưới chế độ mặc định (DMN) và các mạng lưới cảm giác - vận động tham gia tự quy chiếu, ghi nhớ tự truyện và cảm giác "tôi ở trong cơ thể này" (Raichle và cộng sự, 2001; Andrews-Hanna và cộng sự, 2010; Northoff và Bermpohl, 2004). Các nghiên cứu về ảo giác toàn thân, split-brain và tan rã cái tôi dưới psilocybin hoặc thiền định cho thấy cảm giác về cái tôi có thể bị thay đổi hoặc tan rã khi hoạt động mạng lưới thay đổi (Ehrsson, 2007; Blanke và Metzinger, 2009; Lebedev và cộng sự, 2015; Nour và cộng sự, 2016). Bằng chứng này ủng hộ cách hiểu cái tôi là một mô hình động, có cơ chế thần kinh và chức năng sinh học - xã hội, chứ không phải một thực thể bất biến.

**Khía cạnh tâm linh.** Các truyền thống tâm linh đặt câu hỏi về cái tôi từ sớm. Phật giáo nguyên thủy dạy *anatta* (vô ngã): không có một tự ngã thường hằng, bất biến và độc lập trong năm uẩn, nhưng dòng tâm thức và nhân quả vẫn tiếp tục (Bond, 1983; Verhaeghen, 2017; Eerkes, 2001). Vô ngã không đồng nghĩa với hư vô mà hướng tới buông bỏ dính bám (Ghose, 2004) và có thể được đọc như một tiến trình giảm khổ đau khi đối thoại với tâm lý trị liệu (Donner, 2010; Morgan, 2010). Mô hình Nho giáo về cái tôi nhấn mạnh tu dưỡng trong quan hệ (Wang, 2021; Wang và Wang, 2020), còn các nghiên cứu về tái sinh và vô ngã cho thấy vô ngã không phủ nhận sự liên tục của dòng tâm thức. Đối thoại giữa Phật giáo và tâm lý học phương Tây vì vậy giàu tiềm năng nhưng cần tránh đồng nhất hóa các khung khái niệm (Zhang, 2025).

**Khía cạnh đời thường.** Tâm lý học ứng dụng cho thấy cái tôi đóng vai trò chức năng trong đời sống: độ rõ ràng của khái niệm bản thân (SCC) gắn với an sinh chủ quan, điều tiết quan hệ giữa căng thẳng và an sinh, thay đổi theo tuổi trưởng thành và gắn với bản sắc văn hóa (Campbell và cộng sự, 1996; Ritchie và Sedikides, 2010; Diehl và Hay, 2011; Usborne và Taylor, 2010). Lòng tự trọng và cái tôi có chức năng phòng vệ trước lo âu về cái chết (Harmon-Jones và cộng sự, 1997); ý nghĩa cuộc sống gắn với quan điểm an sinh hạnh phúc và khả năng tự phản tư (McMahan và Renken, 2011; Ryan và Deci, 2000); đối diện với hư vô luận không nhất thiết dẫn tới tuyệt vọng mà có thể thúc đẩy xây dựng ý nghĩa (Amin và cộng sự, 2024; Kahane, 2013). Thiền và chánh niệm cũng được ghi nhận gắn với mức độ rõ ràng cái tôi cao hơn (Hanley và Garland, 2017).

Tổng hợp ba khía cạnh, câu hỏi "cái tôi có tồn tại không" chỉ trả lời được khi chỉ rõ cấp độ: ở cấp thực thể, không tìm thấy cơ sở độc lập; ở cấp hiện tượng và chức năng, cái tôi có thật trong trải nghiệm và có hiệu lực trong đời sống đạo đức, pháp lý. Chính sự phân biệt này là đóng góp khung chính của bài nghiên cứu.

### 4.2 Thảo luận về giả thuyết H1

H1 không thể được kiểm định bằng hồi quy. Tuy nhiên, tổng quan tài liệu cho thấy ba dòng bằng chứng hội tụ ủng hộ cách hiểu cái tôi là cấu trúc hiện tượng chứ không phải thực thể:

- Các nghiên cứu fMRI cho thấy không có "trung tâm cái tôi" đơn nhất mà là mạng lưới phân tán, trong đó DMN đóng vai trò trung tâm trong tự quy chiếu.
- Các nghiên cứu tan rã cái tôi và ảo giác cơ thể cho thấy cảm giác về cái tôi có thể bị thay đổi hoặc tan rã khi hoạt động mạng lưới thay đổi.
- Các nghiên cứu split-brain cho thấy tính thống nhất của cái tôi không được bảo đảm bởi cấu trúc não.

Ba dòng bằng chứng này không "chứng minh" cái tôi không tồn tại. Chúng ủng hộ phân biệt: cái tôi không tồn tại như một thực thể bất biến độc lập, nhưng tồn tại như một hiện tượng/cấu trúc có chức năng. Các truyền thống tâm linh (vô ngã, hiện sinh) và khoa học không mâu thuẫn khi ở trên hai cấp độ phân tích khác nhau: cấp bản thể học và cấp hiện tượng học/chức năng.

### 4.3 Thảo luận về giả thuyết H2

Vì chưa có dữ liệu người thật, H2 chưa được kiểm định thực chất trong bài nghiên cứu này. Bộ dữ liệu mô phỏng tại Phụ lục A được sinh với SCC và UI độc lập (seed 42), nên kết quả r ≈ 0 và việc H2 không được ủng hộ trên bộ dữ liệu đó là hệ quả tất yếu của thiết kế mô phỏng, không phải phát hiện thực nghiệm về con người. Giá trị của thí điểm nằm ở chỗ minh họa quy trình phân tích, kiểm tra chẩn đoán và độ bền, đồng thời cho thấy quy trình không tự tạo ra tương quan từ nhiễu.

Về mặt thực chất, mối quan hệ giữa nhận thức vũ trụ vô tri và cấu trúc cái tôi vẫn là câu hỏi thực nghiệm còn bỏ ngỏ. Nhận thức rằng vũ trụ thờ ơ có thể đồng hành với nhiều kiểu cái tôi khác nhau — cái tôi vững vàng hơn, cái tôi lo âu hơn, hoặc không thay đổi gì — và không thể suy đoán từ triết học. Cần dữ liệu người thật với thang đo được kiểm định (SCCS của Campbell và cộng sự, 1996; thang UI nhiều câu) để trả lời H2.

### 4.4 Thảo luận về giả thuyết H3

H3 chưa được kiểm định vì bộ dữ liệu không có nhóm can thiệp, không có biến an sinh tinh thần và không có phép đo trước - sau. Bài nghiên cứu nêu rõ điều này thay vì trình bày một kết quả không có căn cứ. Thiết kế phù hợp cho H3 là thử nghiệm ngẫu nhiên có nhóm chứng, đo trước - sau bằng thang SCC, thang an sinh và thang ý nghĩa cuộc sống được kiểm định.

### 4.5 Về mệnh đề "cuộc sống này là giả" và vũ trụ vô tri

Thảo luận triết học từ tổng quan tài liệu gợi ý phân biệt ba nghĩa của "giả":

1. **Giả về bản thể luận:** không có nền tảng siêu hình cho sự tồn tại. Ở nghĩa này, "giả" là hệ quả của việc vũ trụ không có mục đích sẵn; nhưng từ "vũ trụ không có mục đích cho tôi" không suy ra "trải nghiệm của tôi không có thật".
2. **Giả về đạo đức:** không có luật vũ trụ thưởng thiện phạt ác. Đây là một mệnh đề đúng theo thế giới quan khoa học, nhưng không phủ nhận tính hiện thực của đau khổ, tình yêu hay trách nhiệm giữa người với người.
3. **Giả về nhận thức:** người ta có thể sống trong ảo tưởng về một cái tôi bất biến. Ở nghĩa này, "cuộc sống là giả" là một chẩn đoán về mức độ tự nhận thức, có thể giảm bớt qua giáo dục phản tư và thực hành chánh niệm.

Đây là nơi bài nghiên cứu nối kết với chủ nghĩa hiện sinh: vũ trụ vô tri không giải phóng con người khỏi trách nhiệm, mà đặt toàn bộ trách nhiệm tạo nghĩa lên con người. Nó cũng nối kết với Phật giáo: vô ngã không có nghĩa là hư vô, mà là giải phóng khỏi bám víu vào một cái tôi cố định.
---

## CHƯƠNG 5: KẾT LUẬN VÀ HÀM Ý

### 5.1 Kết luận và trả lời các giả thuyết

**Bảng 5.1: Kết luận về các giả thuyết**

| Giả thuyết | Nội dung | Kết luận | Căn cứ |
|---|---|---|---|
| H1 | Cái tôi không có cơ sở vật chất độc lập; là cấu trúc hiện tượng | **Được ủng hộ về mặt lý luận** (không kiểm định lượng trực tiếp) | Tổng quan 57 nghiên cứu; chưa có dữ liệu người thật |
| H2 | UI tương quan nghịch với SCC (rho < −0,30; p < 0,05) | **Chưa kiểm định trên dữ liệu người thật**; thí điểm mô phỏng không ủng hộ H2 (r = 0,072; p = 0,475) nhưng chỉ minh họa quy trình | Phụ lục A; văn hiến nền |
| H3 | Giáo dục về giới hạn cái tôi cải thiện an sinh | **Chưa kiểm định** | Dữ liệu không có biến can thiệp/an sinh |

Về H1, bài nghiên cứu kết luận rằng mệnh đề "cái tôi không tồn tại" chỉ đúng khi được hiểu là: không có một thực thể bất biến, độc lập, đơn nhất làm chủ thể của trải nghiệm. Khi hiểu cái tôi là một cấu trúc hiện tượng - chức năng được dựng lên bởi não, cơ thể và xã hội, thì nó "có thật" trong trải nghiệm và có hiệu lực trong đời sống đạo đức, pháp lý. Bác bỏ cái tôi thực thể không đồng nghĩa với bác bỏ trải nghiệm, trách nhiệm hay giá trị.

Về H2, bài nghiên cứu chưa có dữ liệu người thật để kết luận. Thí điểm mô phỏng ở Phụ lục A cho kết quả không ủng hộ H2 (r = 0,072; p = 0,475; β = 0,053; p = 0,474), nhưng vì SCC và UI được sinh độc lập nên đây là kiểm tra kỹ thuật của quy trình, không phải bằng chứng khoa học về con người. Một nghiên cứu thực nghiệm với thang đo chuẩn hóa là cần thiết để trả lời H2.

Về H3, bài nghiên cứu không kết luận vội mà xác định đây là câu hỏi cần một nghiên cứu can thiệp riêng.

### 5.2 Hàm ý cho giáo dục, quản trị và đời sống cá nhân

Các hàm ý dưới đây được xây dựng từ tổng quan lý thuyết và minh họa phương pháp của bài nghiên cứu, kèm điều kiện áp dụng và rủi ro. Do kết quả định lượng đến từ dữ liệu mô phỏng, mọi hàm ý ở đây mang tính khung định hướng cho nghiên cứu và thí điểm, không phải khuyến nghị triển khai diện rộng.

#### 5.2.1 Đối với cơ quan quản lý và hoạch định chính sách

- **Khung:** Tích hợp giáo dục phản tư về cái tôi và ý nghĩa cuộc sống vào chương trình giáo dục phổ thông và đại học dưới dạng các module tự chọn, sau khi đã được thí điểm và đánh giá bằng thiết kế thử nghiệm ngẫu nhiên có nhóm chứng.
- **Căn cứ:** Thí điểm mô phỏng cho thấy không có quan hệ đủ mạnh giữa nhận thức vũ trụ vô tri và SCC (r = 0,072; p = 0,475), tức là không thể hứa hẹn hiệu quả cải thiện cái tôi chỉ bằng truyền thông về vũ trụ vô tri; tổng quan lý thuyết cũng chưa có bằng chứng can thiệp đủ mạnh cho H3. Chính sách không nên dựa trên các tuyên bố hiệu quả chưa được kiểm chứng.
- **Điều kiện áp dụng:** chỉ mở rộng khi có kết quả thử nghiệm ngẫu nhiên trên mẫu đủ lớn (ước lượng công suất cho các hiệu ứng nhỏ), có đo trước - sau, có nhóm chứng, và có đánh giá đạo đức giáo dục (tránh gây lo âu cho học sinh dễ bị tổn thương).
- **Rủi ro:** nội dung về vô ngã và vô nghĩa có thể gây hiểu lầm là cổ vũ hư vô chủ nghĩa hoặc buông bỏ trách nhiệm; cần khung sư phạm an toàn, có sự đồng hành của giáo viên được tập huấn và tham chiếu quy định hiện hành về nội dung giáo dục.

#### 5.2.2 Đối với doanh nghiệp và tổ chức

- **Khung:** Các chương trình phát triển nhân sự và lãnh đạo nên chuyển từ việc chỉ "củng cố cái tôi" sang cân bằng giữa bản lĩnh cá nhân và năng lực phản tư về giới hạn của chính mình.
- **Căn cứ:** Tổng quan tài liệu cho thấy cái tôi có chức năng tâm lý thiết thực (bảo vệ lòng tự trọng, duy trì bản sắc), còn thí điểm mô phỏng không cho thấy quan hệ giữa UI và SCC (β = 0,053; p = 0,474) và khác biệt theo hồ sơ cái tôi không có ý nghĩa (ANOVA p = 0,572). Doanh nghiệp không nên dùng các khóa "buông bỏ cái tôi" như một giải pháp năng suất được kiểm chứng; nếu triển khai, cần đo lường hiệu quả nội bộ.
- **Điều kiện áp dụng:** thiết kế pilot 8–12 tuần với nhóm chứng, đo SCC, căng thẳng và sự gắn kết công việc trước - sau; chỉ mở rộng khi có hiệu ứng dương và không có tác dụng phụ đáng kể.
- **Rủi ro:** nội dung phản tư có thể bị hiểu là khuyến khích thái độ thờ ơ với trách nhiệm công việc; cần gắn với mục tiêu hành vi rõ ràng và quy tắc đạo đức nghề nghiệp.

#### 5.2.3 Đối với cá nhân và người thực hành phản tư

- **Khung:** Người thực hành có thể dùng phân biệt "cái tôi như thực thể" và "cái tôi như cấu trúc" để đọc lại trải nghiệm về bản thân: cảm giác về cái tôi có thể thay đổi, không bị đóng khung bởi một bản chất duy nhất, nhưng vẫn cần trách nhiệm và sự liên tục trong quan hệ.
- **Căn cứ:** Tổng quan tài liệu ghi nhận vô ngã và các thực hành chánh niệm có thể gắn với giảm khổ đau và SCC cao hơn (Hanley và Garland, 2017), nhưng trải nghiệm tan rã cái tôi không tự động tạo ra đời sống tốt hơn mà cần đạo đức, cộng đồng và chuẩn bị tâm lý (Smith và Sisti, 2020). Bài nghiên cứu không có dữ liệu người thật để khẳng định hiệu quả của bất kỳ thực hành cụ thể nào.
- **Điều kiện áp dụng:** chỉ nên tham gia các chương trình có công bố phương pháp, có nghiên cứu kiểm chứng và không hứa hẹn hiệu quả chắc chắn; với cá nhân có tiền sử lo âu hoặc bệnh lý tâm thần, cần tham khảo chuyên gia.
- **Rủi ro:** diễn giải vô ngã hoặc "cuộc sống là giả" thành buông bỏ trách nhiệm hoặc hư vô chủ nghĩa; cần giữ sự cân bằng giữa phản tư và hành động có trách nhiệm.

### 5.3 Hạn chế của nghiên cứu và hướng phát triển

Bài nghiên cứu thừa nhận các hạn chế sau:

1. **Dữ liệu định lượng là mô phỏng.** Bộ 100 bản ghi tại Phụ lục A (seed 42), không phải người thật. Mọi kết quả thống kê chỉ minh họa quy trình; không thể ngoại suy cho dân số. Nghiên cứu tiếp theo cần thu thập dữ liệu người thật với phê duyệt đạo đức, phiếu đồng thuận và bảo mật dữ liệu.
2. **Thiết kế mô phỏng sinh SCC và UI độc lập** nên kết quả r ≈ 0 là hệ quả của thiết kế. Để kiểm định H2 một cách thực chất, cần dữ liệu quan sát hoặc thử nghiệm có cơ chế liên hệ thực giữa UI và SCC.
3. **Thang đo tự xây, một câu.** SCC và UI trong dữ liệu là điểm tổng hợp, không thể tính độ tin cậy; nghiên cứu sau cần dùng SCCS (Campbell và cộng sự, 1996) và thang UI nhiều câu đã kiểm định độ tin cậy, độ hiệu lực.
4. **Thiếu biến quan trọng.** Dữ liệu không có tuổi, giới, can thiệp giáo dục hay an sinh tinh thần; do đó H3 chưa kiểm định được và các biến kiểm soát còn hạn chế.
5. **Thiết kế cắt ngang.** Không thể suy luận nhân quả; cần dữ liệu bảng (longitudinal) hoặc thử nghiệm ngẫu nhiên.
6. **Kho văn liệu chưa có nghiên cứu Việt Nam.** 57 nghiên cứu đều bằng tiếng Anh; khoảng trống bối cảnh Việt Nam cần được lấp bằng các nghiên cứu thực nghiệm trong nước.
7. **Khám phá hậu kiểm chưa hiệu chỉnh.** Tương tác UI × hồ sơ rỗng trong M4 (Phụ lục A) cần được xác nhận trên mẫu độc lập với đăng ký trước.

Hướng phát triển đề xuất: (a) thu thập dữ liệu người thật với thang đo chuẩn hóa, cỡ mẫu tính bằng phân tích công suất; (b) thử nghiệm ngẫu nhiên có nhóm chứng cho H3; (c) nghiên cứu định tính với phỏng vấn bán cấu trúc ở người Việt Nam; (d) kết hợp dữ liệu thần kinh (fMRI/EEG) với thang tự báo cáo; (e) đăng ký trước giả thuyết và phân tích để hạn chế lựa chọn đặc tả hậu kiểm.

---

## TÀI LIỆU THAM KHẢO

*57 tài liệu dưới đây đã được kiểm chứng qua Crossref API. Định dạng APA 7th rút gọn: tác giả (năm). Tiêu đề. Tạp chí/Nhà xuất bản. DOI.*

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
34. Morgan Helen (2010). <i>Self and No‐Self: Continuing the Dialogue Between Buddhism and Psychotherapy</i> edited by <scp>MATHERS, DALE, MILLER, MELVIN E. & ANDO, OSAMU</scp>. *Journal of Analytical Psychology*. https://doi.org/10.1111/j.1468-5922.2010.01881_1.x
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

## PHỤ LỤC A — THÍ ĐIỂM PHƯƠNG PHÁP TRÊN DỮ LIỆU MÔ PHỎNG (KHÔNG PHẢI KẾT QUẢ THỰC NGHIỆM)

Phụ lục này minh họa quy trình phân tích định lượng trên một bộ dữ liệu phỏng vấn mô phỏng (n = 100, seed 42) được sinh cho mục đích thử quy trình. SCC và UI được sinh độc lập nên kết quả tương quan gần bằng 0 phản ánh thiết kế mô phỏng; đây **không phải kết quả thực nghiệm về người thật** và không dùng để kiểm định các giả thuyết khoa học của bài nghiên cứu.

### A.1 Đặc tính của dữ liệu mô phỏng

#### A.1.1 Thống kê mô tả

**Bảng A.1: Thống kê mô tả các biến (n = 100; dữ liệu thí điểm mô phỏng)**

| Biến | Trung bình | Độ lệch chuẩn | Nhỏ nhất | Trung vị | Lớn nhất | Độ xiên | Độ nhọn thừa | Shapiro–Wilk W (p) |
|---|---|---|---|---|---|---|---|---|
| SCC (1–7) | 4,181 | 1,825 | 1,02 | 4,145 | 6,98 | −0,111 | −1,332 | 0,934 (0,0001) |
| UI (1–10) | 6,171 | 2,467 | 1,09 | 6,275 | 9,99 | −0,342 | −0,879 | 0,958 (0,0027) |
| Confidence (0–1) | 0,726 | 0,126 | 0,50 | 0,735 | 0,94 | −0,165 | −1,176 | 0,950 (0,0009) |
| Duration (phút) | 90,08 | 11,476 | 70 | 91 | 110 | −0,074 | −1,163 | 0,954 (0,0016) |

*Nguồn: dữ liệu mô phỏng của bài nghiên cứu (Phụ lục A).*

Điểm SCC trung bình 4,181/7 (SD = 1,825) và UI trung bình 6,171/10 (SD = 2,467). Cả hai biến có độ nhọn thừa âm (phân phối phẳng hơn phân phối chuẩn), phù hợp với dữ liệu mô phỏng đều trên các khoảng rộng. Kiểm định Shapiro–Wilk bác bỏ giả thuyết phân phối chuẩn ở cả bốn biến (p < 0,01). Kiểm định Jarque–Bera cũng bác bỏ phân phối chuẩn với SCC (p = 0,023) nhưng không bác bỏ với UI (p = 0,073) và Duration (p = 0,057). Do đó các phân tích suy luận dùng thêm kiểm định phi tham số và sai số chuẩn vững.

#### A.1.2 Chẩn đoán mô hình

Với mô hình M2, toàn bộ hệ số VIF nằm trong khoảng 1,03–1,76, đều nhỏ hơn ngưỡng 5, cho thấy không có vấn đề đa cộng tuyến nghiêm trọng. Kiểm định Breusch–Pagan cho LM = 6,709 và p = 0,349: không có bằng chứng về phương sai sai số thay đổi, dù sai số chuẩn HC3 vẫn được dùng để bảo đảm tính vững. Phần dư của M2 không tuân theo phân phối chuẩn (Shapiro–Wilk W = 0,949, p = 0,0007; Jarque–Bera = 6,500, p = 0,039), nhưng với n = 100, suy luận dựa trên sai số chuẩn vững vẫn đáng tin cậy theo các xấp xỉ tiệm cận; kiểm định phi tham số được báo cáo bổ sung ở Mục A.4–A.5.

### A.2 Kết quả mô hình định lượng 1 (hồi quy đơn)

Kết quả minh họa cho H2 trên dữ liệu mô phỏng:

- Tương quan Pearson giữa UI và SCC: **r = 0,072**, p = 0,475; khoảng tin cậy 95% theo Fisher z: [−0,126; 0,265].
- Tương quan hạng Spearman: ρ = 0,080, p = 0,428; bootstrap 2.000 lần cho khoảng tin cậy 95% của r: [−0,110; 0,263].
- Hồi quy đơn M1: β₁ = 0,053 (SE HC3 = 0,075; p = 0,474; KTC 95% [−0,093; 0,200]); R² = 0,005; F(1, 98) = 0,512; p = 0,476.

**Bảng A.2: Kết quả hồi quy OLS với sai số chuẩn HC3 (rút gọn)**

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

*Nguồn: dữ liệu mô phỏng của bài nghiên cứu. Giá trị trong ngoặc là p-value; sai số chuẩn HC3 được dùng khi ước lượng.*

![Hình A.1: Quan hệ giữa UI và SCC (kèm đường hồi quy và khoảng tin cậy 95%)](hinh/cai-toi/fig-01-scatter-scc-ui.png)

*Hình A.1: Quan hệ giữa UI và SCC (kèm đường hồi quy và khoảng tin cậy 95%). Nguồn: dữ liệu mô phỏng của bài nghiên cứu.*

Hình A.1 cho thấy các điểm quan sát phân tán gần như ngẫu nhiên quanh đường hồi quy với độ dốc gần bằng 0. Khoảng tin cậy 95% của r ([−0,126; 0,265]) bao gồm 0 và loại trừ các tương quan nghịch mạnh dưới −0,30. Với n = 100, công suất 80%, cỡ mẫu có thể phát hiện |r| ≈ 0,277; do đó bộ dữ liệu đủ mạnh để bác bỏ một quan hệ nghịch mạnh theo giả thuyết, nhưng không đủ để bác bỏ hoàn toàn các hiệu ứng rất nhỏ.

**Kết luận minh họa cho H2 (trên dữ liệu mô phỏng):** dữ liệu mô phỏng không ủng hộ H2, tức là H2 bị bác bỏ theo tiêu chí đã định trước (rho < −0,30; p < 0,05). Nguyên nhân trực tiếp là trong bộ dữ liệu mô phỏng, SCC và UI được sinh độc lập (seed 42), nên tương quan kỳ vọng bằng 0. Đây là kết quả đúng về mặt phương pháp và được báo cáo trung thực.

### A.3 Kết quả mô hình định lượng 2 và 3 (mô hình có kiểm soát)

Ở mô hình M2, sau khi kiểm soát confidence, duration và nền văn hóa, hệ số UI vẫn gần bằng 0: β₁ = 0,020 (p = 0,797). Mô hình giải thích được 9,2% biến thiên của SCC nhưng không có ý nghĩa thống kê tổng thể (F(6, 93) = 1,354; p = 0,242). Hệ số văn hóa Nam Á âm (−1,042; p = 0,058) chỉ đạt ý nghĩa biên, và với kiểm định đa bội, cần thận trọng khi diễn giải.

Ở mô hình M3, thêm hai biến hồ sơ cái tôi, R² tăng lên 0,104 nhưng vẫn không có ý nghĩa (F(8, 91) = 1,164; p = 0,330); hệ số UI = 0,029 (p = 0,715); khác biệt giữa hồ sơ rỗng và hồ sơ cấu trúc là 0,480 (p = 0,321).

Mô hình khám phá M4 (bổ sung tương tác UI × hồ sơ) có R² = 0,179; hệ số tương tác UI × "cái tôi rỗng" là −0,441 (p = 0,029) và hệ số hồ sơ rỗng là 3,179 (p = 0,017). Đây là khám phá hậu kiểm trên mẫu nhỏ, chưa được hiệu chỉnh cho kiểm định đa bội và không nằm trong giả thuyết tiên nghiệm. Bài nghiên cứu báo cáo để minh bạch nhưng không dùng nó làm kết luận; nếu muốn theo đuổi, cần một nghiên cứu mới được đăng ký trước.

### A.4 Kiểm định bổ trợ theo hồ sơ cái tôi và văn hóa

**Bảng A.3: Thống kê theo hồ sơ cái tôi**

| Hồ sơ | n | SCC trung bình (SD) | UI trung bình (SD) | Confidence trung bình |
|---|---|---|---|---|
| Cái tôi là bản chất | 31 | 4,108 (1,967) | 5,923 (2,881) | 0,694 |
| Cái tôi là cấu trúc | 36 | 3,996 (1,682) | 6,660 (2,104) | 0,732 |
| Cái tôi rỗng/không bản chất | 33 | 4,450 (1,863) | 5,871 (2,406) | 0,750 |

*Nguồn: dữ liệu mô phỏng của bài nghiên cứu.*

Kiểm định ANOVA một chiều không phát hiện khác biệt SCC giữa ba hồ sơ: F(2, 97) = 0,561; p = 0,572; η² = 0,011 (kích thước hiệu ứng rất nhỏ). Kiểm định phi tham số Kruskal–Wallis cho kết quả tương tự: H = 1,316; p = 0,518. Hình A.2 cho thấy ba hộp phân phối chồng lấn nhiều.

![Hình A.2: Phân phối SCC theo hồ sơ cái tôi](hinh/cai-toi/fig-02-box-profile.png)

*Hình A.2: Phân phối SCC theo hồ sơ cái tôi. Nguồn: dữ liệu mô phỏng của bài nghiên cứu.*

Tương quan theo nhóm cũng không ổn định: ở nhóm "cái tôi rỗng" r = −0,323 (p = 0,067; n = 33), ở nhóm "cái tôi bản chất" r = +0,329 (p = 0,071; n = 31), ở nhóm "cấu trúc" r = +0,226 (p = 0,186; n = 36); theo văn hóa, r dao động từ −0,039 (Nam Á) đến +0,144 (Hữu biên), tất cả đều không có ý nghĩa. Không có mẫu hình nhất quán nào ủng hộ H2.

### A.5 Kiểm định tính bền vững

**Bảng A.4: Hệ số UI qua các đặc tả khác nhau**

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

*Nguồn: dữ liệu mô phỏng của bài nghiên cứu.*

Không có outlier nào vượt ngưỡng |z| > 3,5 nên kịch bản loại outlier trùng với mẫu đầy đủ. Tất cả 11 đặc tả được vẽ trên Hình A.3 (gồm cả M1–M4) đều cho hệ số UI rất nhỏ và khoảng tin cậy 95% chứa 0. Trên dữ liệu mô phỏng, kết luận không ủng hộ H2 không phụ thuộc vào lựa chọn đặc tả.

![Hình A.3: Độ bền của hệ số UI qua 11 đặc tả hồi quy](hinh/cai-toi/fig-03-robustness-forest.png)

*Hình A.3: Độ bền của hệ số UI qua 11 đặc tả hồi quy. Nguồn: dữ liệu mô phỏng của bài nghiên cứu.*
