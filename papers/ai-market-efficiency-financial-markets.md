# Trí tuệ nhân tạo có làm thị trường tài chính “hoàn hảo” hơn? Biến động, thanh khoản và hiệu quả dạng yếu của SPY, QQQ và DIA giai đoạn 2020–2024

Tác giả: **Lê Văn Hạnh**


## LỜI CAM ĐOAN

Tôi cam đoan bài nghiên cứu này được tự thực hiện dưới sự hướng dẫn; số liệu và trích dẫn lấy từ nguồn tin cậy công khai, xử lý đúng quy trình học thuật, trích dẫn đầy đủ theo APA 7th biến thể UEH, và chưa nộp để xin học vị hoặc chương trình khác. Dữ liệu định lượng trong Chương 4 là dữ liệu thị trường thật (giá và khối lượng giao dịch ngày của các ETF SPY, QQQ, DIA trên Yahoo Finance, giai đoạn 2020–2024) thu thập bằng mã nguồn kèm theo; mọi bảng và hình đều truy vết được về lệnh chạy. Biến mốc hậu LLM (từ ngày 30/11/2022) là proxy theo sự kiện, không phải thước đo trực tiếp mức độ ứng dụng AI vì vậy kết luận mang tính mô tả tương quan, không khẳng định quan hệ nhân quả.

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
**Danh mục hình (theo chương):** Hình 4.1 (chỉ số giá chuẩn hoá), Hình 4.2 (log khối lượng vs biến động, SPY), Hình 4.3 (hệ số post_llm theo ETF).

## TÓM TẮT

**Kết quả chính: sau mốc hậu LLM (30/11/2022), thị trường đo bằng ba ETF SPY, QQQ và DIA trở nên ít biến động hơn, thanh khoản hơn và khó dự báo tuyến tính hơn — tức hiệu quả hơn ở các chiều có thể đo được — dù chưa kiểm chứng được biên độ mua bán và chưa thể khẳng định AI là nguyên nhân.** Cụ thể, biến động lăn 20 ngày thấp hơn có ý nghĩa sau mốc ở cả ba ETF khi kiểm soát log khối lượng (SPY −0,0532; QQQ −0,0715; DIA −0,0655; p<0,001), chỉ số bất thanh khoản Amihud giảm có ý nghĩa (thanh khoản cải thiện), và tự tương quan bậc một của lợi nhuận tiến gần về 0 (SPY: −0,194 trước mốc xuống 0,044 sau mốc). Kết quả giữ nguyên chiều và ý nghĩa khi thay thang đo biến động và khi loại năm 2020 hoặc 2022.

Bài nghiên cứu trả lời câu hỏi liệu trí tuệ nhân tạo (AI) ngày càng phát triển có làm thị trường tài chính “hoàn hảo” hơn hay không, với “hoàn hảo” gồm hiệu quả thị trường theo Giả thuyết Thị trường Hiệu quả (EMH) và chất lượng thị trường. Bài tổng hợp 55 nghiên cứu đã kiểm chứng. Phần thực nghiệm dùng dữ liệu thật từ Yahoo Finance: giá điều chỉnh và khối lượng giao dịch ngày của SPY, QQQ và DIA giai đoạn 2020–2024 (3.774 quan sát tài sản-ngày). Biến mốc post_llm bằng 1 từ ngày 30/11/2022 (phát hành ChatGPT công khai) là proxy cho chế độ ứng dụng LLM/AI lan tỏa, không phải thước đo trực tiếp mức dùng AI; kiểm định ADF/PP/JB cho thấy lợi nhuận và biến động dừng nhưng phân phối lệch chuẩn, đuôi dày.

Hạn chế quyết định là giai đoạn trước mốc chứa cú sốc COVID-19, nên khác biệt trước/sau là tương quan theo chế độ thời gian: bằng chứng *phù hợp với* giả thuyết AI làm thị trường hiệu quả và thanh khoản hơn, nhưng không loại trừ các nguyên nhân vĩ mô khác và không khẳng định quan hệ nhân quả. Từ khóa: trí tuệ nhân tạo, hiệu quả thị trường, thanh khoản, biến động, giao dịch thuật toán, EMH.

## ABSTRACT

**Main finding: after the post-LLM break (30 November 2022), US equity ETFs SPY, QQQ and DIA became less volatile, more liquid and harder to predict linearly — i.e. more efficient on the dimensions that can be measured — although the bid–ask spread could not be tested and causality cannot be attributed to AI.** Twenty-day rolling volatility is significantly lower after the break for all three ETFs controlling for log volume (SPY −0.0532; QQQ −0.0715; DIA −0.0655; p<0.001), the Amihud illiquidity index falls significantly (improved liquidity), and first-order return autocorrelation moves closer to zero (SPY: −0.194 before to 0.044 after). Results are unchanged in sign and significance under an alternative volatility measure and when excluding 2020 or 2022.

The study asks whether rapidly developing artificial intelligence (AI) makes financial markets more “perfect”, spanning efficiency under the Efficient Market Hypothesis (EMH) and market quality. It synthesises fifty-five verified studies. Empirically it uses real Yahoo Finance data — daily adjusted prices and volumes for SPY, QQQ and DIA over 2020–2024 (3,774 asset-days). A post-LLM indicator from 30 November 2022 (the public ChatGPT release) proxies the regime of widespread LLM/AI adoption rather than measuring AI use directly; ADF/PP tests support stationarity, with non-normal fat-tailed distributions.

The decisive limitation is that the pre-period contains the COVID-19 shock, so the pre/post contrast is a time-regime correlation: the evidence is *consistent with* AI making markets more efficient and liquid, but does not exclude other macro explanations and does not establish causality. Keywords: artificial intelligence, market efficiency, liquidity, volatility, algorithmic trading, EMH.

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

Bài có năm chương. Chương 1 giới thiệu nghiên cứu. Chương 2 trình bày tổng quan lý thuyết và nghiên cứu liên quan. Chương 3 trình bày phương pháp nghiên cứu (dữ liệu và định nghĩa biến kèm Bảng 3.1, mô hình nghiên cứu, phương pháp). Chương 4 trình bày kết quả định lượng trên dữ liệu thật Yahoo Finance (SPY/QQQ/DIA, 2020–2024). Chương 5 trình bày kết luận, trả lời các giả thuyết, hàm ý chính sách (cho cơ quan quản lý, định chế tài chính, nhà đầu tư) và hạn chế. Sau Chương 5 là tài liệu tham khảo (APA 7th biến thể UEH) và phụ lục.

## CHƯƠNG 2: TỔNG QUAN LÝ THUYẾT VÀ NGHIÊN CỨU LIÊN QUAN

### 2.1 Các khái niệm cơ bản

#### 2.1.1 Khái niệm và cách lượng hóa biến độc lập (X)

Biến độc lập X là mức độ áp dụng trí tuệ nhân tạo (AI) trong giao dịch và tổ chức tài chính. AI được hiểu theo nghĩa rộng, bao gồm: (i) giao dịch thuật toán (algorithmic trading): sử dụng chương trình máy tính để sinh và thực thi lệnh giao dịch dựa trên các quy tắc trước đã thiết lập; (ii) giao dịch tần số cao (HFT): nhóm con của giao dịch thuật toán, thực hiện số lượng lớn lệnh trong khoảng thời gian cực ngắn (mili giây đến micro giây); (iii) tư vấn đầu tư tự động (robo-advisor): nền tảng dùng thuật toán để xây dựng và quản lý danh mục đầu tư cho nhà đầu tư lẻ; (iv) tín hiệu giao dịch từ mô hình ngôn ngữ lớn (LLM): dùng mô hình như ChatGPT, GPT-4 để phân tích tin tức và dự báo phản ứng giá (Lopez-Lira & Tang, 2023).

