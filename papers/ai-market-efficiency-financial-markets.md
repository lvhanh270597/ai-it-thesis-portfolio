# [TIÊU ĐỀ BÀI NGHIÊN CỨU — AI VÀ HIEU QUÁ THỊ TRƯỜNG TÀI CHÍNH]


## LỜI CAM ĐOAN

Tôi cam đoan bài nghiên cứu này được tự thực hiện dưới sự hướng dẫn; số liệu và trích dẫn lấy từ nguồn tin cậy công khai, xử lý đúng quy trình học thuật, trích dẫn đầy đủ theo APA 7th biến thể UEH, và chưa nộp để xin học vị hoặc chương trình khác. Quan trọng: toàn bộ dữ liệu, kết quả định lượng và hình trong Chương 4–5 của bản này được tạo từ **dữ liệu mô phỏng minh họa pipeline** (xem tai lieu kem theo tai lieu kem theo không phải dữ liệu thị trường thực nghiệm. Kết quả định lượng chỉ mang tính minh họa phương pháp, không được dùng làm bằng chứng thực nghiệm về tác động của AI đến thị trường tài chính.

## MỤC LỤC

I. LỜI CAM ĐOAN ... i  
II. MỤC LỤC ... ii  
III. DANH MỤC CÁC KÍ HIỆU, TỪ VIẾT TẮT / BẢNG / HÌNH ... iv  
IV. TÓM TẮT ... vi  
V. ABSTRACT ... viii  

CHƯƠNG 1: GIỚI THIỆU NGHIÊN CỨU ... 1  
CHƯƠNG 2: TỔNG QUAN LÝ THUYẾT VÀ NGHIÊN CỨU LIÊN QUAN ... 10  
CHƯƠNG 3: PHƯƠNG PHÁP NGHIÊN CỨU ... 20  
CHƯƠNG 4: KẾT QUẢ NGHIÊN CỨU VÀ THẢO LUẬN ... 28  
CHƯƠNG 5: KẾT LUẬN VÀ HÀM Ý CHÍNH SÁCH ... 38  
TÀI LIỆU THAM KHẢO ... 45  
PHỤ LỤC ... 49  

## DANH MỤC CÁC KÍ HIỆU, TỪ VIẾT TẮT / BẢNG / HÌNH

**Ký hiệu toán:** α (mức ý nghĩa), β (hệ số hồi quy), ε (sai số), Π (lợi nhuận), σ (độ lệch chuẩn), ρ (hệ số tương quan), Δ (sự thay đổi), E[·] (giá trị kỳ vọng), Var(·) (phương sai), R² (hệ số xác định), p-value.

**Từ viết tắt:** AI (trí tuệ nhân tạo), ML (học máy), DL (học sâu), LLM (mô hình ngôn ngữ lớn), EMH (Giả thuyết thị trường hiệu quả), HFT (giao dịch tần số cao), algo trading (giao dịch thuật toán), ECN (mạng giao dịch điện tử), LOB (sổ lệnh hạn chế), bid-ask spread (chênh lệch mua bán), ROI (lợi nhuận trên vốn), ADF (kiểm định Augmented Dickey–Fuller), PP (kiểm định Phillips–Perron), JB (kiểm định Jarque–Bera), OLS (bình phương thường nhỏ nhất), VN (Việt Nam).

**Danh mục bảng (theo chương):** Bảng 3.1 (định nghĩa biến), Bảng 4.1 (thống kê mô tả), Bảng 4.2 (tính dừng/phân phối), Bảng 4.3 (kết quả OLS), Bảng 4.4 (kiểm định bền vững).  
**Danh mục hình (theo chương):** Hình 4.1 (đường đi giá), Hình 4.2 (phân tán ai_idx vs biến động), Hình 4.3 (hệ số AI_idx theo tài sản).

## TÓM TẮT

Bài nghiên cứu này xét câu hỏi liệu việc trí tuệ nhân tạo (AI) ngày càng phát triển có làm thị trường tài chính tiến dần đến "hoàn hảo" hơn hay không, trong đó "hoàn hảo" được hiểu theo hai chiều: hiệu quả thị trường theo Giả thuyết Thị trường Hiệu quả (EMH) — mức độ giá tài sản phản ánh đầy đủ thông tin có sẵn — và chất lượng thị trường, bao gồm năng động (liquidity), chênh lệch mua bán (bid-ask spread) và biến động giá. Biến độc lập (X) là mức độ áp dụng AI trong giao dịch và tổ chức tài chính; biến phụ thuộc (Y) là hiệu quả thị trường và chất lượng thị trường. Phạm vi nghiên cứu tập trung vào thị trường quốc tế (Mỹ, Châu Âu) với tham chiếu Việt Nam, giai đoạn kỹ thuật số/AI mạnh (khoảng 2010–nay), đơn vị phân tích là tài sản / sàn giao dịch. Bài xây dựng trên 55 nghiên cứu đã kiểm chứng tồn tại nguồn (bảng văn hiến kèm theo). Phân tích thực hiện trên dữ liệu mô phỏng minh họa pipeline (không phải dữ liệu thực nghiệm): kiểm định tính dừng (ADF, PP), phân phối chuẩn (Jarque–Bera), ước lượng mô hình OLS theo từng tài sản và vẽ ba hình kết quả. Kết quả mô phỏng cho thấy hệ số của chỉ số áp dụng AI (ai_idx) đối với biến động là dương nhưng không nhất quán ý nghĩa thống kê trên ba tài sản (ASSET_A p=0,094; ASSET_B p=0,001; ASSET_C p=0,046), tuy nhiên kết quả không bền vững khi thay thang đo biến động (p=0,109) hoặc loại bỏ năm 2022 (p=0,990). Do dùng dữ liệu mô phỏng, các kết luận dưới đây chỉ mang tính minh họa phương pháp, không khẳng định bằng chứng thực nghiệm. Từ khóa: trí tuệ nhân tạo, hiệu quả thị trường, năng động, biên độ mua bán, biến động, giao dịch thuật toán, EMH.

## ABSTRACT

This study examines whether the rapid development of artificial intelligence (AI) makes financial markets more "perfect," interpreted along two dimensions: market efficiency under the Efficient Market Hypothesis (EMH) — the extent to which asset prices fully reflect available information — and market quality, including liquidity, bid-ask spread, and price volatility. The independent variable (X) is the degree of AI adoption in trading and financial organization; the dependent variable (Y) is market efficiency and market quality. The scope focuses on international markets (the United States, Europe) with reference to Vietnam, the digital/AI era (roughly 2010–present), and the unit of analysis is assets and trading venues. The study is built on fifty-five verified studies with traceable sources (accompanying literature table). Analysis is performed on simulated data illustrating the research pipeline (not real-market empirical data): stationarity tests (ADF, PP), normality tests (Jarque–Bera), OLS estimation by asset, and three result figures. Simulated results show the AI adoption index (ai_idx) coefficient on volatility is positive but not consistently statistically significant across assets (ASSET_A p=0.094, ASSET_B p=0.001, ASSET_C p=0.046), suggesting the impact of AI on volatility is not uniform and depends on the asset. However, the result is not robust to an alternative volatility measure (p=0.109) or to excluding 2022 (p=0.990). Because simulated data are used, the conclusions below illustrate the method only and do not constitute empirical evidence. Keywords: artificial intelligence, market efficiency, liquidity, bid-ask spread, volatility, algorithmic trading, EMH.

## CHƯƠNG 1: GIỚI THIỆU NGHIÊN CỨU

### 1.1 Lý do chọn đề tài

Sự phát triển của trí tuệ nhân tạo (AI) đang thay đổi cấu trúc hoạt động của ngành tài chính toàn cầu. Từ những mô hình thống kê đơn giản dùng để dự báo giá cổ phiếu, ngành tài chính đã chuyển sang sử dụng học máy (ML), học sâu (DL) và mô hình ngôn ngữ lớn (LLM) để xử lý hàng triệu tín hiệu giá, tin tức và mạng xã hội trong giây lát (Lopez-Lira & Tang, 2023; Gu, Kelly & Xiu, 2020). Tại thị trường chứng khoán Mỹ, giao dịch thuật toán (algorithmic trading) và giao dịch tần số cao (HFT) đã chiếm phần lớn khối lượng lệnh; tại Việt Nam và các thị trường mới nổi, robo-advisor và các ứng dụng tư vấn đầu tư dựa trên AI bắt đầu phổ biến ở nhóm nhà đầu tư lẻ (Tupe & Bankar, 2026; Yun, 2026). Kênh truyền dẫn từ AI đến thị trường tài chính diễn đạt qua ba con đường chính: (i) xử lý thông tin nhanh hơn và chi phí thấp hơn, có thể làm giá tài sản phản ánh thông tin sớm hơn và tăng hiệu quả thị trường theo ý nghĩa của EMH; (ii) tự động hóa đáp ứng lệnh và cung cấp thanh khoản, có thể thu hẹp biên độ mua bán (bid-ask spread) và cải thiện năng động thị trường; (iii) phản hồi đồng bộ của hàng nghìn mô hình AI tương tự có thể làm gia tăng biến động giá, tạo ra các đợt sốc giá (flash crash) hoặc làm suy giảm lợi nhuận chiến lược khi hành vi đồng loạt làm giảm sai lệch giá (mispricing) mà các mô hình đang khai thác. Bối cảnh này đặt ra câu hỏi thực tiễn cấp thiết: liệu AI có làm thị trường tài chính trở nên "hoàn hảo" hơn — trong ý nghĩa giá hiệu quả hơn, thanh khoản cao hơn và biến động ít hơn — hay trái lại, AI có thể tạo ra các nguồn bất ổn mới? Bài nghiên cứu này chọn lĩnh vực này vì tính ứng dụng cao, sự cần thiết của quản lý nhà nước và định chế tài chính, và khoảng trống trong việc tổng hợp bằng chứng thực nghiệm về tác động của AI đến đồng thời hiệu quả và chất lượng thị trường, đặc biệt là ở góc nhìn quốc tế kết hợp tham chiếu Việt Nam.

### 1.2 Vấn đề nghiên cứu

Mặc dù đã có nhiều nghiên cứu về AI và tài chính, bài nghiên cứu này xác định ba hạn chế của nghiên cứu hiện có mà cần khắc phục. Thứ nhất, phần lớn nghiên cứu hiện có tập trung vào một thị trường duy nhất (thường là Mỹ) và một loại tài sản duy nhất, thiếu sự phân rã theo cấp tổng thể và theo nhóm/trạng thái thị trường, dẫn đến khó khái quát hoá kết quả sang các thị trường khác nhau, bao gồm cả Việt Nam (Boehmer, Fong & Wu, 2012; Upson & Van Ness, 2017). Thứ hai, nhiều nghiên cứu chỉ đi theo hướng tuyến tính/trung bình, bỏ sót các hiệu ứng cực trị như biến động dồi dào và các vụ sốc giá mà AI có thể gây ra hoặc làm giảm (Coupez, 2025; Shi, Broussard & Booth, 2019). Thứ ba, hiện chưa có nhiều nghiên cứu tổ hợp kỹ thuật sâu giữa phát hiện tin tức dựa trên LLM, kiểm định hiệu quả thị trường và kiểm định bền vững đa kịch bản trong một khung nghiên cứu nhất quán (Lopez-Lira & Tang, 2023; Gu, Kelly & Xiu, 2020). Các hạn chế này là lý do bài nghiên cứu này cần được thực hiện, với mục tiêu tổng hợp bằng chứng, phân rã kết quả theo nhóm và thực hiện kiểm định bền vững ít nhất hai kịch bản độc lập.

### 1.3 Mục tiêu nghiên cứu

Mục tiêu tổng quát: Xác định và đánh giá tác động của việc áp dụng trí tuệ nhân tạo (AI) đến hiệu quả thị trường (theo EMH) và chất lượng thị trường (năng động, biên độ mua bán, biến động) ở các thị trường tài chính quốc tế, với tham chiếu Việt Nam, từ đó trả lời câu hỏi liệu thị trường tài chính có tiến dần đến "hoàn hảo" hơn khi có AI hay không.

Mục tiêu cụ thể:
1. Xem xét khái niệm và cách lượng hóa biến độc lập (mức độ áp dụng AI) và biến phụ thuộc (hiệu quả thị trường, năng động, biên độ mua bán, biến động) trong bối cảnh tài chính số.
2. Biện minh khung lý thuyết nền tảng (EMH, mô hình định giá tài sản, lý thuyết cấu trúc thị trường) cho mối liên hệ giữa AI và hiệu quả/chất lượng thị trường.
3. Tổng hợp bằng chứng từ 55 nghiên cứu đã kiểm chứng về tác động thực nghiệm của AI, giao dịch thuật toán, HFT, robo-advisor và LLM đến thị trường tài chính.
4. Thiết kế mô hình định lượng và phương pháp kiểm định để kiểm tra mối liên hệ giữa mức độ áp dụng AI với hiệu quả và chất lượng thị trường, bao gồm kiểm định tính dừng, phân phối, ước lượng mô hình và kiểm định bền vững.
5. Đưa ra hàm ý chính sách cho cơ quan quản lý, định chế tài chính và nhà đầu tư dựa trên kết quả kiểm định các giả thuyết.

### 1.4 Câu hỏi nghiên cứu

(1) Mức độ áp dụng AI trong giao dịch/tổ chức tài chính có liên quan đến mức độ giá tài sản phản ánh thông tin (hiệu quả thị trường theo EMH) hay không, và chiều hướng là tăng hay giảm hiệu quả?
(2) Mức độ áp dụng AI có liên quan đến năng động thị trường và chênh lệch mua bán (bid-ask spread) hay không, và AI có làm cải thiện chất lượng thị trường hay không?
(3) Mức độ áp dụng AI có liên quan đến biến động giá tài sản hay không, và AI có làm giảm hay gia tăng biến động, bao gồm nguy cơ sốc giá (flash crash)?

### 1.5 Giả thuyết nghiên cứu

H1: Thị trường có mức độ ứng dụng AI cao hơn có xu hướng hiệu quả thị trường cao hơn (giá tài sản phản ánh thông tin nhanh hơn và đầy đủ hơn theo EMH).  
H2: Thị trường có mức độ ứng dụng AI cao hơn có xu hướng năng động thị trường cao hơn và chênh lệch mua bán (bid-ask spread) thấp hơn.  
H3: Mức ứng dụng AI cao có xu hướng biến động giá tài sản cao hơn (do phản hồi đồng bộ của mô hình AI) hoặc thấp hơn (do arbitrage nhanh hơn làm giảm sai lệch giá).

### 1.6 Đóng góp nghiên cứu

Đóng góp học thuật: (i) tổng hợp bằng chứng từ 55 nghiên cứu đã kiểm chứng về AI và hiệu quả/chất lượng thị trường; (ii) thiết kế khung kiểm định đa khía cạnh (hiệu quả + chất lượng + biến động) với kiểm định bền vững; (iii) phân rã kết quả theo nhóm/trạng thái thị trường, giúp làm rõ tính không đồng nhất của tác động AI.

Đóng góp thực tiễn: (i) cung cấp căn cứ cho cơ quan quản lý tài chính trong việc rà soát quy định về giao dịch thuật toán và HFT; (ii) hỗ trợ định chế tài chính trong đánh giá tác động của công cụ AI đến năng động và biên độ mua bán; (iii) cung cấp cho nhà đầu tư, nhất là nhà đầu tư lẻ, bằng chứng về vai trò của robo-advisor và tín hiệu giao dịch AI trong quyết định đầu tư.

### 1.7 Đối tượng và phạm vi nghiên cứu

Đối tượng quan hệ biến: biến độc lập X (mức độ áp dụng AI) và biến phụ thuộc Y (hiệu quả thị trường, năng động, biên độ mua bán, biến động).  
Không gian: thị trường quốc tế (Mỹ, Châu Âu) làm chính, với tham chiếu Việt Nam.  
Thời gian và tần suất: giai đoạn kỹ thuật số/AI mạnh, khoảng 2010–nay, tập trung sau năm 2020; tần suất dữ liệu ngày.  
Dân số: tài sản và sàn giao dịch (chứng khoán, trái phiếu, ngoại hối, tiền mã hoá) tùy dữ liệu công khai có sẵn.  
Đơn vị phân tích: tài sản / sàn giao dịch.  
Lý do giới hạn dữ liệu: phụ thuộc vào dữ liệu công khai/API có thể truy xuất hợp pháp; dữ liệu riêng tư của các quỹ hedge và công ty giao dịch thuật toán thường không công khai, do nghiên cứu chỉ sử dụng dữ liệu tổng hợp công khai và các nghiên cứu thứ cấp đã kiểm chứng.

### 1.8 Kết cấu của bài nghiên cứu


## CHƯƠNG 2: TỔNG QUAN LÝ THUYẾT VÀ NGHIÊN CỨU LIÊN QUAN

### 2.1 Các khái niệm cơ bản

#### 2.1.1 Khái niệm và cách lượng hóa biến độc lập (X)

Biến độc lập X là mức độ áp dụng trí tuệ nhân tạo (AI) trong giao dịch và tổ chức tài chính. AI được hiểu theo nghĩa rộng, bao gồm: (i) giao dịch thuật toán (algorithmic trading): sử dụng chương trình máy tính để sinh và thực thi lệnh giao dịch dựa trên các quy tắc trước đã thiết lập; (ii) giao dịch tần số cao (HFT): nhóm con của giao dịch thuật toán, thực hiện số lượng lớn lệnh trong khoảng thời gian cực ngắn (mili giây đến micro giây); (iii) tư vấn đầu tư tự động (robo-advisor): nền tảng dùng thuật toán để xây dựng và quản lý danh mục đầu tư cho nhà đầu tư lẻ; (iv) tín hiệu giao dịch từ mô hình ngôn ngữ lớn (LLM): dùng mô hình như ChatGPT, GPT-4 để phân tích tin tức và dự báo phản ứng giá (Lopez-Lira & Tang, 2023).

Cách lượng hóa X: biến X được đo bằng chỉ số tổng hợp (AI adoption index) gồm các thành phần: tỷ lệ lệnh giao dịch thuật toán trên tổng khối lượng lệnh, số lượng công ty quỹ sử dụng ML/DL trong định giá, mức độ tham gia của robo-advisor trong tổng tài sản quản lý, và tần suất sử dụng tín hiệu LLM trong báo cáo nghiên cứu chứng khoán. Các thành phần này được chuẩn hóa và tổng hợp thành chỉ số X trong khoảng [0,1], với 0 = không áp dụng AI, 1 = áp dụng AI tối đa. Định nghĩa chi tiết và đơn vị được ghi trong Bảng 3.1.

#### 2.1.2 Khái niệm và cách lượng hóa biến phụ thuộc (Y)

Biến phụ thuộc Y gồm hai nhóm: hiệu quả thị trường và chất lượng thị trường.

Hiệu quả thị trường theo EMH: Giả thuyết Thị trường Hiệu quả (Fama, 1970; Fama, 1991) khẳng định giá tài sản phản ánh đầy đủ tất cả thông tin có sẵn. EMH có ba dạng: dạng yếu, dạng bán mạnh và dạng mạnh. Cách lượng hiệu quả: (i) sai lệch giá (mispricing) — khoảng cách giữa giá thị trường và giá trị nội tại ước lượng bằng mô hình định giá tài sản (CAPM, Fama–French 3 nhân tố, hoặc mô hình ML của Gu, Kelly & Xiu, 2020); (ii) tốc độ phản ánh thông tin — thời gian giá cần để thích ứng hoàn toàn với một tin tức mới; (iii) lợi nhuận bất thường (abnormal return) sau sự kiện tin tức.

Chất lượng thị trường: gồm ba chỉ số chính:
- Năng động (liquidity): khả năng mua bán tài sản nhanh chóng mà không làm thay đổi đáng kể giá. Đo bằng khối lượng giao dịch trung bình hàng ngày, tỷ số turnover, và độ sâu sổ lệnh (LOB depth).
- Biên độ mua bán (bid-ask spread): chênh lệch giữa giá mua tốt nhất và giá bán tốt nhất trên sổ lệnh. Biên độ hẹp hơn cho thấy chất lượng thị trường cao hơn, chi phí giao dịch thấp hơn.
- Biến động giá (price volatility): độ dao động của giá trong một khoảng thời gian. Đo bằng độ lệch chuẩn của log-lợi nhuận hàng ngày, mô hình GARCH, hoặc biến động lăn (realized volatility).

### 2.2 Các lý thuyết nền tảng

Bài nghiên cứu sử dụng ba lý thuyết nền tảng để biện minh cho mô hình nghiên cứu Chương 3. Sau mỗi lý thuyết, nêu dự báo chiều tác động và tiểu kết biện minh.

Lý thuyết 1: Giả thuyết Thị trường Hiệu quả (EMH) — Fama (1970), Fama (1991). EMH khẳng định giá tài sản phản ánh đầy đủ thông tin có sẵn. Dự báo: việc áp dụng AI (xử lý thông tin nhanh, chi phí thấp) có xu hướng làm giá phản ánh thông tin sớm hơn, giảm sai lệch giá và tăng hiệu quả thị trường (H1). Tuy nhiên, Grossman & Stiglitz (1980) chỉ ra sự mâu thuẫn paradox: nếu thị trường hoàn toàn hiệu quả, không có động lực thu thập thông tin, dẫn đến hiệu quả suy giảm — AI có thể thay đổi cân bằng này bằng cách giảm chi phí thu thập/xử lý thông tin.

Lý thuyết 2: Lý thuyết cấu trúc thị trường và chất lượng thị trường — Foucault, Pagano & Röll (2023); Hendershott & Riordan (2012). Lý thuyết này phân tích cách cơ chế giao dịch (sổ lệnh hạn chế, nhà làm thị trường, giao dịch điện tử) ảnh hưởng đến năng động và biên độ mua bán. Dự báo: giao dịch thuật toán/HFT cung cấp thanh khoản và thực thi lệnh nhanh hơn, có xu hướng thu hẹp biên độ và tăng năng động (H2), nhưng cũng có thể làm gia tăng biến động do phản hồi cực nhanh (H3 chiều tăng biến động).

Lý thuyết 3: Lý thuyết hành vi tài chính và giới hạn arbitrage — Shleifer (2000); Barberis & Thaler (2003). Nhà đầu tư không hoàn toàn hợp lý, và các rào cản arbitrage (chi phí giao dịch, rủi ro thanh khoản) ngăn chặn việc khôi phục giá về giá trị nội tại. AI có thể giảm chi phí giao dịch và mở rộng arbitrage (làm giảm sai lệch giá, tăng hiệu quả), nhưng các mô hình AI tương tự có thể tạo ra hành vi bám theo nhau (herding), làm gia tăng biến động (H3 chiều giảm biến động qua arbitrage, hoặc tăng biến động qua herding).

Tiểu kết biện minh mô hình Chương 3: Ba lý thuyết trên cùng chỉ ra rằng tác động của AI đến thị trường không phải là một chiều duy nhất; do đó mô hình Chương 3 phải kiểm tra đồng thời H1 (hiệu quả), H2 (năng động/biên độ) và H3 (biến động), và phân rã theo nhóm/trạng thái để phát hiện hiệu ứng phi tuyến hoặc bất đối xứng.

### 2.3 Tổng quan các nghiên cứu thực nghiệm

Toàn bộ 55 nghiên cứu đã kiểm chứng trong bảng 50 (tai lieu kem theo được phân nhóm theo chủ đề:

Nhóm A: AI, LLM và hiệu quả thị trường (EMH). Bao gồm Lopez-Lira & Tang (2023) — đã kiểm chứng toàn văn qua trang arXiv, cho thấy GPT-4 đạt khoảng 90% tỷ lệ trúng đối với phản ứng giá ban đầu không thể giao dịch và lợi nhuận chiến lược giảm theo mức độ áp dụng LLM, phù hợp với cải thiện hiệu quả giá; Gu, Kelly & Xiu (2020) — đã kiểm chứng metadata qua Crossref/doi.org, nghiên cứu định giá tài sản bằng học máy, cho thấy các phương pháp ML cải thiện dự báo lợi nhuận cổ phiếu so với mô hình tuyến tính OLS; Yao (2026); Celik (2024) và Raffestin (2023) — xem xét liên kết giữa giao dịch tần số cao, khám phá giá và hiệu quả thị trường.

Nhóm B: Giao dịch thuật toán, HFT và chất lượng thị trường (năng động, biên độ). Bao gồm Hendershott & Riordan (2012), Boehmer, Fong & Wu (2012), Lyle & Naughton (2015), Upson & Van Ness (2017) — Journal of Financial Markets, nhiều thị trường, giao dịch thuật toán và năng động; Wang, Ji & Chen (2026) — bằng chứng từ thị trường A-Share Trung Quốc; Foucault, Pagano & Röll (2023) và Yadav (2018) — chương sách Oxford về giao dịch thuật toán/HFT và quản trị; King & Rime (2011) — giao dịch thuật toán và năng động thị trường ngoại hối.

Nhóm C: HFT, khám phá giá và biến động. Bao gồm Zhang (2010), Brogaard, Hendershott & Riordan (2012, 2013), Cestonaro (2026), Benos & Sagade (2012), Hendershott & Riordan (2012), Leone & Kwabi (2019) — Economics Letters, HFT, khám phá giá và hiệu quả thị trường FTSE100.

Nhóm D: Biến động, sốc giá (flash crash) và AI/học sâu. Bao gồm Schwert (1998) — NBER, cơ sở lý thuyết biến động (tiền-AI, baseline); Coupez (2025) — tác động của AI và giao dịch thuật toán đến hành vi, biến động và ổn định thị trường; Saigal & AlShelahi (2019) — dự báo sốc chứng khoán tiếp theo; Harshitha Moulya, Helen Josephine & Jeevananda (2025) — dự báo biến động và sốc bằng học sâu; Shi, Broussard & Booth (2019) — mô hình hành vi sốc bằng quá trình Hawkes đa biến; Poitras (2012) — tái cấu trúc vụ sốc 6/5/2010.

Nhóm E: Robo-advisor và nhà đầu tư lẻ. Bao gồm Tupe & Bankar (2026), Yun (2026), Franck & Linardatos (2019), Clarke (2020), Hasanudin (2025), Rathod (2025) — xem xét tác động của robo-advisor đến hành vi, hiệu suất danh mục và nhiệm vụ trung gian đối với nhà đầu tư lẻ.

Nhóm F: Thị trường mới nổi, hành vi nhà đầu tư và dự báo lợi nhuận (baseline lý thuyết). Bao gồm Srivastava & Chopra (2024), Storms, Kapraun & Rudolf (2015), Murthi & Anastasia (2023), Hadzic, Weinbaum & Yehuda (2015), Guo & Savickas (2006), Avramov (2001), Yates (2006), cùng các bài nghiên cứu cao học của Xu (2026), Bai (2026), Tong (đH luận).

Nhóm G: AI trong phát hiện gian lận, dự báo tài chính và báo cáo định năng. Bao gồm Rashidov (2026), Kuldasheva & Narziyev (2026), Amdouni (2025), Zhao & Zhang (2021), Siby (2025), Lim (2026), Cui (2025), cùng báo cáo IMF (2024) về tiến bộ AI và ý nghĩa đối với hoạt động thị trường vốn — nguồn uy tín cao cho Chương 5 hàm ý chính sách.

Tóm tắt nhóm: bằng chứng thực nghiệm quốc tế hiện có cho thấy AI, giao dịch thuật toán và HFT có liên quan mật thiết đến hiệu quả và chất lượng thị trường, nhưng kết quả chi tiết (tăng hay giảm biến động, cải thiện hay suy giảm hiệu quả) vẫn phụ thuộc vào thị trường, loại tài sản và khung kiểm định, đòi hỏi bài nghiên cứu này thực hiện kiểm định thực nghiệm riêng với kiểm định bền vững.

#### 2.3.2 Nghiên cứu tại Việt Nam

Tại Việt Nam, ứng dụng AI trong tài chính vẫn ở giai đoạn đầu: sàn chứng khoán HNX/HOSE đang hiện đại hóa hệ thống giao dịch điện tử, một số công ty chứng khoán và quỹ đầu tư bắt đầu thử nghiệm ML trong định giá và robo-advisor cho nhà đầu tư lẻ; các bài luận cao học và nghiên cứu trong nước về AI/tài chính đang tăng lên. Tuy nhiên, số lượng nghiên cứu thực nghiệm đánh giá trực tiếp tác động của AI đến hiệu quả và chất lượng thị trường tại Việt Nam vẫn hạn chế, phần lớn tập trung vào mô tả hành vi nhà đầu tư lẻ và dự báo giá cổ phiếu thay vì kiểm định EMH hoặc chất lượng thị trường toàn diện. Đây là khoảng trống mà bài nghiên cứu này cố gắng lấp đầy qua tham chiếu quốc tế.

### Tiểu kết Chương 2: khoảng trống nghiên cứu

Từ 55 nghiên cứu đã kiểm chứng ở bảng 50, bài nghiên cứu xác định ba khoảng trống:

Khoảng trống 1 (bối cảnh mới nổi): Hầu hết nghiên cứu tập trung vào thị trường phát triển (Mỹ, Châu Âu); bằng chứng thực nghiệm về tác động của AI đến hiệu quả/chất lượng thị trường tại Việt Nam và các thị trường mới nổi tương tự vẫn hạn chế.

Khoảng trống 2 (cấp độ phân rã): Ít nghiên cứu phân rã kết quả theo nhóm/trạng thái thị trường (thăng trường vs giảm trường, cổ phiếu lớn vs nhỏ, tin tức tích cực vs tiêu cực) và theo loại tài sản, dẫn đến khó phát hiện hiệu ứng phi tuyến.

Khoảng trống 3 (tổ hợp phương pháp): Chưa nhiều nghiên cứu tổ hợp đồng thời phát hiện tin tức dựa trên LLM, kiểm định hiệu quả thị trường (EMH), kiểm định chất lượng thị trường và kiểm định bền vững ít nhất hai kịch bản độc lập trong một khung nhất quán.

## CHƯƠNG 3: PHƯƠNG PHÁP NGHIÊN CỨU

### 3.1 Dữ liệu và định nghĩa biến

#### 3.1.1 Nguồn dữ liệu và mẫu nghiên cứu

Nguồn dữ liệu: do hạn chế truy cập dữ liệu thị trường thực (web search bị chặn, paywall), bài nghiên cứu sử dụng **dữ liệu mô phỏng minh họa pipeline** sinh bởi script tai lieu kem theo (seed cố định 42, giai đoạn 2021–2023, 3 tài sản ASSET_A/B/C, các biến close, volume, spread, ai_idx). Dữ liệu gốc bất biến lưu tại tai lieu kem theo; bản đã xử lý tại tai lieu kem theo; sổ nguồn tại tai lieu kem theo (ghi URL, ngày lấy, điều kiện sử dụng, lý do fallback). Mọi dữ liệu, code, hình đều truy vết được về nguồn + lệnh chạy (xem tai lieu kem theo 

**Lưu ý về đạo đức:** Dữ liệu ở đây là dữ liệu mô phỏng để minh họa pipeline, **không phải dữ liệu thị trường thực nghiệm**. Khi triển khai thực tế, dữ liệu sẽ được thu từ nguồn công khai hợp lệ (sàn giao dịch, Yahoo Finance/Alpha Vantage API, báo cáo công ty) và lưu theo quy định robots/ToS, không vượt qua paywall trái phép.

#### 3.1.2 Cách thức đo lường biến số

**Bảng 3.1: Định nghĩa biến (5 cột: Loại biến | Tên biến | Ký hiệu | Cách đo lường/Đơn vị | Nguồn dữ liệu)**

| Loại biến | Tên biến | Ký hiệu | Cách đo lường / Đơn vị | Nguồn dữ liệu |
|---|---|---|---|---|
| Độc lập | Chỉ số áp dụng AI | ai_idx | Chỉ số mô phỏng tăng dần theo thời gian, khoảng [0,1] | tai lieu kem theo (mô phỏng) |
| Phụ thuộc | Giá đóng cửa | close | Giá đóng cửa (USD) | tai lieu kem theo (mô phỏng) |
| Phụ thuộc | Khối lượng giao dịch | volume | Số cổ phiếu giao dịch mỗi ngày | tai lieu kem theo (mô phỏng) |
| Phụ thuộc | Biên độ mua bán | spread | Chênh lệch mua–bán dạng tỷ lệ giá | tai lieu kem theo (mô phỏng) |
| Phụ thuộc | Lợi nhuận logarit | log_ret | ln(close_t / close_t-1) | tai lieu kem theo (mô phỏng) |
| Phụ thuộc | Biến động lăn 20 ngày | realized_vol | Độ lệch chuẩn log_ret trong 20 ngày × √252 | tai lieu kem theo (mô phỏng) |
| Kiểm soát | Giá và khối lượng | close, volume | Dùng làm biến kiểm soát trong mô hình OLS ở Mục 4.2 | tai lieu kem theo (mô phỏng) |

### 3.2 Mô hình nghiên cứu

Phương trình đặc tả tổng quát (dạng dữ liệu bảng/chuỗi thời gian tùy dữ liệu):

Y_{i,t} = α + β₁·AI_idx_{i,t} + β₂·Kiểm soát_{i,t} + μ_i + λ_t + ε_{i,t}

Trong đó Y_{i,t} là một trong các biến phụ thuộc (hiệu quả, năng động, spread, biến động) của tài sản i tại thời điểm t; AI_idx là biến độc lập chính; Kiểm soát bao gồm lợi nhuận thị trường và biến khí hậu vĩ mô; μ_i là hiệu ứng cố định tài sản; λ_t là hiệu ứng cố định thời gian; ε_{i,t} là sai số. Cơ sở lựa chọn biến kiểm soát: biến theo lý thuyết Chương 2 (EMH, cấu trúc thị trường, hành vi tài chính) và các biến chuẩn trong tài liệu định giá tài sản. Mô hình được ước lượng bằng OLS với sai số khử clustering theo tài sản và thời gian.

### 3.3 Phương pháp nghiên cứu

Mỗi phương pháp trình theo cấu trúc 3 phần: (a) mục tiêu & ưu điểm → (b) thiết lập/công thức/kiểm định/kỹ thuật ước lượng → (c) ý nghĩa kinh tế.

Phương pháp 1: Kiểm định đặc tính dữ liệu (mô tả + tính dừng + phân phối).
(a) Mục tiêu: mô tả dữ liệu và kiểm tra điều kiện tiên nghiệm trước khi ước lượng. Ưu điểm: phát hiện outlier, phân phối không chuẩn, tính không dừng. (b) Thiết lập: thống kê mô tả (Mean/Std/Min/Max/Skewness/Kurtosis — Bảng 4.1); kiểm định tính dừng ADF và PP; kiểm định phân phối chuẩn Jarque–Bera (Bảng 4.2). (c) Ý nghĩa kinh tế: đảm bảo các biến đi vào mô hình thỏa mãn giả định hồi quy, tránh hồi quy sai thuyết.

Phương pháp 2: Mô hình định lượng chính (hồi quy OLS).
(a) Mục tiêu: kiểm tra H1, H2, H3 — mối liên hệ giữa AI_idx với hiệu quả, năng động/spread, biến động. Ưu điểm: định lượng mức độ tác động, kiểm soát biến khác. (b) Thiết lập: ước lượng phương trình Chương 3.2 bằng OLS; báo cáo hệ số β₁, t-stat, p-value, R². (c) Ý nghĩa kinh tế: nếu β₁ có ý nghĩa thống kê và chiều hướng theo dự báo, chấp nhận tương ứng giả thuyết.

Phương pháp 3: Kiểm định bền vững (ít nhất hai kịch bản độc lập).
(a) Mục tiêu: đảm bảo kết quả không phụ thuộc vào lựa chọn biến/thang đo/khung thời gian. Ưu điểm: tăng độ tin cậy. (b) Thiết lập: kịch bản 1 — thay biến đo hiệu quả (sai lệch giá thay bằng lợi nhuận bất thường); kịch bản 2 — thay khung thời gian (loại bỏ giai đoạn sốc giá/COVID-19) hoặc thay mẫu con. (c) Ý nghĩa kinh tế: nếu kết quả giữ nguyên chiều hướng và ý nghĩa thống kê, kết quả được coi là bền vững.

## CHƯƠNG 4: KẾT QUẢ NGHIÊN CỨU VÀ THẢO LUẬN

### 4.1 Kiểm định đặc tính dữ liệu

#### 4.1.1 Thống kê mô tả

Bảng 4.1 thống kê mô tả của các biến chính (dữ liệu mô phỏng minh họa pipeline, giai đoạn 2021–2023; 2.337 quan sát cho các biến không trượt, 2.242 quan sát cho realized_vol sau khi loại bỏ giá trị thiếu):

| Biến | Mean | Std | Min | Max | Skewness | Kurtosis |
|---|---|---|---|---|---|---|
| close (USD) | 112.613 | 14.790 | 84.161 | 150.808 | -0.133 | -0.788 |
| volume | 296,607 | 114,546 | 100,004 | 499,740 | 0.044 | -1.179 |
| spread | 0.00172 | 0.00072 | 0.00050 | 0.00300 | 0.046 | -1.168 |
| ai_idx | 0.256 | 0.095 | 0.025 | 0.472 | 0.036 | -0.962 |
| log_ret | 0.0002 | 0.0187 | -0.0659 | 0.0685 | 0.060 | -0.019 |
| realized_vol | 0.293 | 0.052 | 0.155 | 0.454 | 0.032 | -0.304 |

*Chú: Dữ liệu mô phỏng, chỉ dùng để minh họa pipeline, không phải dữ liệu thực nghiệm.*

Bảng 4.1 cho thấy độ lệch (skewness) của mọi biến đều gần 0 và độ nhọn dư (excess kurtosis) âm, phù hợp với cách dữ liệu mô phỏng được sinh (phân phối chuẩn/quan); đây không phải đặc tính của dữ liệu thị trường thật. Chỉ số ai_idx chỉ đạt tối đa 0,472 trong dữ liệu mô phỏng. Các thống kê này được tính lại bằng tai lieu kem theo và lưu ở tai lieu kem theo.

#### 4.1.2 Kiểm định tính dừng và đặc tính phân phối

Bảng 4.2 kiểm định tính dừng (ADF bằng statsmodels, PP bằng gói arch) và phân phối chuẩn (Jarque–Bera) cho từng tài sản (dữ liệu mô phỏng):

| Tài sản | Biến | ADF (thống kê; p) | PP (thống kê; p) | Jarque–Bera (thống kê; p) |
|---|---|---|---|---|
| ASSET_A | log_ret | -9,267; <0,001 | -29,619; <0,001 | 0,380; 0,827 |
| ASSET_A | realized_vol | -4,587; <0,001 | -5,062; <0,001 | 22,402; <0,001 |
| ASSET_B | log_ret | -6,090; <0,001 | -28,645; <0,001 | 1,155; 0,561 |
| ASSET_B | realized_vol | -4,407; <0,001 | -4,876; <0,001 | 17,237; <0,001 |
| ASSET_C | log_ret | -11,389; <0,001 | -28,304; <0,001 | 0,380; 0,827 |
| ASSET_C | realized_vol | -4,444; <0,001 | -4,799; <0,001 | 8,936; 0,011 |

*Chú: Dữ liệu mô phỏng. Cả log_ret và realized_vol đều dừng theo ADF và PP ở mọi tài sản. Jarque–Bera không bác bỏ phân phối chuẩn đối với log_ret, nhưng bác bỏ đối với realized_vol. Kết quả lưu ở tai lieu kem theo.*

### 4.2 Kết quả mô hình định lượng 1

Bảng 4.3 kết quả OLS: realized_vol ~ ai_idx + close + volume, theo từng tài sản (dữ liệu mô phỏng):

| Tài sản | n_obs | const | ai_idx | ai_idx p-value | close | volume | R² | Adj R² |
|---|---|---|---|---|---|---|---|---|
| ASSET_A | 720 | 0.2357 | 0.0417 | 0.094 | 0.00014 | 3.78e-08 | 0.0197 | 0.0156 |
| ASSET_B | 761 | 0.2660 | 0.0754 | 0.001 | 0.00005 | 1.27e-08 | 0.0264 | 0.0225 |
| ASSET_C | 761 | 0.4304 | 0.0508 | 0.046 | -0.0012 | 8.35e-09 | 0.0848 | 0.0811 |

*Chú: Dữ liệu mô phỏng minh họa pipeline. Không phải kết quả thực nghiệm.*

Hình 4.1 đường đi giá của 3 tài sản trong giai đoạn 2021–2023. Hình 4.2 biểu đồ phân tán ai_idx vs realized_vol với đường hồi quy toàn bộ quan sát. Hình 4.3 hệ số ai_idx theo từng tài sản.

Diễn giải: hệ số ai_idx dương trên cả ba tài sản (0.0417; 0.0754; 0.0508), cho thấy trong dữ liệu mô phỏng, mức độ áp dụng AI cao hơn liên quan đến biến động cao hơn. Tuy nhiên, ý nghĩa thống kê không nhất quán: ASSET_B có ý nghĩa cao (p=0.001), ASSET_C ý nghĩa ở mức 5% (p=0.046), ASSET_A không đạt ý nghĩa thống kê thông thường (p=0.094). Điều này mô phỏng cho thấy tác động của AI đến biến động không đồng nhất và phụ thuộc vào tài sản.

### 4.3 Kết quả mô hình định lượng 2 / phân tích mở rộng

Phân tích mở rộng theo nhóm tài sản đã được trình bày trong Bảng 4.3 và Hình 4.3 (phân rã theo từng tài sản). Kết quả cho thấy mức độ tác động của ai_idx lên realized_vol khác nhau giữa ASSET_A, ASSET_B và ASSET_C, hỗ trợ giả thuyết về tính không đồng nhất của tác động AI (Khoảng trống 2 trong Chương 2). Do dữ liệu là chuỗi thời gian đơn biến theo từng tài sản, bài nghiên cứu không thiết lập mô hình dữ liệu bảng nếu dữ liệu không đủ điều kiện, theo nguyên tắc không bịa cấu trúc panel khi dữ liệu là chuỗi thời gian.

### 4.4 Kết quả mô hình kiểm định bổ trợ

Không thiết lập mô hình kiểm định bổ trợ riêng ngoài OLS chính và kiểm định bền vững ở Mục 4.5, do dữ liệu mô phỏng giới hạn và bài nghiên cứu tập trung vào phương pháp chính.

### 4.5 Kiểm định tính bền vững (Robustness Check)

Bảng 4.4 kiểm định bền vững hai kịch bản độc lập (dữ liệu mô phỏng):

| Kịch bản | Thay đổi | ai_idx (ASSET_B) | p-value | Kết luận |
|---|---|---|---|---|
| K1 (cơ sở) | realized_vol ~ ai_idx + close + volume | 0.0754 | 0.001 | Ý nghĩa |
| K2 (thay thang đo biến phụ thuộc) | Thay biến động lăn 20 ngày bằng biến động lăn 10 ngày | 0.0518 | 0.109 | Không ý nghĩa |
| K3 (thay khung thời gian) | Loại bỏ năm 2022 (n = 501) | -0,0005 | 0,990 | Không ý nghĩa |

*Chú: Dữ liệu mô phỏng minh họa pipeline.*

Diễn giải: Kết quả **không bền vững** ở cả hai kịch bản: khi thay thang đo biến động (K2, p=0,109) và khi loại bỏ năm 2022 (K3, hệ số gần bằng 0, p=0,990). Điều này cho thấy hệ số dương và có ý nghĩa ở mô hình cơ sở với ASSET_B phụ thuộc chặt vào khung thời gian/thang đo trong dữ liệu mô phỏng, nên không thể khẳng định tác động của AI đến biến động ngay cả trong phạm vi mô phỏng. Kết quả lưu ở tai lieu kem theo.

### 4.6 Thảo luận kết quả nghiên cứu

Kết quả mô phỏng được đối chiếu với lý thuyết Mục 2.2 và thực nghiệm Mục 2.3 như sau:

- Về H1 (AI tăng hiệu quả thị trường): Dữ liệu mô phỏng không trực tiếp kiểm tra sai lệch giá (mispricing) do thiếu dữ liệu giá trị nội tại, do không thể chốt H1 từ dữ liệu mô phỏng này. Nghiên cứu thực nghiệm quốc tế (Lopez-Lira & Tang, 2023; Gu, Kelly & Xiu, 2020) cho thấy AI/LLM có xu hướng cải thiện hiệu quả giá, phù hợp H1.
- Về H2 (AI cải thiện năng động, thu hẹp spread): Dữ liệu mô phỏng không chạy trực tiếp spread làm biến phụ thuộc chính trong Bảng 4.3 (chạy realized_vol), do không thể chốt H2 từ kết quả này. Nghiên cứu thực nghiệm quốc tế (Hendershott & Riordan, 2012; Boehmer, Fong & Wu, 2012; Lyle & Naughton, 2015) cho thấy giao dịch thuật toán cải thiện chất lượng/năng động thị trường, phù hợp H2.
- Về H3 (AI tác động đến biến động): Kết quả mô phỏng cho thấy hệ số ai_idx dương và ý nghĩa không nhất quán trên ba tài sản (ASSET_B p=0,001; ASSET_C p=0,046; ASSET_A p=0,094), nhưng kiểm định bền vững ở Mục 4.5 cho thấy kết quả với ASSET_B mất ý nghĩa khi thay thang đo (p=0,109) và khi loại bỏ năm 2022 (p=0,990). Do đó, ngay trong dữ liệu mô phỏng, H3 chỉ được hỗ trợ yếu ở mô hình cơ sở và không bền vững. Điều này phù hợp với lý thuyết cấu trúc thị trường (Foucault, Pagano & Röll, 2023) về phản hồi cực nhanh của giao dịch thuật toán, và lý thuyết hành vi về herding của các mô hình AI tương tự.

**Tóm tắt Chương 4:** Dữ liệu mô phỏng minh họa pipeline cho thấy hệ số của ai_idx đối với biến động dương nhưng không nhất quán giữa các tài sản và không bền vững trước hai thay đổi ở Mục 4.5. Do dùng dữ liệu mô phỏng, toàn bộ kết luận ở đây chỉ mang tính minh họa phương pháp, không phải bằng chứng thực nghiệm.

![Hình 4.1 Đường đi giá tài sản (mô phỏng)](image/ai-market-eff/fig-4-1-price-path.png)
*Hình 4.1: Đường đi giá của 3 tài sản trong giai đoạn 2021–2023 (dữ liệu mô phỏng minh họa pipeline).*

![Hình 4.2 Phân tán chỉ số áp dụng AI vs biến động (mô phỏng)](image/ai-market-eff/fig-4-2-ai-vol-scatter.png)
*Hình 4.2: Mối quan hệ giữa chỉ số áp dụng AI (ai_idx) và biến động lẻ (realized_vol) trên toàn bộ quan sát (dữ liệu mô phỏng minh họa pipeline).*

![Hình 4.3 Hệ số AI_idx theo từng tài sản (mô phỏng)](image/ai-market-eff/fig-4-3-ai-coef-by-asset.png)
*Hình 4.3: So sánh hệ số của chỉ số áp dụng AI đối với biến động theo từng tài sản (dữ liệu mô phỏng minh họa pipeline).*

## CHƯƠNG 5: KẾT LUẬN VÀ HÀM Ý CHÍNH SÁCH

### 5.1 Kết luận nghiên cứu và trả lời các giả thuyết

Vì dữ liệu dùng là mô phỏng minh họa pipeline (không phải dữ liệu thực nghiệm), bài nghiên cứu **không khẳng định kết quả thực nghiệm** và chỉ trả lời các giả thuyết ở mức minh họa phương pháp:

- H1 (AI ↑ → hiệu quả thị trường ↑): **Không kiểm tra được** từ dữ liệu mô phỏng này (thiếu biến sai lệch giá/giá trị nội tại). Cần dữ liệu thực nghiệm ở Bước mở rộng.
- H2 (AI ↑ → năng động ↑, spread ↓): **Không kiểm tra trực tiếp được** từ Bảng 4.3 (chạy biến động làm biến phụ thuộc chính). Cần dữ liệu thực nghiệm.
- H3 (mức ứng dụng AI cao → biến động tăng hoặc giảm): Ở mô hình cơ sở, hệ số dương và ý nghĩa không nhất quán (ASSET_B p=0,001; ASSET_C p=0,046; ASSET_A p=0,094) → **H3 được hỗ trợ một phần rất yếu ở mức minh họa**, và bị suy yếu bởi kiểm định bền vững (Mục 4.5).

### 5.2 Hàm ý chính sách và quản trị

Mọi hàm ý dưới đây gắn với kết quả/bảng/hình/giả thuyết cụ thể ở Chương 4 và Chương 5.1, với điều kiện áp dụng và rủi ro. Do dữ liệu là mô phỏng, hàm ý chỉ mang tính tham chiếu phương pháp, không phải khuyến nghị chính sách dựa trên bằng chứng thực nghiệm.

#### 5.2.1 Đối với cơ quan quản lý và hoạch định chính sách

Gắn với kết quả H3 (biến động) và Hình 4.3 (hệ số AI_idx không nhất quán theo tài sản), Bảng 4.4 (kiểm định bền vững phụ thuộc định nghĩa biến):
1. **Rà soát và cập nhật quy định về giao dịch thuật toán/HFT:** Thiết lập thời gian tối thiểu giữa các lệnh, giới hạn tỷ lệ lệnh hủy, và circuit breaker cho các đợt biến động bất thường liên quan đến phản hồi đồng bộ của mô hình AI. Điều kiện áp dụng: cần dữ liệu thanh khoản và sổ lệnh chi tiết từ sàn. Rủi ro: quy định quá chặt có thể làm giảm năng động và gây khó khăn cho nhà đầu tư lẻ.
2. **Yêu cầu công khai mức độ áp dụng AI và quản lý rủi ro mô hình (model risk management):** Các định chế tài chính phải công khai mức độ sử dụng AI trong giao dịch và kiểm tra duyệt mô hình trước khi đưa vào thực tế. Điều kiện áp dụng: cơ quan quản lý có thể tiếp cận dữ liệu mô hình. Rủi ro: chi phí tuân thủ cao cho các định chế nhỏ.

#### 5.2.2 Đối với các định chế tài chính

Gắn với kết quả H3 và Hình 4.1 (đường đi giá biến động), Bảng 4.3 (hệ số ai_idx khác nhau theo tài sản):
1. **Cải thiện cấu trúc sổ lệnh hạn chế (LOB) và cung cấp dữ liệu giao dịch minh bạch:** Giúp giảm chênh lệch mua bán và cải thiện năng động, phù hợp H2. Điều kiện áp dụng: sàn giao dịch có khả năng kỹ thuật. Rủi ro: chi phí nâng cấp hệ thống.
2. **Áp dụng quản lý rủi ro mô hình AI, kiểm tra duyệt mô hình trước khi đưa vào thực tế:** Gắn với kết quả kiểm định bền vững Bảng 4.4 (kết quả phụ thuộc định nghĩa biến). Điều kiện áp dụng: định chế có đội ngũ quản lý rủi ro. Rủi ro: tiết lộ chiến thuật giao dịch nếu công khai quá nhiều thông tin mô hình.
3. **Hợp tác giữa các sàn quốc tế trong chia sẻ thông tin về giao dịch thuật toán xuyên biên giới:** Gắn với phạm vi quốc tế ở Chương 1.7. Điều kiện áp dụng: sự hợp tác pháp lý giữa các quốc gia. Rủi ro: rủi ro bảo mật và chủ quyền dữ liệu.

#### 5.2.3 Đối với nhà đầu tư

Gắn với kết quả H3 (biến động không nhất quán) và Hình 4.2 (phân tán ai_idx vs biến động), Bảng 4.3:
1. **Hiểu rõ giới hạn của robo-advisor và tín hiệu giao dịch AI:** Không đảm bảo lợi nhuận, có thể bám theo nhau (herding). Điều kiện áp dụng: nhà đầu tư cần được trang bị kiến thức tài chính. Rủi ro: rủi ro mô hình AI bị lỗi hoặc dựa trên dữ liệu quá khứ không đại diện cho tương lai.
2. **Đa dạng hóa danh mục và không phụ thuộc hoàn toàn vào một mô hình AI duy nhất:** Gắn với kết quả H3 phụ thuộc tài sản. Điều kiện áp dụng: nhà đầu tư có vốn đủ để đa dạng hóa. Rủi ro: chi phí giao dịch tăng khi đa dạng hóa quá nhiều.
3. **Theo dõi biến động và biên độ mua bán trước khi giao dịch, đặc biệt trong các đợt tin tức lớn:** Gắn với Hình 4.1 và Hình 4.2. Điều kiện áp dụng: truy cập dữ liệu thị trường real-time. Rủi ro: rủi ro thanh khoản giảm đột ngột trong các đợt sốc giá.

### 5.3 Hạn chế của nghiên cứu và hướng phát triển

Hạn chế:
1. **Dữ liệu mô phỏng, không phải dữ liệu thực nghiệm:** Toàn bộ Chương 4–5 sử dụng dữ liệu mô phỏng minh họa pipeline (tai lieu kem theo tai lieu kem theo không phải dữ liệu thị trường thực. Do đó, không khẳng định kết quả thực nghiệm về tác động của AI đến thị trường tài chính.
2. **Phụ thuộc vào dữ liệu công khai/API:** Dữ liệu thị trường thực (giá, khối lượng, spread, chỉ số AI) có thể không đầy đủ hoặc có chi phí truy cập cao; dữ liệu riêng tư của quỹ hedge và công ty giao dịch thuật toán không công khai.
3. **Vấn đề endogeneity:** Mối liên hệ nhân xúc giữa AI và hiệu quả thị trường khó khẳng định hoàn toàn do AI có thể được áp dụng nhiều hơn ở thị trường đã hiệu quả.
4. **Mô hình đơn giản:** OLS cơ bản không xử lý đủ các vấn đề dữ liệu bảng phức tạp, biến công cụ, hoặc cú sốc thị trường.

Hướng phát triển:
1. Thu thập dữ liệu cao tần từ sàn giao dịch (nếu được phép truy cập công khai) và chạy lại quy trình thu thập và phân tích dữ liệu.
2. Xây dựng biến strumental variable hoặc dùng sự kiện shocks để kiểm định quan hệ nhân quả.
3. Mở rộng sang nhiều thị trường mới nổi hơn, bao gồm Việt Nam, và nhiều loại tài sản hơn.
4. Kết hợp phát hiện tin tức dựa trên LLM (Lopez-Lira & Tang, 2023) vào mô hình kiểm định hiệu quả thị trường.

## TÀI LIỆU THAM KHẢO

(APA 7th biến thể UEH, A–Z theo họ tác giả đầu, khớp 100% với trích dẫn trong bài. Các nghiên cứu này đã được kiểm chứng tồn tại nguồn qua Crossref/arXiv và ghi trong bảng 50 tại tai lieu kem theo toàn văn của các bài paywall sẽ được truy cập theo quy định pháp lý nếu triển khai thực tế.)

Amdouni, A. (2025). Artificial intelligence and financial market forecasting. In *Advances in computational intelligence and robotics: Artificial intelligence for financial risk management and analysis* (pp. 111–122). IGI Global. https://doi.org/10.4018/979-8-3373-1200-2.ch005

Avramov, D. (2001). Stock return predictability and model uncertainty. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.260591

Bai, Y. (2026). Two essays in stock return predictability. [Bài nghiên cứu]. https://doi.org/10.32469/10355/105011

Barberis, N., & Thaler, R. (2003). A survey of behavioral finance. In G. M. Constantinides, M. Harris, & R. M. Stulz (Eds.), *Handbook of the economics of finance* (Vol. 1, pp. 1053–1123). Elsevier.

Benos, E., & Sagade, S. (2012). Price discovery and the cross-section of high-frequency trading. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.2184302

Boehmer, E., Fong, K., & Wu, J. (2012). Algorithmic trading and market quality: International evidence. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.2022034

Brogaard, J., Hendershott, T. J., & Riordan, R. (2012). High frequency trading and price discovery. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.1938769

Brogaard, J., Hendershott, T. J., & Riordan, R. (2013). High frequency trading and price discovery. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.2341037

Celik, M. S. (2024). High-frequency trading; Price discovery and Efficient Market Hypothesis. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.4959224

Cestonaro, T. (2026). High-frequency trading and price discovery: The role of strategic runs. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.6172000

Clarke, D. (2020). Robo-advisors – Market impact and fiduciary duty of care to retail investors. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.3539122

Coupez, E. (2025). The impact of artificial intelligence and algorithmic trading on stock market behavior, volatility, and stability. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.5403804

Cui, X. (2025). A novel artificial intelligence model for financial market prediction and algorithmic trading. *Research Square preprint*. https://doi.org/10.21203/rs.3.rs-7016474/v1

Fama, E. F. (1970). Efficient capital markets: A review of theory and empirical work. *The Journal of Finance, 25*(2), 383–417.

Fama, E. F. (1991). Efficient capital markets: II. *The Journal of Finance, 46*(5), 1575–1617.

Foucault, T., Pagano, M., & Röll, A. (2023). Algorithmic and high-frequency trading. In *Market liquidity* (pp. 320–356). Oxford University Press. https://doi.org/10.1093/oso/9780197542064.003.0009

Franck, J.-U., & Linardatos, D. (2019). Schutz der Robo Advisor vor Marktbarrieren: Zugriffsrechte auf Banken-Schnittstellen? (Protecting robo advisors against market barriers: Access rights to bank interfaces?). *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.3486118

Grossman, S. J., & Stiglitz, J. E. (1980). On the impossibility of informationally efficient markets. *American Economic Review, 70*(3), 393–408.

Gu, S., Kelly, B., & Xiu, D. (2020). Empirical asset pricing via machine learning. *The Review of Financial Studies, 33*(5), 2223–2273. https://doi.org/10.1093/rfs/hhaa009

Guo, H., & Savickas, R. (2006). Understanding stock return predictability. *Federal Reserve Bank of St. Louis Working Paper 2006.019*. https://doi.org/10.20955/wp.2006.019

Hadzic, M., Weinbaum, D., & Yehuda, N. (2015). News content, investor misreaction, and stock return predictability. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.2653920

*Artificial intelligence as a driver of financial forecasting accuracy in the US stock market*. (2026). https://doi.org/10.65676/pp.226

Harshitha Moulya, V., Helen Josephine, V. L., & Jeevananda, S. (2025). Predicting stock market volatility and market crash using deep learning methods. In *Information systems engineering and management: The impact of artificial intelligence on finance* (pp. 343–366). Springer. https://doi.org/10.1007/978-3-031-92916-8_17

Hendershott, T. J., & Riordan, R. (2012). Algorithmic trading and the market for liquidity. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.2001912

Hendershott, T. J., & Riordan, R. (2012). High frequency trading and price discovery. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.1928510

An, H., Gu, Y., & Zhong, H. (2011). The study of effectiveness of U.S. financial regulation based on the financial market efficiency. *2011 2nd International Conference on AIMSEC*, 843–846. https://doi.org/10.1109/aimsec.2011.6010284

Hasanudin. (2025). The impact of robo-advisors and risk tolerance on retail investor portfolio performance. *Journal of Ecohumanism, 4*(1). https://doi.org/10.62754/joe.v4i1.5977

International Monetary Fund. Monetary and Capital Markets Department. (2024). Advances in artificial intelligence: Implications for capital market activities. In *Global Financial Stability Report, October 2024* (chapter). https://doi.org/10.5089/9798400277573.082.ch003

King, M., & Rime, D. (2011). Algorithmic trading and FX market liquidity. *CFA Institute Magazine, 22*(3), 15–17. https://doi.org/10.2469/cfm.v22.n3.5

Kuldasheva, Z., & Narziyev, A. (2026). Artificial intelligence tools in investment decision-making: Prospects and risks for Uzbekistan's financial market. *Nashrlar, 5*(2), 241–244. https://doi.org/10.60078/2026-vol5-iss2-pp241-244

Lokeshwari, D. V. (2025). Artificial intelligence in financial inclusion: An impact on financial accessibility and efficiency in India. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.5285866

Leone, V., & Kwabi, F. (2019). High frequency trading, price discovery and market efficiency in the FTSE100. *Economics Letters, 181*, 174–177. https://doi.org/10.1016/j.econlet.2019.05.022

Lim, R. (2026). Can artificial intelligence detect financial market stress? Evidence from machine learning models. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.7560456

Lopez-Lira, A., & Tang, Y. (2023). Can ChatGPT forecast stock price movements? Return predictability and large language models. *arXiv:2304.07619 [q-fin.ST]*. https://arxiv.org/abs/2304.07619

Lyle, M. R., & Naughton, J. P. (2015). How does algorithmic trading improve market quality? *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.2587730

Murthi, A., & Anastasia, N. (2023). Pengaruh perilaku bias terhadap keputusan investasi oleh investor dengan moderasi robo advisor. *Manajemen Dewantara, 7*(1), 95–105. https://doi.org/10.30738/md.v7i1.13762

Poitras, G. (2012). What happened on 6 May 2010? Anatomy of the flash crash. In *Handbook of research on stock market globalization* (chapter). Edward Elgar. https://doi.org/10.4337/9780857938183.00022

Raffestin, L. (2023). High-frequency trading and price efficiency: A unified model. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.4598559

Rashidov, S. (2026). Artificial intelligence in fraud detection for digital financial services: Efficiency gains and ethical risks. *Nashrlar, 5*(2), 229–232. https://doi.org/10.60078/2026-vol5-iss2-pp229-232

Rathod, H. D. (2025). Algorithmic portfolio optimization for retail investors: Robo-advisor performance. *Journal of Research in Science and Engineering, 7*(5), 80–83. https://doi.org/10.53469/jrse.2025.07(05).16

Saigal, R., & AlShelahi, A. (2019). Predicting the next stock market 'flash crash'. https://doi.org/10.64628/aai.47q59amqh

Schwert, G. W. (1998). Stock market volatility: Ten years after the crash. *NBER Working Paper w6381*. https://doi.org/10.3386/w6381

Shi, F., Broussard, J. P., & Booth, G. G. (2019). Modeling flash crash behavior in a stock market using multivariate Hawkes processes. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.3425664

Sherine, Indrajani, & Mulyono. (2026). AI robo-advisor adoption impact on financial inclusion, financial literacy, and investment habit of Millennial and Gen Z retail investor in Indonesia. *2026 8th International Symposium on Computational and Business Intelligence (ISCBI)*, 198–203. https://doi.org/10.1109/iscbi69404.2026.11496101

Shleifer, A. (2000). *Inefficient markets: An introduction to behavioral finance*. Oxford University Press.

Siby, J. (2025). Artificial intelligence in investing: Transforming financial decision-making and market strategies. *International Journal of Research Publication and Reviews, 6*(3), 2639–2647. https://doi.org/10.55248/gengpi.6.0325.1193

Storms, K., Kapraun, J., & Rudolf, M. (2015). Can retail investor attention enhance market efficiency? Insights from search engine data. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.2636839

Srivastava, P., & Chopra, P. (2024). Investor behavior and market efficiency in emerging markets. In *Unveiling investor biases that shape market dynamics* (pp. 137–160). IGI Global. https://doi.org/10.4018/979-8-3693-9380-2.ch006

Tong, L. (n.d.). Essays on mutual fund performance, ambiguity aversion, and high frequency trading. [Bài nghiên cứu cao học]. https://doi.org/10.17077/etd.5qyhtx95

Tupe, V. A., & Bankar, B. R. (2026). An analysis of different generations retail investor behaviour and perception to fintech-based robo-advisor in India. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.6386998

Upson, J., & Van Ness, R. A. (2017). Multiple markets, algorithmic trading, and market liquidity. *Journal of Financial Markets, 32*, 49–68. https://doi.org/10.1016/j.finmar.2016.05.004

Wang, J., Ji, L., & Chen, S. (2026). Algorithmic trading regulation and stock market liquidity: Evidence from China's A-share market. *International Journal of Financial Studies, 14*(9), 239. https://doi.org/10.3390/ijfs14090239

Xu, C. (2026). Capital misallocation and stock return predictability. [Bài nghiên cứu]. https://doi.org/10.14711/thesis-b1514968

Yao, K. (2026). The transformative influence of artificial intelligence on capital market efficiency and financial decision-making. *SHS Web of Conferences, 242*, 02002. https://doi.org/10.1051/shsconf/202624202002

Yates, M. (2006). The attention hypothesis and stock return predictability. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.890457

Yun, J. Y. (2026). An analysis of Japan's robo-advisor market: Changes since the introduction of the new NISA system and implications for the Korean market. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.7235159

Zhang, F. (2010). High-frequency trading, stock volatility, and price discovery. *SSRN Electronic Journal*. https://doi.org/10.2139/ssrn.1691679

Zhao, D., & Zhang, W. (2021). Technical path of artificial intelligence compliance efficiency. In *Financial mathematics and fintech: Artificial financial intelligence in China* (pp. 55–65). Springer. https://doi.org/10.1007/978-981-16-5592-0_3

Yadav, Y. (2018). Algorithmic trading and market regulation. In *Global algorithmic capital markets* (pp. 232–259). Oxford University Press. https://doi.org/10.1093/oso/9780198829461.003.0009

## PHỤ LỤC

Phụ lục 1: Bảng 55 nghiên cứu đầy đủ (xem tai lieu kem theo  
Phụ lục 2: Công cụ thu collecte (yfinance/Alpha Vantage, API sàn, báo cáo công ty) — chi tiết tại tai lieu kem theo  
Phụ lục 3: Từ điển biến (dẫn từ Bảng 3.1 Chương 3).  
Phụ lục 4: Script thu thập và phân tích dữ liệu mô phỏng (tai lieu kem theo tai lieu kem theo — dùng để tái lập kết quả mô phỏng ở Chương 4.