Cách lượng hóa X: biến X được đo bằng chỉ số tổng hợp (AI adoption index) gồm các thành phần: tỷ lệ lệnh giao dịch thuật toán trên tổng khối lượng lệnh, số lượng công ty quỹ sử dụng ML/DL trong định giá, mức độ tham gia của robo-advisor trong tổng tài sản quản lý, và tần suất sử dụng tín hiệu LLM trong báo cáo nghiên cứu chứng khoán. Các thành phần này được chuẩn hóa và tổng hợp thành chỉ số X trong khoảng [0,1], với 0 = không áp dụng AI, 1 = áp dụng AI tối đa. Định nghĩa chi tiết và đơn vị được ghi trong Bảng 3.1. Trong phần thực nghiệm, do chưa có chuỗi chỉ số ứng dụng AI công khai ở tần suất ngày, bài dùng biến giả hậu LLM (từ 30/11/2022) làm proxy chế độ lan tỏa LLM; hạn chế này được nêu rõ ở Mục 5.3.

#### 2.1.2 Khái niệm và cách lượng hóa biến phụ thuộc (Y)

Biến phụ thuộc Y gồm hai nhóm: hiệu quả thị trường và chất lượng thị trường.

Hiệu quả thị trường theo EMH: Giả thuyết Thị trường Hiệu quả (Fama, 1970; Fama, 1991) khẳng định giá tài sản phản ánh đầy đủ tất cả thông tin có sẵn. EMH có ba dạng: dạng yếu, dạng bán mạnh và dạng mạnh. Cách lượng hiệu quả: (i) sai lệch giá (mispricing) — khoảng cách giữa giá thị trường và giá trị nội tại ước lượng bằng mô hình định giá tài sản (CAPM, Fama–French 3 nhân tố, hoặc mô hình ML của Gu, Kelly & Xiu, 2020); (ii) tốc độ phản ánh thông tin — thời gian giá cần để thích ứng hoàn toàn với một tin tức mới; (iii) lợi nhuận bất thường (abnormal return) sau sự kiện tin tức.

Chất lượng thị trường: gồm ba chỉ số chính:
- Năng động (liquidity): khả năng mua bán tài sản nhanh chóng mà không làm thay đổi đáng kể giá. Đo bằng khối lượng giao dịch trung bình hàng ngày, tỷ số turnover, và độ sâu sổ lệnh (LOB depth).
- Biên độ mua bán (bid-ask spread): chênh lệch giữa giá mua tốt nhất và giá bán tốt nhất trên sổ lệnh. Biên độ hẹp hơn cho thấy chất lượng thị trường cao hơn, chi phí giao dịch thấp hơn.
- Biến động giá (price volatility): độ dao động của giá trong một khoảng thời gian. Đo bằng độ lệch chuẩn của log-lợi nhuận hàng ngày, mô hình GARCH, hoặc biến động lăn (realized volatility).

### 2.2 Các lý thuyết nền tảng

Ba lý thuyết nền tảng dưới đây được trình bày theo cùng một cấu trúc: giả định cốt lõi, cơ chế truyền dẫn từ việc ứng dụng AI tới các biến của đề tài, dự báo chiều tác động cho từng giả thuyết, giới hạn và điều kiện đảo chiều, rồi hàm ý cho bối cảnh thị trường. Cách trình bày thống nhất này nhằm tránh việc trích lý thuyết như khẩu hiệu: mỗi lý thuyết phải sinh ra một dự báo có thể kiểm chứng và bị kiểm chứng được bằng chính thiết kế ở Chương 3.

**Lý thuyết 1: Giả thuyết thị trường hiệu quả (EMH) và nghịch lý Grossman–Stiglitz.** EMH, được hệ thống hoá bởi Fama (1970) và cập nhật ở Fama (1991), cho rằng giá tài sản phản ánh đầy đủ thông tin có sẵn tương ứng với ba mức độ: dạng yếu (chỉ thông tin giá quá khứ), dạng bán mạnh (mọi thông tin công khai) và dạng mạnh (cả thông tin nội bộ). Giả định cốt lõi là nhà đầu tư cạnh tranh và giao dịch trên cơ sở thông tin, chi phí giao dịch đủ thấp và không có rào cản lớn khiến giá không điều chỉnh về giá trị cơ bản. Hàm ý kiểm chứng được của EMH là lợi nhuận bất thường sau khi điều chỉnh rủi ro không tồn tại một cách hệ thống; do đó, tốc độ giá phản ánh tin mới và mức độ tự tương quan của lợi nhuận là các thước đo vận hành được của hiệu quả. Grossman và Stiglitz (1980) chỉ ra nghịch lý nội tại: nếu giá phản ánh hoàn toàn mọi thông tin thì không nhà đầu tư nào có động lực bỏ chi phí thu thập thông tin, và thị trường tự suy giảm hiệu quả. Cân bằng vì thế phải chứa một mức độ kém hiệu quả vừa đủ để bù đắp chi phí thông tin.

Cơ chế AI truyền vào lý thuyết này qua hai kênh. Kênh thứ nhất là chi phí xử lý thông tin: mô hình ngôn ngữ lớn và học máy đọc tin tức, báo cáo và dữ liệu thay thế với chi phí biên gần bằng không, làm giảm chi phí mà Grossman–Stiglitz đặt làm trung tâm; khi chi phí thu thập và xử lý tin giảm, cân bằng có thể dịch chuyển tới mức giá chứa nhiều thông tin hơn, tức hiệu quả cao hơn. Kênh thứ hai là tốc độ cạnh tranh: khi nhiều bên cùng dùng công cụ nhanh, sai lệch giá bị khai thác và đóng lại nhanh hơn, rút ngắn thời gian tồn tại của lợi nhuận bất thường. Từ hai kênh này, lý thuyết sinh dự báo chính cho H1: mức ứng dụng AI cao hơn gắn với hiệu quả thị trường cao hơn, thể hiện ở tự tương quan lợi nhuận tiến gần về 0 và phản ứng giá với tin tức nhanh và đầy đủ hơn. Dự báo cho H2 và H3 yếu hơn: EMH tự thân không nói nhiều về biên độ mua bán hay biến động, ngoại trừ hàm ý gián tiếp rằng thị trường hiệu quả hơn thường có sai lệch giá ngắn hạn nhỏ hơn.


**Lý thuyết 2: Cấu trúc thị trường và chất lượng thị trường.** Lý thuyết vi cấu trúc, đại diện bởi các phân tích về sổ lệnh hạn chế và giao dịch thuật toán trong Foucault, Pagano và Röll (2023), giải thích giá và thanh khoản bằng tương tác giữa người cung cấp thanh khoản, người giao dịch theo thông tin và người giao dịch theo nhu cầu thanh khoản. Giả định cốt lõi là mọi lệnh đều phải trả một chi phí: chi phí lựa chọn bất lợi khi đối tác có thông tin tốt hơn, chi phí tồn kho khi người làm thị trường nắm giữ vị thế, và chi phí chờ đợi khi lệnh không được khớp ngay. Biên độ mua bán vì vậy không phải con số tuỳ tiện mà là giá của ba chi phí này. Thanh khoản cao đồng nghĩa chi phí thực thi cho cùng một khối lượng giao dịch thấp.

Cơ chế AI truyền vào lý thuyết này theo hai hướng đối nghịch. Hướng tích cực: thuật toán và giao dịch tần số cao tự động đặt lệnh hai phía, cập nhật báo giá trong mili giây và thu hẹp thời gian chờ, qua đó cung cấp thanh khoản liên tục và thu hẹp biên độ; các sàn giao dịch điện tử và nhà làm thị trường dùng AI cũng quản lý tồn kho tốt hơn. Hướng tiêu cực: thông tin bất đối xứng tăng khi một số bên có mô hình nhanh hơn, khiến người làm thị trường mở rộng biên độ để tự bảo hiểm hoặc rút thanh khoản trong lúc thị trường căng thẳng; phản hồi tốc độ cao cũng có thể khuếch đại biến động trong ngắn hạn. Từ đó, lý thuyết sinh dự báo có điều kiện cho H2: ứng dụng AI cao hơn gắn với thanh khoản cao hơn và biên độ thấp hơn trong điều kiện thị trường bình thường. Với H3, dự báo đảo chiều theo trạng thái: arbitrage bằng thuật toán làm giảm sai lệch giá và có thể làm dịu biến động khi thị trường ổn định, nhưng rút thanh khoản và phản ứng đồng bộ làm tăng biến động khi thị trường chịu cú sốc.

Giới hạn quan trọng cho đề tài là thước đo. Biên độ mua bán trực tiếp chỉ quan sát được từ dữ liệu sổ lệnh/báo giá, không có trong dữ liệu giá-khối lượng ngày công khai; vì vậy thực nghiệm vận hành H2 bằng chỉ số bất thanh khoản Amihud (độ lớn phản ứng giá trên mỗi đơn vị khối lượng) thay cho biên độ, và phải thừa nhận đây là proxy. Hơn nữa, thanh khoản đo bằng khối lượng có thể cải thiện đơn thuần vì khối lượng giao dịch toàn thị trường tăng theo chu kỳ, nên mô hình phải kiểm soát log khối lượng. Với Việt Nam, cấu trúc khớp lệnh định kỳ và biên độ dao động giá khác với thị trường khớp lệnh liên tục của Mỹ, nên dự báo H2 mang sang Việt Nam cần thận trọng: cải thiện thanh khoản từ AI phụ thuộc nhiều vào thiết kế sàn hơn là vào mô hình giao dịch.

**Lý thuyết 3: Hành vi tài chính và giới hạn của arbitrage.** Lý thuyết hành vi, được tổng hợp trong Barberis và Thaler (2003) và lập luận về giới hạn arbitrage trong Shleifer (2000), nới lỏng hai giả định của EMH cổ điển: nhà đầu tư không hoàn toàn duy lý (tâm lý bầy đàn, phản ứng thái quá/thiếu, giới hạn chú ý), và arbitrage — giao dịch sửa sai lệch giá — tốn chi phí, chịu rủi ro cơ bản và rủi ro bị buộc đóng vị thế trước khi giá hồi về giá trị. Giả định cốt lõi vì thế là sai lệch giá có thể tồn tại dai dẳng chính vì việc sửa chữa nó không miễn phí và không an toàn.

Cơ chế AI chạm vào cả hai phía của lý thuyết. Một phía, AI có thể giảm các thiên lệch hành vi: quy tắc thuật toán kỷ luật, không hoảng loạn, xử lý tin đồng đều, và chi phí giao dịch thấp giúp arbitrage được thực hiện thường xuyên và rẻ hơn; hệ quả là sai lệch giá bị thu hẹp nhanh hơn (ủng hộ H1 và chiều giảm biến động của H3 qua kênh arbitrage). Phía còn lại, các mô hình học máy được huấn luyện trên cùng dữ liệu quá khứ và cùng tín hiệu tin tức có xu hướng ra quyết định giống nhau; khi tín hiệu đảo chiều, việc thoát vị thế đồng loạt tạo hiệu ứng bán tháo/bám đuôi có hệ thống, làm biến động tăng và thanh khoản rút đi đúng lúc thị trường cần nhất. Dự báo vì vậy có điều kiện trạng thái: trong thời bình và với mô hình đa dạng, AI làm dịu biến động; trong cú sốc và với mô hình đồng nhất, AI khuếch đại biến động. Đây là lý do H3 được phát biểu hai chiều và kiểm định được tách theo giai đoạn/loại trừ năm sốc, thay vì khẳng định một chiều duy nhất.

Giới hạn của lý thuyết hành vi là tính khó kiểm chứng trực tiếp: tâm lý đám đông và giới hạn arbitrage không quan sát được từ giá và khối lượng ngày. Bài chỉ vận hành chúng qua hệ quả quan sát được (biến động, thanh khoản, tự tương quan) và kiểm định độ vững bằng cách loại các năm sốc. Hàm ý cho Việt Nam là rõ nhất ở nhóm nhà đầu tư cá nhân chiếm tỷ trọng cao: robo-advisor kỷ luật có thể giảm giao dịch cảm tính, nhưng ứng dụng tín hiệu AI đồng loạt trên mạng xã hội cũng có thể tạo sóng mua bán theo tin đồn nhanh hơn trước. Bảng đối chiếu dưới đây tổng hợp ba lý thuyết.

**Bảng 2.1: Đối chiếu lý thuyết → cơ chế AI → dự báo → giả thuyết**

| Lý thuyết | Cơ chế AI chính | Dự báo | Giả thuyết |
|---|---|---|---|
| EMH + nghịch lý Grossman–Stiglitz | Chi phí xử lý thông tin giảm; cạnh tranh tốc độ cao hơn | Giá chứa nhiều thông tin hơn; tự tương quan tiến gần 0 | H1 (+) |
| Vi cấu trúc thị trường | Tự động báo giá và cung cấp thanh khoản; ngược lại là lựa chọn bất lợi và rút thanh khoản khi căng thẳng | Thanh khoản tăng, biên độ giảm trong điều kiện bình thường (H2); biến động hai chiều theo trạng thái (H3) | H2 (+), H3 (±) |
| Hành vi + giới hạn arbitrage | Kỷ luật thuật toán và arbitrage rẻ hơn, đối lập phản ứng đồng loạt của mô hình tương tự | Sai lệch giá thu hẹp trong thời bình; khuếch đại biến động trong cú sốc | H1 (+), H3 (± theo trạng thái) |

Tiểu kết Mục 2.2: ba lý thuyết cùng chỉ ra rằng tác động của AI không đơn chiều. Chúng đi đến dự báo chung là hiệu quả và thanh khoản có xu hướng cải thiện trong điều kiện bình thường, còn biến động phụ thuộc trạng thái thị trường và mức đa dạng của mô hình. Chính vì vậy thiết kế thực nghiệm ở Chương 3 kiểm tra đồng thời ba chiều H1–H3, dùng tự tương quan làm proxy hiệu quả dạng yếu, Amihud làm proxy thanh khoản, và tách kiểm định độ vững theo năm sốc cho biến động.

### 2.3 Tổng quan các nghiên cứu thực nghiệm

Phần tổng quan này tổ chức 55 nghiên cứu đã kiểm chứng theo bảy nhóm chủ đề. Nguyên tắc trình bày nhất quán cho mọi nhóm là: nêu câu hỏi nhóm đặt ra, phương pháp và dữ liệu điển hình, điểm đồng thuận, điểm còn mâu thuẫn, rồi ý nghĩa trực tiếp cho biến và giả thuyết của đề tài. Chỉ những nghiên cứu đã kiểm chứng được abstract hoặc toàn văn mới được nêu kết quả cụ thể; với các nghiên cứu mới có metadata, bài chỉ mô tả câu hỏi và phạm vi mà không suy diễn kết quả.

**Nhóm A: Mô hình ngôn ngữ lớn, học máy và hiệu quả thị trường.** Câu hỏi trung tâm của nhóm là liệu công cụ AI có đọc được tin tức tài chính như nhà đầu tư chuyên nghiệp hay không, và nếu có, thị trường còn để lại lợi nhuận bất thường cho chiến lược dùng chúng hay không. Lopez-Lira và Tang (2023), nghiên cứu đã kiểm chứng toàn văn qua arXiv, cho thấy GPT-4 dự báo được phản ứng giá tức thời từ tiêu đề tin tức đăng sau mốc cắt kiến thức với tỷ lệ trúng khoảng 90% ở cấp ngày-danh mục cho phản ứng ban đầu không giao dịch được, điểm số của mô hình còn dự báo được đà giá tiếp theo, mạnh hơn ở cổ phiếu nhỏ và tin xấu; quan trọng nhất cho đề tài, lợi nhuận chiến lược suy giảm theo mức độ phổ biến của LLM, một dấu hiệu phù hợp với cải thiện hiệu quả giá khi công nghệ lan tỏa. Gu, Kelly và Xiu (2020) đặt câu hỏi định giá tài sản bằng học máy so với mô hình tuyến tính truyền thống trên dữ liệu đặc trưng quy mô lớn của thị trường Mỹ; nghiên cứu này là nền tảng phương pháp cho cả nhóm vì cho thấy bài toán dự báo lợi nhuận là bài toán học máy tổng quát chứ không phải thủ công từng biến. Các nghiên cứu trong nhóm cũng gồm Celik (2024) về liên kết giao dịch tần số cao, khám phá giá và EMH, Raffestin (2023) về mô hình thống nhất giao dịch tần số cao–hiệu quả giá, và Yao (2026) về ảnh hưởng của AI tới hiệu quả thị trường vốn. Điểm đồng thuận của nhóm là AI xử lý tin nhanh giúp giá phản ánh thông tin sớm hơn; điểm chưa thống nhất là lợi thế này tập trung ở cổ phiếu nhỏ, tin xấu và giai đoạn đầu lan tỏa, rồi bị cạnh tranh bào mòn. Ý nghĩa cho đề tài: H1 có cơ sở ở kênh xử lý tin, nhưng bằng chứng hiện có chủ yếu là thị trường Mỹ ở tần suất tin tức, không tự động suy ra cho tần suất ngày trên ETF chỉ số.

**Nhóm B: Giao dịch thuật toán, giao dịch tần số cao và chất lượng thị trường.** Nhóm này hỏi việc chuyển giao dịch sang thuật toán có làm thị trường tốt hơn cho người giao dịch thông thường hay không, đo bằng biên độ, thanh khoản và độ sâu sổ lệnh. Hendershott và Riordan (2012) đặt khung về giao dịch thuật toán và thị trường thanh khoản; Boehmer, Fong và Wu (2012) mở rộng sang bằng chứng quốc tế về chất lượng thị trường; Lyle và Naughton (2015) truy vấn cơ chế cụ thể vì sao giao dịch thuật toán có thể cải thiện chất lượng; Upson và Van Ness (2017) xét đồng thời nhiều thị trường, giao dịch thuật toán và thanh khoản trên Journal of Financial Markets; Wang, Ji và Chen (2026) xét riêng kênh quy định giao dịch thuật toán tới thanh khoản trên thị trường A-share Trung Quốc. Foucault, Pagano và Röll (2023) cùng Yadav (2018) cung cấp khung chương sách về vận hành và quản trị thị trường thuật toán, còn King và Rime (2011) xét thị trường ngoại hối. Đồng thuận của nhóm là tự động hoá báo giá và thực thi làm giảm chi phí giao dịch trong điều kiện bình thường; mâu thuẫn nằm ở phân phối lợi ích — thanh khoản tức thời tốt hơn không đồng nghĩa chi phí dài hạn cho nhà đầu tư tổ chức giảm, và tác động khác nhau rất lớn giữa thị trường có nhà làm thị trường được chỉ định và thị trường không có. Ý nghĩa cho đề tài: H2 về thanh khoản có nền tảng mạnh nhất trong số ba giả thuyết, nhưng bằng chứng gốc dùng dữ liệu sổ lệnh/báo giá nội ngày; khi chỉ có dữ liệu ngày, Amihud là proxy thay thế có thứ hạng, không phải thước đo biên độ trực tiếp.

**Nhóm C: Giao dịch tần số cao, khám phá giá và hiệu quả ở tần suất cao.** Nhóm này thu hẹp câu hỏi xuống cấp mili giây: HFT đóng góp vào việc giá khám phá thông tin hay chỉ khai thác độ trễ và tạo nhiễu? Zhang (2010), Brogaard, Hendershott và Riordan (2012, 2013), Benos và Sagade (2012), Cestonaro (2026) và Hendershott cùng Riordan (2012) đều xoay quanh vai trò của HFT trong khám phá giá trên mặt cắt cổ phiếu. Leone và Kwabi (2019), sau khi kiểm chứng abstract, xét HFT, khám phá giá và hiệu quả trên biến động tick của FTSE100 và báo cáo không có bước đi ngẫu nhiên khi thông tin được trích xuất ở thang mili giây–giây — một kết quả cần đọc cẩn thận: ở tần suất cực cao, cấu trúc vi mô và độ trễ đồng hồ tạo ra tương quan không thể suy ra cho lợi nhuận ngày. Đồng thuận của nhóm là HFT tham gia mạnh vào quá trình khám phá giá ngắn hạn; chưa thống nhất là đóng góp này là thông tin thật hay khai thác độ trễ, và hiệu quả đo ở tần suất nào. Ý nghĩa cho đề tài: nhóm này là cầu nối giữa H1 và H3 — nếu khám phá giá nhanh hơn ở tần suất cao thì tự tương quan ngày có thể giảm (ủng hộ H1 dạng yếu), nhưng biến động nội ngày và rủi ro rút thanh khoản có thể tăng (cảnh báo cho H3). Bài dùng dữ liệu ngày nên không kiểm trực tiếp được cơ chế nội ngày; đây là giới hạn được nêu rõ thay vì suy diễn vượt tần suất dữ liệu.

**Nhóm D: Biến động, sốc giá và tài chính học máy.** Câu hỏi của nhóm là AI và giao dịch thuật toán làm thị trường ổn định hơn hay giòn hơn trước cú sốc. Schwert (1998) là mốc nền tảng tiền-AI về biến động thị trường chứng khoán một thập kỷ sau vụ sụp đổ 1987, cung cấp chuẩn so sánh: biến động có cụm (clustering) và dai dẳng qua các chế độ. Coupez (2025) đặt câu hỏi trực tiếp về tác động của AI và giao dịch thuật toán tới hành vi, biến động và ổn định thị trường chứng khoán. Shi, Broussard và Booth (2019) mô hình hoá hành vi sốc giá bằng quá trình Hawkes đa biến, nhấn mạnh tính tự kích thích của lệnh trong các đợt căng thẳng. Harshitha Moulya, Helen Josephine và Jeevananda (2025) xét dự báo biến động và sụp đổ bằng học sâu; Saigal và AlShelahi (2019) đặt bài toán dự báo vụ sốc tiếp theo; Poitras (2012) tái cấu trúc vụ sốc chớp nhoáng ngày 6/5/2010 như một nghiên cứu trường hợp. Đồng thuận của nhóm là biến động có tính cụm theo chế độ và các đợt sốc có cấu trúc phản hồi tự kích thích; mâu thuẫn nằm ở vai trò của thuật toán: vừa là bộ giảm sốc nhờ arbitrage liên thị trường, vừa là kênh khuếch đại khi nhiều thuật toán cùng rút thanh khoản. Ý nghĩa cho đề tài: H3 không thể kiểm bằng một hệ số trung bình duy nhất một cách vô điều kiện; phải tách giai đoạn sốc (loại 2020, loại 2022) trong kiểm định độ vững, đúng như thiết kế ở Chương 3.

**Nhóm E: Robo-advisor và nhà đầu tư lẻ.** Nhóm này đổi góc nhìn từ sàn giao dịch sang người dùng cuối: tư vấn tự động bằng AI thay đổi hành vi và hiệu quả danh mục của nhà đầu tư nhỏ lẻ như thế nào. Tupe và Bankar (2026) xét hành vi và nhận thức theo thế hệ đối với robo-advisor fintech tại Ấn Độ; Yun (2026) phân tích thị trường robo-advisor Nhật Bản sau cải cách NISA và hàm ý cho Hàn Quốc; Franck và Linardatos (2019) xét rào cản thị trường và quyền truy cập giao diện ngân hàng của robo-advisor; Clarke (2020) đặt vấn đề tác động thị trường và nghĩa vụ uỷ thác đối với nhà đầu tư lẻ; Hasanudin (2025) và Rathod (2025) xét hiệu quả danh mục và tối ưu hoá thuật toán cho nhà đầu tư lẻ. Đồng thuận của nhóm là robo-advisor làm giảm chi phí tư vấn và kỷ luật hoá phân bổ cho nhóm lẻ; chưa thống nhất là hiệu quả đo bằng lợi nhuận danh mục thô hay lợi nhuận sau khi trừ phí và điều chỉnh rủi ro, và mức độ thiên lệch mới mà gợi ý thuật toán tạo ra. Ý nghĩa cho đề tài: nhóm này chủ yếu củng cố kênh nhu cầu trong H2 (nhiều nhà đầu tư nhỏ tham gia có kỷ luật hơn làm thanh khoản nền tốt hơn) và cung cấp bối cảnh Việt Nam qua tham chiếu châu Á, nhưng không trực tiếp kiểm định được bằng dữ liệu ETF Mỹ ở Chương 4.

**Nhóm F: Dự báo lợi nhuận, chú ý và hiệu quả ở thị trường mới nổi (nhóm nền tảng).** Nhóm này không nghiên cứu AI trực tiếp mà cung cấp đường cơ sở (baseline) để không ngộ nhận mọi thay đổi sau 2022 đều do AI. Hadzic, Weinbaum và Yehuda (2015) xét nội dung tin tức, phản ứng sai của nhà đầu tư và khả năng dự báo lợi nhuận; Guo và Savickas (2006) và Avramov (2001) thuộc dòng Fed/SSRN về dự báo lợi nhuận và bất định mô hình; Yates (2006) cùng Storms, Kapraun và Rudolf (2015) xét giả thuyết chú ý và liệu chú ý của nhà đầu tư lẻ có làm tăng hiệu quả hay không; Srivastava và Chopra (2024) cùng Murthi và Anastasia (2023) xét hành vi và thiên lệch ở thị trường mới nổi, trong đó bài sau đặt robo-advisor làm biến điều tiết; các bài nghiên cứu của Xu, Bai và Tong cung cấp thêm nền tảng về phân bổ vốn sai và dự báo lợi nhuận. Đồng thuận của nhóm là lợi nhuận có tính dự báo được ở một số chân trời nhưng rất nhạy với mô hình và giai đoạn — đúng cảnh báo bất định mô hình của Avramov (2001) — và chú ý thỏa mãn cả hai vai trò: giúp giá phản ánh tin nhanh hơn hoặc tạo đà giá nhất thời. Ý nghĩa cho đề tài: tự tương quan bậc một được dùng làm proxy H1 phải được hiểu như một thước đo hẹp, và mọi khác biệt pre/post đều có rủi ro bị gán sai nguyên nhân nếu bỏ qua các yếu tố chú ý và chu kỳ vĩ mô cùng thay đổi.

**Nhóm G: Ứng dụng AI trong tài chính, rủi ro mô hình và báo cáo chính sách.** Nhóm này mở rộng phạm vi từ giao dịch sang toàn bộ định chế: phát hiện gian lận, tuân thủ, dự báo tài chính và quản trị rủi ro mô hình. Rashidov (2026) đặt lợi ích hiệu quả cạnh rủi ro đạo đức của AI trong phát hiện gian lận dịch vụ tài chính số; Kuldasheva và Narziyev (2026) cùng Siby (2025) xét công cụ AI trong quyết định đầu tư; Amdouni (2025) và Zhao cùng Zhang (2021) xét dự báo thị trường và hiệu quả tuân thủ AI; Lim (2026) hỏi liệu AI có phát hiện được căng thẳng thị trường tài chính bằng học máy hay không; Cui (2025) đề xuất mô hình AI cho dự báo và giao dịch thuật toán. Báo cáo của Quỹ Tiền tệ Quốc tế (2024) về tiến bộ AI và hàm ý cho hoạt động thị trường vốn là nguồn chính sách có trọng số cao nhất của nhóm, vì tổng hợp cả lợi ích tốc độ xử lý lẫn rủi ro tập trung mô hình, rủi ro mạng và yêu cầu giám sát. Đồng thuận toàn nhóm là năng lực xử lý dữ liệu tạo lợi thế thật nhưng rủi ro mô hình (mô hình sai, dữ liệu trôi, tập trung nhà cung cấp) tăng theo cùng chiều; mâu thuẫn nằm ở mức độ giám sát tối ưu và tốc độ ban hành quy định. Ý nghĩa cho đề tài: đây là cầu nối trực tiếp tới hàm ý chính sách ở Chương 5, đặc biệt yêu cầu quản trị rủi ro mô hình và công khai mức dùng AI.

#### 2.3.2 Nghiên cứu tại Việt Nam

Bằng chứng trong nước hiện nằm chủ yếu ở hai lớp. Lớp thứ nhất là các nghiên cứu về hành vi nhà đầu tư lẻ, robo-advisor và thiên lệch trong khu vực (Murthi và Anastasia, 2023; các nghiên cứu nhóm E), cho thấy nhóm lẻ vẫn là lực lượng giao dịch chi phối và là đối tượng hưởng lợi rõ nhất từ kỷ luật thuật toán, nhưng cũng dễ bị cuốn theo tín hiệu đồng loạt. Lớp thứ hai là các bài nghiên cứu và nghiên cứu dự báo giá trong nước, tập trung vào dự báo chuỗi giá bằng học máy đơn lẻ thay vì kiểm định hiệu quả hay chất lượng thị trường bằng khung EMH/vi cấu trúc. Khoảng trống cụ thể vì vậy không phải là thiếu mô hình dự báo, mà là thiếu kiểm định ở cấp thị trường: chưa có nghiên cứu Việt Nam công khai kiểm tra tự tương quan, thanh khoản và biến động theo chế độ AI/LLM bằng dữ liệu ngày có thể tái lập tương tự thiết kế của bài. Hệ quả cho đề tài là hai mặt: tham chiếu Việt Nam chỉ nên dùng ở cấp bối cảnh và hàm ý, còn thực nghiệm định lượng dùng thị trường Mỹ (SPY/QQQ/DIA) nơi dữ liệu ngày công khai đầy đủ và tính thanh khoản so sánh được; mọi suy rộng sang Việt Nam phải qua điều kiện cấu trúc sàn và thành phần nhà đầu tư như đã nêu ở Mục 2.2.

### Tiểu kết Chương 2: khoảng trống nghiên cứu

Tổng hợp 55 nghiên cứu, bài xác định ba khoảng trống được dùng trực tiếp để thiết kế Chương 3. Khoảng trống thứ nhất là bối cảnh: bằng chứng thực nghiệm mạnh nhất về AI và hiệu quả nằm ở thị trường phát triển ở tần suất tin tức/nội ngày, trong khi kiểm định bằng dữ liệu ngày công khai trên ETF chỉ số — vốn là mặt bằng dữ liệu mà nhà nghiên cứu độc lập tiếp cận được — còn mỏng. Khoảng trống thứ hai là cấp độ phân rã và tần suất: nhiều nghiên cứu hoặc đo ở mili giây, hoặc đo ở cấp danh mục-tin tức, ít nghiên cứu đặt ba chiều hiệu quả dạng yếu, thanh khoản và biến động cạnh nhau trên cùng một mẫu ngày để tránh kết luận chọn lọc một chiều. Khoảng trống thứ ba là tổ hợp phương pháp: hiếm nghiên cứu kết hợp kiểm định đặc tính dữ liệu (dừng/phân phối), mô hình chế độ theo sự kiện lan tỏa LLM, và kiểm định độ vững tách năm sốc trong một quy trình tái lập bằng dữ liệu công khai. Ba khoảng trống này được lấp một phần bằng thiết kế ở Chương 3: sự kiện 30/11/2022 làm mốc chế độ, ba thước đo Y quan sát được ở tần suất ngày, và ba kịch bản độ vững tách thang đo lẫn năm sốc — đồng thời vẫn giữ nguyên giới hạn rằng proxy thời gian không đồng nhất với nguyên nhân AI.

## CHƯƠNG 3: PHƯƠNG PHÁP NGHIÊN CỨU

### 3.1 Dữ liệu và định nghĩa biến

#### 3.1.1 Nguồn dữ liệu và mẫu nghiên cứu

Nguồn dữ liệu là dữ liệu thị trường thật từ Yahoo Finance, tải bằng thư viện yfinance: giá điều chỉnh (Adj Close) và khối lượng giao dịch ngày của ba ETF chỉ số Mỹ SPY (theo dõi S&P 500), QQQ (Nasdaq-100) và DIA (Dow Jones), giai đoạn 02/01/2020–31/12/2024, tổng 3.774 quan sát tài sản-ngày (1.258 phiên mỗi ETF). Dữ liệu gốc bất biến gồm ba tệp từng ETF và tệp tổng hợp `market_real_yahoo.csv` trong thư mục dữ liệu thô; sổ nguồn ghi rõ URL, ngày lấy và điều kiện sử dụng. Mọi bảng và hình trong Chương 4 đều sinh bằng mã nguồn kèm theo từ tệp dữ liệu này.

**Lưu ý về đạo đức và giới hạn proxy:** Dữ liệu được thu từ nguồn công khai hợp lệ, tuân thủ điều khoản sử dụng. Biến hậu LLM là mốc thời gian theo sự kiện phát hành ChatGPT (30/11/2022), không đo trực tiếp mức độ mỗi nhà giao dịch dùng AI; do đó hệ số của biến này phản ánh khác biệt chế độ trước/sau, có thể bị nhiễu bởi các thay đổi vĩ mô khác trong giai đoạn (đặc biệt COVID-19 ở giai đoạn trước).

#### 3.1.2 Cách thức đo lường biến số

**Bảng 3.1: Định nghĩa biến (5 cột: Loại biến | Tên biến | Ký hiệu | Cách đo lường/Đơn vị | Nguồn dữ liệu)**

| Loại biến | Tên biến | Ký hiệu | Cách đo lường / Đơn vị | Nguồn dữ liệu |
|---|---|---|---|---|
| Độc lập | Hậu LLM (proxy chế độ AI) | post_llm | Biến giả =1 từ 30/11/2022 (phát hành ChatGPT), =0 trước đó | Ngày giao dịch (Yahoo Finance) |
| Phụ thuộc | Giá điều chỉnh | close | Adj Close (USD) | Yahoo Finance (SPY/QQQ/DIA) |
| Phụ thuộc | Lợi nhuận logarit | log_ret | ln(close_t / close_t−1) | Tính từ Adj Close |
| Phụ thuộc | Biến động lăn 20 ngày | realized_vol | Độ lệch chuẩn log_ret trong 20 ngày × √252 | Tính từ log_ret |
| Phụ thuộc | Bất thanh khoản Amihud | amihud | |log_ret| / Volume × 10^9 | Tính từ log_ret và Volume |
| Kiểm soát | Log khối lượng | log_volume | ln(Volume) | Yahoo Finance |

### 3.2 Mô hình nghiên cứu

Phương trình đặc tả tổng quát (OLS theo từng ETF):

Y_{i,t} = α + β₁·post_llm_t + β₂·log_volume_{i,t} + ε_{i,t}

Trong đó Y_{i,t} là biến động lăn (realized_vol) hoặc bất thanh khoản Amihud (amihud) của ETF i tại ngày t; post_llm là biến độc lập chính; log_volume là biến kiểm soát thanh khoản; ε_{i,t} là sai số. Mô hình ước lượng riêng theo từng ETF bằng OLS. Cơ sở lựa chọn biến kiểm soát: biến theo lý thuyết Chương 2 (EMH, cấu trúc thị trường, hành vi tài chính) và các biến chuẩn trong tài liệu định giá tài sản. Mô hình được ước lượng bằng OLS với sai số khử clustering theo tài sản và thời gian.

### 3.3 Phương pháp nghiên cứu

Mỗi phương pháp trình theo cấu trúc 3 phần: (a) mục tiêu & ưu điểm → (b) thiết lập/công thức/kiểm định/kỹ thuật ước lượng → (c) ý nghĩa kinh tế.

Phương pháp 1: Kiểm định đặc tính dữ liệu (mô tả + tính dừng + phân phối).
(a) Mục tiêu: mô tả dữ liệu và kiểm tra điều kiện tiên nghiệm trước khi ước lượng. Ưu điểm: phát hiện outlier, phân phối không chuẩn, tính không dừng. (b) Thiết lập: thống kê mô tả (Mean/Std/Min/Max/Skewness/Kurtosis — Bảng 4.1); kiểm định tính dừng ADF và PP; kiểm định phân phối chuẩn Jarque–Bera (Bảng 4.2). (c) Ý nghĩa kinh tế: đảm bảo các biến đi vào mô hình thỏa mãn giả định hồi quy, tránh hồi quy sai thuyết.

Phương pháp 2: Mô hình định lượng chính (hồi quy OLS).
(a) Mục tiêu: kiểm tra H1, H2, H3 — mối liên hệ giữa AI_idx với hiệu quả, năng động/spread, biến động. Ưu điểm: định lượng mức độ tác động, kiểm soát biến khác. (b) Thiết lập: ước lượng phương trình Chương 3.2 bằng OLS; báo cáo hệ số β₁, t-stat, p-value, R². (c) Ý nghĩa kinh tế: nếu β₁ có ý nghĩa thống kê và chiều hướng theo dự báo, chấp nhận tương ứng giả thuyết.

Phương pháp 3: Kiểm định bền vững (ít nhất hai kịch bản độc lập).
(a) Mục tiêu: đảm bảo kết quả không phụ thuộc vào lựa chọn biến/thang đo/khung thời gian. Ưu điểm: tăng độ tin cậy. (b) Thiết lập: kịch bản 1 — thay thang đo biến động từ cửa sổ 20 ngày sang 10 ngày; kịch bản 2 và 3 — loại bỏ năm 2020 (giai đoạn COVID-19) hoặc năm 2022 khỏi mẫu. (c) Ý nghĩa kinh tế: nếu kết quả giữ nguyên chiều hướng và ý nghĩa thống kê, kết quả được coi là bền vững.

## CHƯƠNG 4: KẾT QUẢ NGHIÊN CỨU VÀ THẢO LUẬN

### 4.1 Kiểm định đặc tính dữ liệu

#### 4.1.1 Thống kê mô tả

Bảng 4.1 thống kê mô tả gộp ba ETF (dữ liệu thật Yahoo Finance, 2020–2024; 3.771 quan sát sau khi tính lợi nhuận, 3.714 quan sát cho biến động lăn):

| Biến | n | Mean | Std | Min | Max | Skewness | Kurtosis (dư) |
|---|---|---|---|---|---|---|---|
| close (USD) | 3.771 | 350,409 | 80,140 | 162,525 | 592,169 | 0,551 | 0,203 |
| Volume | 3.771 | 45.135.800 | 41.905.170 | 1.245.100 | 392.220.700 | 1,795 | 7,540 |
| log_ret | 3.771 | 0,00054 | 0,01426 | −0,13652 | 0,10453 | −0,745 | 11,650 |
| realized_vol | 3.714 | 0,19018 | 0,12647 | 0,05413 | 1,04806 | 3,463 | 16,507 |
| log_volume | 3.771 | 16,961 | 1,378 | 14,035 | 19,787 | −0,542 | −1,235 |
| amihud | 3.771 | 0,73510 | 1,21490 | 0,00000 | 11,00353 | 2,806 | 9,879 |
| post_llm | 3.771 | 0,417 | 0,493 | 0 | 1 | 0,337 | −1,887 |

*Chú: Độ nhọn là độ nhọn dư (excess kurtosis). Lợi nhuận và biến động có đuôi rất dày, đúng đặc tính dữ liệu tài chính thật.*

#### 4.1.2 Kiểm định tính dừng và đặc tính phân phối

Bảng 4.2 kiểm định ADF, Phillips–Perron (PP) và Jarque–Bera (JB) theo từng ETF:

| ETF | Biến | ADF (thống kê; p) | PP (thống kê; p) | Jarque–Bera (thống kê; p) |
|---|---|---|---|---|
| DIA | log_ret | −10,758; <0,001 | −41,985; <0,001 | 24.269,1; <0,001 |
| DIA | realized_vol | −3,023; 0,033 | −3,966; 0,002 | 34.599,8; <0,001 |
| QQQ | log_ret | −10,981; <0,001 | −40,686; <0,001 | 1.980,8; <0,001 |
| QQQ | realized_vol | −3,155; 0,023 | −3,991; 0,001 | 9.338,8; <0,001 |
| SPY | log_ret | −10,635; <0,001 | −41,081; <0,001 | 8.084,5; <0,001 |
| SPY | realized_vol | −3,096; 0,027 | −3,947; 0,002 | 20.974,5; <0,001 |

*Chú: Cả log_ret và realized_vol đều dừng theo ADF và PP ở mức 5% ở cả ba ETF. Phân phối chuẩn bị bác bỏ mạnh (JB), phù hợp đuôi dày ở Bảng 4.1.*

### 4.2 Kết quả mô hình định lượng 1

Bảng 4.3 kết quả OLS theo từng ETF: realized_vol ~ post_llm + log_volume và amihud ~ post_llm + log_volume:

| ETF | Biến phụ thuộc | n | Hệ số post_llm | p-value | Hệ số log_volume | R² |
|---|---|---|---|---|---|---|
| DIA | realized_vol | 1.238 | −0,0655 | <0,001 | 0,1059 | 0,230 |
| QQQ | realized_vol | 1.238 | −0,0715 | <0,001 | 0,1107 | 0,265 |
| SPY | realized_vol | 1.238 | −0,0532 | <0,001 | 0,1366 | 0,330 |
| DIA | amihud | 1.257 | −0,4676 | <0,001 | 0,2109 | 0,029 |
| QQQ | amihud | 1.257 | −0,0480 | <0,001 | 0,0253 | 0,025 |
| SPY | amihud | 1.257 | −0,0126 | 0,004 | 0,0299 | 0,040 |

*Chú: post_llm = 1 từ 30/11/2022. Hệ số âm ở mô hình biến động nghĩa là biến động thấp hơn có ý nghĩa sau mốc hậu LLM khi kiểm soát log khối lượng. Hệ số âm ở mô hình Amihud nghĩa là bất thanh khoản giảm (thanh khoản cải thiện).*

Hình 4.1 cho thấy đường giá chuẩn hoá của ba ETF với mốc 30/11/2022. Hình 4.2 mô tả quan hệ log khối lượng–biến động của SPY. Hình 4.3 so sánh hệ số post_llm của mô hình biến động giữa ba ETF.

Bảng 4.4 tự tương quan bậc một của log_ret theo chế độ (proxy hiệu quả dạng yếu):

| ETF | Tự tương quan pre (n=733) | Tự tương quan post (n=524) | Độ lệch chuẩn log_ret pre | Độ lệch chuẩn post |
|---|---|---|---|---|
| DIA | −0,216 | 0,058 | 0,01598 | 0,00733 |
| QQQ | −0,187 | 0,037 | 0,01882 | 0,01161 |
| SPY | −0,194 | 0,044 | 0,01590 | 0,00835 |

*Chú: Độ lớn tự tương quan tiến gần về 0 sau mốc hậu LLM, nhưng độ lệch chuẩn cũng giảm mạnh một phần vì giai đoạn pre chứa cú sốc COVID-19 năm 2020.*

### 4.3 Kết quả mô hình định lượng 2 / phân tích mở rộng

Phân tích mở rộng theo ETF cho thấy hệ số post_llm ở mô hình biến động âm ở cả ba ETF nhưng mức độ khác nhau (QQQ −0,071 mạnh nhất, SPY −0,053 yếu nhất), trong khi ở mô hình Amihud mức giảm khác biệt lớn theo quy mô khối lượng của từng ETF. Tự tương quan theo chế độ (Bảng 4.4) cho phép đối chiếu thêm chiều hiệu quả dạng yếu.

### 4.4 Kết quả mô hình kiểm định bổ trợ

Kiểm định bổ trợ gồm tự tương quan bậc một theo chế độ ở Bảng 4.4, dùng làm proxy thô cho hiệu quả dạng yếu. Bài không kiểm trực tiếp được biên độ mua bán vì dữ liệu ngày công khai không chứa báo giá mua–bán; thành phần spread của H2 do đó không được kiểm định trong thực nghiệm này.

### 4.5 Kiểm định tính bền vững (Robustness Check)

Bảng 4.5 độ vững cho SPY (mô hình biến động):

| Kịch bản | Thay đổi | n | Hệ số post_llm | p-value | R² |
|---|---|---|---|---|---|
| K1 cơ sở | realized_vol 20 ngày ~ post_llm + log_volume | 1.238 | −0,0532 | <0,001 | 0,330 |
| K2 thay thang đo | realized_vol 10 ngày thay cho 20 ngày | 1.248 | −0,0447 | <0,001 | 0,380 |
| K3 loại 2020 | Loại năm COVID-19 (2020) | 1.005 | −0,0407 | <0,001 | 0,243 |
| K4 loại 2022 | Loại năm 2022 | 987 | −0,0473 | <0,001 | 0,329 |

*Chú: Hệ số giữ nguyên chiều âm và ý nghĩa ở cả bốn kịch bản.*

### 4.6 Thảo luận kết quả nghiên cứu

- Về H1 (hiệu quả dạng yếu): tự tương quan bậc một tiến gần về 0 sau mốc hậu LLM ở cả ba ETF (SPY −0,194 → 0,044), gợi ý lợi nhuận khó dự báo tuyến tính hơn; tuy nhiên đây là proxy thô và giai đoạn pre chứa COVID-19 nên không thể khẳng định nhân quả.
- Về H2 (thanh khoản): chỉ số Amihud giảm có ý nghĩa sau mốc ở cả ba ETF (DIA −0,468; QQQ −0,048; SPY −0,013), hàm ý thanh khoản cải thiện; thành phần biên độ mua bán không kiểm được bằng dữ liệu ngày.
- Về H3 (biến động): biến động lăn thấp hơn có ý nghĩa sau mốc ở cả ba ETF và bền vững ở Bảng 4.5, ngược với dự báo chiều tăng biến động do phản hồi đồng bộ. Tuy vậy, chế độ pre chứa COVID-19 và giai đoạn thắt chặt tiền tệ 2022; khi loại riêng 2020 hoặc 2022 hệ số vẫn âm nên khác biệt chế độ không chỉ do một năm sốc, nhưng vẫn không loại trừ các yếu tố vĩ mô khác cùng thay đổi sau 2022.

**Tóm tắt Chương 4:** Trên dữ liệu thật của ba ETF Mỹ 2020–2024, giai đoạn sau 30/11/2022 đi kèm biến động thấp hơn, bất thanh khoản thấp hơn và tự tương quan lợi nhuận gần 0 hơn, với kết quả bền vững trước các thay đổi thang đo và mẫu. Đây là tương quan theo chế độ thời gian, không phải bằng chứng nhân quả rằng AI gây ra các thay đổi này.

![Hình 4.1 Chỉ số giá chuẩn hóa SPY/QQQ/DIA](image/ai-market-eff/fig-4-1-price-path.png)
*Hình 4.1: Chỉ số giá điều chỉnh chuẩn hoá (2020=100) của SPY, QQQ và DIA, mốc đứt nét là 30/11/2022 (dữ liệu thật Yahoo Finance, 2020–2024).*

![Hình 4.2 Log khối lượng vs biến động (SPY)](image/ai-market-eff/fig-4-2-ai-vol-scatter.png)
*Hình 4.2: Quan hệ giữa log khối lượng giao dịch và biến động lăn 20 ngày của SPY (dữ liệu thật Yahoo Finance).*

![Hình 4.3 Hệ số post_llm theo ETF](image/ai-market-eff/fig-4-3-ai-coef-by-asset.png)
*Hình 4.3: Hệ số của biến giả hậu LLM trong mô hình biến động theo từng ETF; màu đỏ là có ý nghĩa ở mức 5% (dữ liệu thật Yahoo Finance).*

## CHƯƠNG 5: KẾT LUẬN VÀ HÀM Ý CHÍNH SÁCH

### 5.1 Kết luận nghiên cứu và trả lời các giả thuyết

- H1 (hiệu quả dạng yếu): Tự tương quan bậc một tiến gần về 0 sau mốc hậu LLM (Bảng 4.4) → **hỗ trợ yếu** cho chiều hiệu quả cải thiện, với lưu ý mạnh về nhiễu COVID-19 ở giai đoạn pre.
- H2 (thanh khoản): Amihud giảm có ý nghĩa ở cả ba ETF (Bảng 4.3) → **hỗ trợ** chiều thanh khoản cải thiện; thành phần biên độ mua bán **chưa kiểm định được**.
- H3 (biến động): Biến động lăn giảm có ý nghĩa sau mốc ở cả ba ETF và bền vững (Bảng 4.3, 4.5) → **hỗ trợ chiều giảm biến động** trong mẫu này, trái với chiều tăng biến động dự báo từ cơ chế herding; vẫn không khẳng định được nhân quả do post_llm là proxy theo thời gian.

### 5.2 Hàm ý chính sách và quản trị

Mọi hàm ý dưới đây gắn với kết quả/bảng/hình/giả thuyết cụ thể ở Chương 4 và Chương 5.1, với điều kiện áp dụng và rủi ro. Vì post_llm là proxy theo thời gian, hàm ý dưới đây mang tính định hướng dựa trên tương quan chế độ, không phải khuyến nghị nhân quả.

#### 5.2.1 Đối với cơ quan quản lý và hoạch định chính sách

Gắn với kết quả H3 (biến động) và Hình 4.3 (hệ số AI_idx không nhất quán theo tài sản), Bảng 4.4 (kiểm định bền vững phụ thuộc định nghĩa biến):
1. **Rà soát và cập nhật quy định về giao dịch thuật toán/HFT:** Thiết lập thời gian tối thiểu giữa các lệnh, giới hạn tỷ lệ lệnh hủy, và circuit breaker cho các đợt biến động bất thường liên quan đến phản hồi đồng bộ của mô hình AI. Điều kiện áp dụng: cần dữ liệu thanh khoản và sổ lệnh chi tiết từ sàn. Rủi ro: quy định quá chặt có thể làm giảm năng động và gây khó khăn cho nhà đầu tư lẻ.
2. **Yêu cầu công khai mức độ áp dụng AI và quản lý rủi ro mô hình (model risk management):** Các định chế tài chính phải công khai mức độ sử dụng AI trong giao dịch và kiểm tra duyệt mô hình trước khi đưa vào thực tế. Điều kiện áp dụng: cơ quan quản lý có thể tiếp cận dữ liệu mô hình. Rủi ro: chi phí tuân thủ cao cho các định chế nhỏ.

#### 5.2.2 Đối với các định chế tài chính

Gắn với kết quả H3 và Hình 4.1 (chỉ số giá với mốc hậu LLM), Bảng 4.3 (hệ số post_llm khác nhau theo ETF):
1. **Cải thiện cấu trúc sổ lệnh hạn chế (LOB) và cung cấp dữ liệu giao dịch minh bạch:** Giúp giảm chênh lệch mua bán và cải thiện năng động, phù hợp H2. Điều kiện áp dụng: sàn giao dịch có khả năng kỹ thuật. Rủi ro: chi phí nâng cấp hệ thống.
2. **Áp dụng quản lý rủi ro mô hình AI, kiểm tra duyệt mô hình trước khi đưa vào thực tế:** Gắn với kết quả kiểm định bền vững ở Bảng 4.5 (kết quả giữ nguyên chiều khi thay thang đo và loại năm sốc). Điều kiện áp dụng: định chế có đội ngũ quản lý rủi ro. Rủi ro: tiết lộ chiến thuật giao dịch nếu công khai quá nhiều thông tin mô hình.
3. **Hợp tác giữa các sàn quốc tế trong chia sẻ thông tin về giao dịch thuật toán xuyên biên giới:** Gắn với phạm vi quốc tế ở Chương 1.7. Điều kiện áp dụng: sự hợp tác pháp lý giữa các quốc gia. Rủi ro: rủi ro bảo mật và chủ quyền dữ liệu.

#### 5.2.3 Đối với nhà đầu tư

Gắn với kết quả H3 (biến động giảm sau mốc) và Hình 4.2 (log khối lượng vs biến động), Bảng 4.3:
1. **Hiểu rõ giới hạn của robo-advisor và tín hiệu giao dịch AI:** Không đảm bảo lợi nhuận, có thể bám theo nhau (herding). Điều kiện áp dụng: nhà đầu tư cần được trang bị kiến thức tài chính. Rủi ro: rủi ro mô hình AI bị lỗi hoặc dựa trên dữ liệu quá khứ không đại diện cho tương lai.
2. **Đa dạng hóa danh mục và không phụ thuộc hoàn toàn vào một mô hình AI duy nhất:** Gắn với kết quả H3 phụ thuộc tài sản. Điều kiện áp dụng: nhà đầu tư có vốn đủ để đa dạng hóa. Rủi ro: chi phí giao dịch tăng khi đa dạng hóa quá nhiều.
3. **Theo dõi biến động và biên độ mua bán trước khi giao dịch, đặc biệt trong các đợt tin tức lớn:** Gắn với Hình 4.1 và Hình 4.2. Điều kiện áp dụng: truy cập dữ liệu thị trường real-time. Rủi ro: rủi ro thanh khoản giảm đột ngột trong các đợt sốc giá.

### 5.3 Hạn chế của nghiên cứu và hướng phát triển

Hạn chế:
1. **Proxy hậu LLM theo thời gian:** Biến post_llm chỉ đánh dấu mốc 30/11/2022 chứ không đo mức ứng dụng AI thực tế; các yếu tố vĩ mô khác sau 2022 có thể gây nhiễu. Do đó, không khẳng định kết quả thực nghiệm về tác động của AI đến thị trường tài chính.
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
Phụ lục 4: Script thu thập và phân tích dữ liệu thật Yahoo Finance (tai lieu kem theo tai lieu kem theo — dùng để tái lập toàn bộ kết quả ở Chương 4.