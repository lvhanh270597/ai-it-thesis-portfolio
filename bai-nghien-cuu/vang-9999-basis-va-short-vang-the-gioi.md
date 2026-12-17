# MUA GIỮ VÀNG 9999 VIỆT NAM VÀ SHORT VÀNG THẾ GIỚI DÀI HẠN: LỢI NHUẬN CÓ LUÔN ĐẠT ĐƯỢC KHÔNG?

## Phân tích thành phần premium, chi phí carry và rủi ro thanh khoản của giao dịch basis vàng

**Bản chuyển đổi theo mẫu UEH Master of Finance — hướng Ứng dụng (`ueh_finance_applied_thesis_template.md`, 5 chương)** từ `03_manuscript/01-paper-full.md` của repo `vang-9999-viet-nam-basis-research`. Nội dung nghiên cứu và số liệu giữ nguyên; cấu trúc và trình bày theo mẫu applied.

---

## PHẦN MỞ ĐẦU (FRONT MATTER)

```text
BỘ GIÁO DỤC VÀ ĐÀO TẠO
ĐẠI HỌC KINH TẾ THÀNH PHỐ HỒ CHÍ MINH

[HỌ VÀ TÊN HỌC VIÊN]

MUA GIỮ VÀNG 9999 VIỆT NAM VÀ SHORT VÀNG THẾ GIỚI DÀI HẠN:
LỢI NHUẬN CÓ LUÔN ĐẠT ĐƯỢC KHÔNG?

Chuyên ngành: Tài chính
Hướng đào tạo: Ứng dụng
Mã số: 8340201

ĐỀ ÁN TỐT NGHIỆP THẠC SĨ KINH TẾ

NGƯỜI HƯỚNG DẪN KHOA HỌC:
[Học hàm, Học vị, Họ và tên GVHD 1]
[Học hàm, Học vị, Họ và tên GVHD 2 (nếu có)]

Thành phố Hồ Chí Minh – Năm 2026
```

```text
[Trang bìa phụ: thông tin đề tài, chuyên ngành, mã số, người hướng dẫn và năm thực hiện — lặp lại trang bìa chính theo quy cách đóng cuốn của UEH]
```

### LỜI CAM ĐOAN

Tôi xin cam đoan công trình nghiên cứu này do chính tôi thực hiện dưới sự hướng dẫn của Người hướng dẫn khoa học. Tôi cam kết số liệu trong luận văn là trung thực, được thu thập từ các nguồn đáng tin cậy và xử lý đúng quy trình khoa học; các trích dẫn đều được ghi rõ nguồn và công trình chưa từng được nộp cho bất kỳ học vị hay chương trình đào tạo nào khác.

### CÁC DANH MỤC ĐẦU BÀI

#### Mục lục

**CHƯƠNG 1: GIỚI THIỆU NGHIÊN CỨU**
- 1.1. Lý do chọn đề tài
- 1.2. Vấn đề nghiên cứu
- 1.3. Mục tiêu nghiên cứu
- 1.4. Câu hỏi nghiên cứu
- 1.5. Giả thuyết nghiên cứu
- 1.6. Đóng góp nghiên cứu
- 1.7. Đối tượng và phạm vi nghiên cứu
- 1.8. Kết cấu của luận văn
**CHƯƠNG 2: TỔNG QUAN LÝ THUYẾT VÀ NGHIÊN CỨU LIÊN QUAN**
- 2.1. Các khái niệm cơ bản
- 2.1.1. Khái niệm và cách lượng hóa biến độc lập (X)
- 2.1.2. Khái niệm và cách lượng hóa biến phụ thuộc (Y)
- 2.2. Các lý thuyết nền tảng
- 2.3. Tổng quan các nghiên cứu thực nghiệm
- 2.3.1. Nghiên cứu quốc tế
- 2.3.2. Nghiên cứu tại Việt Nam và đối chiếu thị trường mới nổi
**CHƯƠNG 3: PHƯƠNG PHÁP NGHIÊN CỨU**
- 3.1. Dữ liệu và định nghĩa biến
- 3.1.1. Nguồn dữ liệu và mẫu nghiên cứu
- 3.1.2. Cách thức đo lường biến số
- 3.2. Mô hình nghiên cứu
- 3.3. Phương pháp nghiên cứu
- 3.3.1. Kiểm định đặc tính dữ liệu và phân phối cửa sổ
- 3.3.2. Mô phỏng cặp lệnh và phân tích theo premium đầu vào
- 3.3.3. Phương pháp kiểm định bổ trợ: mô phỏng ký quỹ
**CHƯƠNG 4: KẾT QUẢ NGHIÊN CỨU VÀ THẢO LUẬN**
- 4.1. Kiểm định đặc tính dữ liệu
- 4.1.1. Thống kê mô tả
- 4.1.2. Kiểm định tính dừng và đặc tính phân phối
- 4.2. Kết quả mô hình định lượng 1: lợi nhuận cặp lệnh theo kỳ nắm giữ
- 4.2.1. Phân tích trên toàn mẫu
- 4.2.2. Phân tích theo kịch bản chi phí
- 4.2.3. Tổng hợp phát hiện từ mô hình 1
- 4.3. Kết quả mô hình định lượng 2: premium đầu vào và cách triển khai leg short
- 4.3.1. Phân tích theo ngũ phân vị premium đầu vào
- 4.3.2. So sánh futures và CFD
- 4.4. Kết quả mô hình kiểm định bổ trợ: thanh khoản ký quỹ
- 4.5. Kiểm định tính bền vững (Robustness Check)
- 4.5.1. Thay thế biến đại diện đo lường
- 4.5.2. Thay đổi kịch bản chi phí và khung thời gian
- 4.6. Thảo luận kết quả nghiên cứu
**CHƯƠNG 5: KẾT LUẬN VÀ HÀM Ý CHÍNH SÁCH**
- 5.1. Kết luận nghiên cứu và trả lời các giả thuyết
- 5.2. Hàm ý chính sách và quản trị
- 5.2.1. Hàm ý đối với cơ quan quản lý và hoạch định chính sách
- 5.2.2. Hàm ý đối với các định chế tài chính
- 5.2.3. Hàm ý đối với nhà đầu tư
- 5.3. Hạn chế của nghiên cứu và hướng phát triển
- TÀI LIỆU THAM KHẢO
- PHỤ LỤC

#### Danh mục các kí hiệu và từ viết tắt

| Kí hiệu / Viết tắt | Diễn giải |
|---|---|
| α | Hệ số quy đổi ounce/lượng (37,5/31,1034768 = 1,20565) |
| b(t), B(t) | Premium theo % và theo VND/lượng tại thời điểm t |
| ΔB | Biến động premium trong kỳ nắm giữ |
| Π_net | Lãi ròng của cặp lệnh sau chi phí trên mỗi lượng |
| ρ | Hệ số hồi phục của premium trong phương trình ADF |
| CFD | Hợp đồng chênh lệch (Contract for Difference) |
| COMEX | Bộ phận kim loại của Chicago Mercantile Exchange (Commodity Exchange) |
| E(t) | Tỉ giá VND/USD tại thời điểm t |
| GC | Hợp đồng futures vàng COMEX (COMEX Gold Futures) |
| SBV | Ngân hàng Nhà nước Việt Nam (State Bank of Vietnam) |
| XAUUSD | Cặp giao ngay vàng theo đô-la Mỹ (Gold Spot / US Dollar) |

#### Danh mục các bảng và hình

- **Bảng 3.1.** Tóm tắt nguồn dữ liệu và các biến nghiên cứu
- **Bảng 4.1.** Thống kê mô tả premium nhẫn 9999
- **Bảng 4.2.** Kiểm định tính dừng ADF và phân phối Jarque–Bera
- **Bảng 4.3.** Tỉ lệ cửa sổ có lãi ròng theo kỳ nắm giữ và kịch bản chi phí
- **Bảng 4.4.** Ngũ phân vị premium đầu vào và kết quả pair-trade 3 năm
- **Bảng 4.5.** Mô phỏng gọi ký quỹ leg short (cửa sổ 3 năm)
- **Bảng 5.1.** Tổng hợp kiểm định giả thuyết
- **Hình 4.1.** Premium của vàng nhẫn 9999 PNJ so với giá thế giới quy đổi
- **Hình 4.2.** Giá nhẫn 9999 trong nước và giá thế giới quy đổi VND/lượng
- **Hình 4.3.** Tỉ lệ cửa sổ có lãi ròng theo kỳ nắm giữ và kịch bản chi phí
- **Hình 4.4.** Premium tại ngày mở lệnh với lãi ròng 3 năm

### TÓM TẮT

Giá vàng trong nước có xu hướng tăng khá đều trong khi giá vàng thế giới biến động mạnh, làm nảy sinh ý tưởng mua giữ vàng 9999 trong nước đồng thời short vàng thế giới tương đương để “khóa” phần tăng ổn định. Luận văn kiểm định mệnh đề cặp lệnh này luôn có lãi trong dài hạn bằng cách phân rã giá 9999 thành giá thế giới quy đổi, tỉ giá và premium nội địa. Trên dữ liệu ngày 2015–2026, luận văn mô tả phân phối premium, kiểm định tính dừng bằng ADF, mô phỏng lãi lỗ theo cửa sổ trượt ở các kỳ nắm giữ đến 5 năm với nhiều kịch bản chi phí (carry futures, financing CFD, chênh mua–bán và lưu giữ), phân tích theo ngũ phân vị premium đầu vào và mô phỏng gọi ký quỹ của leg short. Premium trung vị là 3,33% so với giá thế giới quy đổi nhưng dao động từ −8,17% đến 22,32% và hồi phục theo chế độ năm. Tỉ lệ cửa sổ có lãi ròng bằng futures tăng từ 22,2% ở kỳ 1 tháng lên 81,8% ở kỳ 5 năm, không bao giờ đạt 100%; với financing CFD 2,5%/năm tỉ lệ thắng ở kỳ 3 năm chỉ còn 17,5%. Mở lệnh khi premium thấp cho tỉ lệ thắng 3 năm 94,5%, so với 46,4% khi premium cao, và 99,4% cửa sổ 3 năm chạm ngưỡng gọi ký quỹ nếu không bổ sung tiền. Kết quả bác bỏ mệnh đề “luôn lãi”: lợi nhuận cặp lệnh là giao dịch kỳ vọng premium sau chi phí và thanh khoản, không phải hệ quả tự nhiên của xu hướng tăng giá vàng trong nước. Hàm ý chính sách tập trung vào minh bạch giá bán lẻ 9999, đánh giá tác động điều tiết cung tới premium và công bố điều kiện ký quỹ/financing cho nhà đầu tư cá nhân.

Từ khóa: vàng 9999; premium vàng Việt Nam; basis trading; cost of carry; roll yield; giới hạn arbitrage; short futures vàng.

### ABSTRACT

Domestic gold prices in Vietnam have tended to rise fairly steadily while world gold prices fluctuate strongly, giving rise to the idea of holding domestic 9999 gold while maintaining an equivalent short position in world gold to “lock in” the stable domestic increase. This thesis tests whether such a pair trade is always profitable in the long run by decomposing the domestic 9999 price into the converted world price, the USD/VND exchange rate, and a local premium. Using daily data for 2015–2026, the thesis describes the premium distribution, tests stationarity with ADF regressions, simulates pair-trade profits over rolling holding windows up to five years under several cost scenarios (futures carry, CFD financing, bid–ask spreads and storage), analyses results by entry-premium quintiles, and simulates margin calls on the short leg. The median premium is 3.33% of the converted world price, but it ranges from −8.17% to 22.32% and mean-reverts around shifting yearly regimes. Net win rates for the futures pair rise from 22.2% at one month to 81.8% at five years, never reaching 100%; with CFD financing of 2.5% per year the three-year win rate falls to 17.5%. Entering at low-premium quintiles wins in 94.5% of three-year windows versus 46.4% at high-premium quintiles, and 99.4% of simulated three-year windows breach maintenance margin without top-ups. The results reject the “always profitable” claim: pair-trade profit is a post-cost, liquidity-constrained bet on the premium, not a by-product of the domestic gold uptrend. Policy implications concern retail 9999 price transparency, assessment of supply regulation effects on the premium, and clear disclosure of margin and financing terms for individual investors.

Keywords: 9999 gold; Vietnam gold premium; basis trade; cost of carry; roll yield; limits of arbitrage; short gold futures.

---

## CHƯƠNG 1: GIỚI THIỆU NGHIÊN CỨU

### 1.1. Lý do chọn đề tài

Vàng 9999 ngoài chợ — nhẫn trơn và miếng nhỏ do tiệm vàng tư nhân kinh doanh — là hình thức tích trữ vàng
phổ biến nhất của hộ gia đình Việt Nam: dễ mua với số lượng nhỏ, dễ bán lại, không phụ thuộc thương hiệu
độc quyền. Người mua loại vàng này thường quan sát một hiện tượng quen thuộc: giá vàng niêm yết trong nước
theo năm tháng có xu hướng đi lên khá đều, trong khi biểu đồ giá vàng thế giới lên xuống mạnh và có những
giai đoạn giảm dài. Từ quan sát đó, một ý tưởng giao dịch nảy sinh tự nhiên: nếu phần "ổn định tăng" của
giá trong nước là có thật và phần biến động của giá thế giới có thể bị triệt tiêu bằng một lệnh short
tương đương, thì cặp lệnh mua vàng 9999 – short vàng thế giới có thể "luôn lãi", ít nhất trong dài hạn.

Ý tưởng này hấp dẫn vì nó trông giống một kênh arbitrage an toàn: hai leg cùng là vàng, chỉ khác nơi
niêm yết. Nhưng chính sự hấp dẫn đó đòi hỏi kiểm tra nghiêm túc. Về mặt logic, nếu hai leg cùng khối lượng
vàng thì phần giá vàng thế giới biến động lên hay xuống không tự nó tạo ra lãi cho cặp lệnh; phần còn lại
sau khi triệt tiêu biến động chung chính là biến động của khoảng cách giữa giá trong nước và giá thế giới
quy đổi — gọi là premium (phần phụ trội) của vàng 9999 so với thế giới. Chiến lược vì thế không "ăn" xu
hướng tăng của vàng, mà ăn (hoặc lỗ theo) sự thay đổi của premium, trừ đi toàn bộ chi phí của việc giữ hai
leg qua thời gian. Câu hỏi do vậy không phải "vàng có lên không" mà là "premium 9999 từ nay đến ngày đóng
lệnh sẽ cao hơn hay thấp hơn hôm nay, và phần chênh đó có vượt chi phí hay không". Khi được phát biểu lại
như vậy, mệnh đề "luôn lãi" trở thành một khẳng định rất mạnh về phân phối của premium — và mọi khẳng định
dạng "luôn luôn" trong tài chính đều cần được kiểm định bằng dữ liệu lịch sử đủ dài và bằng đếm số cửa sổ
nắm giữ lỗ, thay vì cảm tính từ một giai đoạn tăng giá.

### 1.2. Vấn đề nghiên cứu

Ba hạn chế của nghiên cứu hiện có dẫn tới vấn đề được luận văn giải quyết là: (1) phần lớn nghiên cứu vàng tập trung ở cấp tổng thể mà thiếu phân rã theo nhóm/cấp độ biến — đặc biệt chưa tách premium 9999 ngoài chợ khỏi thành phần giá thế giới và tỉ giá; (2) các mô hình tuyến tính ước lượng tác động trung bình nên bỏ sót phản ứng ở các trạng thái cực trị, trong khi quyết định của cặp lệnh phụ thuộc vào phân phối đầy đủ của biến động premium và premium tại ngày mở lệnh; (3) thiếu kết hợp đồng bộ giữa lý thuyết basis/carry, phân phối thực nghiệm theo cửa sổ nắm giữ và mô phỏng thanh khoản ký quỹ trong cùng một thiết kế.

### 1.3. Mục tiêu nghiên cứu

**Mục tiêu tổng quát:** Kiểm định mệnh đề mua giữ vàng 9999 Việt Nam đồng thời short vàng thế giới tương đương luôn có lãi trong dài hạn, dưới các lớp chi phí khác nhau, và xác định các điều kiện về premium đầu vào, kỳ nắm giữ, cách triển khai lệnh short và thanh khoản ký quỹ quyết định dấu của lợi nhuận trong giai đoạn 2015–2026.

**Mục tiêu cụ thể:**
(1) Tách giá 9999 trong nước thành giá thế giới quy đổi, tỉ giá và premium; đo lường phân phối, tính dừng và biến động theo chế độ của premium.

(2) Suy diễn và kiểm chứng quan hệ giữa lãi lỗ trước chi phí của cặp lệnh với biến động premium và tỉ giá.

(3) Lượng hóa các lớp chi phí — chênh mua–bán tại tiệm, lưu giữ vật lý, carry/roll futures, financing CFD và ký quỹ — và tính điểm hòa vốn.

(4) Đo tỉ lệ cửa sổ có lãi theo kỳ nắm giữ (1 tháng đến 5 năm), theo premium tại ngày mở lệnh và theo cách triển khai leg short; mô phỏng rủi ro margin call trên đường đi.

### 1.4. Câu hỏi nghiên cứu

Câu hỏi chính: Mua giữ vàng 9999 ngoài chợ và duy trì lệnh short vàng thế giới tương đương (cùng số ounce quy đổi) có luôn lãi trong dài hạn hay không, và đáp án thay đổi thế nào khi tính đầy đủ chi phí?

(1) Premium 9999 có phân phối và tính chất hồi phục theo chế độ như thế nào?

(2) Trước chi phí, lãi lỗ của cặp lệnh liên hệ thế nào với biến động premium và tỉ giá?

(3) Sau đầy đủ chi phí, tỉ lệ có lãi theo kỳ nắm giữ và theo premium đầu vào là bao nhiêu, và điểm hòa vốn nằm ở đâu?

(4) Triển khai leg short bằng futures COMEX và CFD khác nhau thế nào về phân phối lãi ròng và rủi ro gọi ký quỹ?

### 1.5. Giả thuyết nghiên cứu

Giả thuyết H1 (bản chất premium): Premium 9999 (đo bằng VND mỗi lượng và bằng phần trăm so với giá thế
giới quy đổi) là dãy dừng theo chế độ (regime-dependent mean reversion) chứ không tăng đơn điệu; kỳ vọng
biến động premium về giá trị trung bình của chế độ hiện hành là dương khi premium thấp hơn và âm khi premium
cao hơn giá trị đó.

Giả thuyết H2 (phân rã lãi lỗ trước chi phí): Với cùng số ounce hai leg, lãi lỗ trước chi phí giao dịch
của cặp lệnh bằng biến động premium nhân khối lượng, cộng số hạng tỉ giá phát sinh từ thời điểm quy đổi
leg short; dấu của lãi lỗ do đó trùng với dấu của biến động premium (hiệu chỉnh tỉ giá), không trùng với
dấu biến động của giá vàng thế giới.

Giả thuyết H3 (chi phí và hòa vốn): Sau khi cộng chênh mua–bán tại tiệm, chi phí lưu giữ và chi phí duy
trì leg short, điểm hòa vốn đòi hỏi premium tại ngày đóng lệnh cao hơn premium ngày mở lệnh một lượng
bằng tổng chi phí quy đổi; xác suất có lãi giảm theo tổng chi phí và tăng theo kỳ nắm giữ có điều kiện
premium đầu vào thấp, nhưng không đạt 100% ở bất kỳ kỳ nắm giữ hữu hạn nào trong mẫu.

Giả thuyết H4 (triển khai short): Phân phối lãi ròng khác nhau có hệ thống giữa triển khai bằng futures
(thanh toán qua carry của đường cong futures và chi phí roll) và bằng CFD/spot (phí financing qua đêm),
kể cả khi lãi gộp trước chi phí giống nhau.

Giả thuyết H5 (thanh khoản đường đi): Một phần các cửa sổ nắm giữ có lãi ở điểm đầu-cuối vẫn gặp margin
call trên leg short trong hành trình (khi giá thế giới tăng vọt), nên lãi thực hiện của nhà đầu tư chịu
ràng buộc ký quỹ thấp hơn lãi danh nghĩa của cặp lệnh lý tưởng.

### 1.6. Đóng góp nghiên cứu

Đóng góp học thuật: nối lý thuyết basis/cost-of-carry của hàng hóa với một thị trường bán lẻ vàng đặc thù
(space premium nội địa do chính sách), biến một trực giác phổ biến thành các mệnh đề phân phối kiểm định
được. Đóng góp thực tiễn: công thức hòa vốn theo premium đầu vào và bảng chi phí theo cách triển khai,
phục vụ trực tiếp quyết định tích trữ của hộ gia đình.

### 1.7. Đối tượng và phạm vi nghiên cứu

Đối tượng: cặp lệnh cơ sở vàng gồm leg dài vàng 9999 giao dịch tại thị trường bán lẻ trong nước (không
phải vàng miếng SJC) và leg ngắn vàng thế giới (futures COMEX GC; đối chứng bằng CFD/spot XAUUSD).
Phạm vi thời gian: dữ liệu ngày 02/01/2015–15/12/2026 (4.366 quan sát ghép nối).
Phạm vi không gian: giá bán lẻ 9999 tại các chuỗi/tiệm lớn làm đại diện thị trường ngoài chợ; giá thế
giới dùng chuẩn giao ngay LBMA/XAUUSD và futures COMEX. Đề tài không nghiên cứu vàng trang sức có chi phí
chế tác, vàng SJC (chỉ dùng làm đối chiếu phụ khi dữ liệu sẵn có), hay các kênh đầu tư vàng qua chứng
chỉ quỹ/ETF trong nước, trừ khi dùng làm kiểm tra độ nhạy.

Đơn vị phân tích là ngày giao dịch của chuỗi thời gian ghép nối (một chuỗi giá trong nước, một chuỗi giá thế giới, một chuỗi tỉ giá), không phải dữ liệu bảng theo cửa hàng. Giới hạn bắt đầu năm 2015 phản ánh chuỗi lịch sử 9999 liên tục và tin cậy được công khai; điểm kết thúc là ngày thu thập dữ liệu trong giai đoạn thực thi.

### 1.8. Kết cấu của luận văn

Chương 1 trình bày lý do chọn đề tài, vấn đề, mục tiêu, câu hỏi, giả thuyết, đóng góp và phạm vi. Chương 2 trình bày khái niệm, lý thuyết nền tảng và tổng quan nghiên cứu. Chương 3 trình bày dữ liệu, mô hình và phương pháp. Chương 4 trình bày kết quả, phân tích mở rộng, độ vững và thảo luận. Chương 5 kết luận, đối chiếu giả thuyết, hàm ý chính sách/quản trị và hướng phát triển.

---

## CHƯƠNG 2: TỔNG QUAN LÝ THUYẾT VÀ NGHIÊN CỨU LIÊN QUAN

### 2.1. Các khái niệm cơ bản

#### 2.1.1. Khái niệm và cách lượng hóa biến độc lập (X)

- **Premium (phần phụ trội):** chênh lệch giữa giá vàng trong nước và giá vàng thế giới quy đổi sang VND cho cùng khối lượng, ký hiệu B(t) (VND/lượng) hoặc b(t) (%).
- **Basis:** trong giao dịch futures, basis là khoảng cách giữa giá giao ngay và giá futures; với cặp lệnh ở đây, premium nội địa đóng vai trò tương tự như một basis không gian (location basis) giữa hai thị trường.
- **Cost of carry:** chi phí nắm giữ hàng hóa lưu trữ được qua thời gian, gồm chi phí tài trợ, lưu trữ và bảo hiểm.
- **Convenience yield:** tiện ích biên của việc nắm giữ hàng thực thay vì hợp đồng futures, trừ vào giá futures trong quan hệ cost-of-carry.
- **Roll yield / carry của đường cong:** lãi hoặc lỗ phát sinh khi vị thế futures được chuyển kỳ hạn, phụ thuộc contango/backwardation của đường cong giá.
- **Margin call (gọi ký quỹ bổ sung):** yêu cầu bổ sung tiền vào tài khoản phái sinh khi lỗ lũy kế làm equity xuống dưới ngưỡng duy trì.
- **Hedge và safe haven:** hedge là công cụ giảm phương sai danh mục trong điều kiện thường; safe haven là công cụ giảm phương sai hoặc lỗ trong các giai đoạn thị trường cực đoan.

Trong luận văn, biến độc lập cốt lõi là **premium nội địa** và biến động của nó: quy mô toàn cầu được đo bằng giá thế giới quy đổi α·GC(t)·E(t), quy mô nội địa được tách thành phần phụ trội B(t) và b(t) ở trên. Phân biệt hai biến thể này là điều kiện để không nhầm xu hướng giá với thay đổi chênh lệch giá.

#### 2.1.2. Khái niệm và cách lượng hóa biến phụ thuộc (Y)

Biến phụ thuộc là lãi ròng của cặp lệnh Π_net (VND/lượng) và, ở dạng phân phối, tỉ lệ cửa sổ có Π_net > 0 theo kỳ nắm giữ. Luận văn tính Π_net trên mức chênh lệch tiền tệ thực tế (giá mua vào/bán ra tại tiệm và giá đóng cửa futures) thay vì lợi suất logarit thuần túy, vì câu hỏi nghiên cứu là điểm hòa vốn bằng tiền sau chi phí; lợi suất logarit của giá trong nước chỉ được dùng bổ sung ở thống kê mô tả biến động (Mục 4.1.1). Lựa chọn này phù hợp với bản chất biến phụ thuộc là một khoản tiền/lượng sau chi phí, không phải một tỉ suất sinh lợi danh nghĩa độc lập.

### 2.2. Các lý thuyết nền tảng

**2.1.2.1. Lý thuyết lưu trữ và cost-of-carry.** Khởi đầu từ lý thuyết cost of carry: với hàng hóa lưu trữ được, giá futures F(t,T) thỏa
F(t,T) = S(t) · exp((r + u − y)·(T−t)), trong đó r là lãi suất tài trợ, u chi phí lưu trữ/bảo hiểm mỗi đơn
vị thời gian, y là convenience yield (tiện ích nắm giữ hàng thực). Với vàng, u nhỏ và thị trường lease
sâu làm y thường thấp nhưng biến động mạnh khi thị trường khan hiếm vật chất. Giá trong nước được viết
thành: P_VN(t) = α · S_USD(t) · E(t) + B(t), trong đó α = 1,20565 oz/lượng (chỉnh theo hàm lượng 9999),
E(t) là tỉ giá VND/USD, S_USD(t) là giá vàng thế giới giao ngay (USD/oz), B(t) là premium tính bằng
VND/lượng. Viết theo tỉ lệ: b(t) = B(t) / [α · S_USD(t) · E(t)] là premium dạng phần trăm.

Lý thuyết này dự báo giá futures và chi phí duy trì vị thế short: trong contango, người short chuyển kỳ hạn nhận phần chênh kỳ hạn của đường cong; trong backwardation, người short trả phần chênh đó. Chi phí này vì vậy là một biến kinh tế có dấu thay đổi theo chế độ đường cong, không phải hằng số bằng không (Mục 2.3.1.2).

**2.1.2.2. Lý thuyết giới hạn arbitrage và thanh khoản tài trợ.** Nếu premium 9999 là "lỗi định giá", vì sao arbitrage không san phẳng nó ngay? Văn hiến giới hạn arbitrage
trả lời: Gabaix, Krishnamurthy & Vigneron (chỉ điểm LIT004) cho thấy vốn arbitrage hạn chế làm lệch giá
kéo dài; Brunnermeier & Pedersen (2009, LIT001) chứng minh vòng xoáy margin–thanh khoản: khi biến động tăng,
ký quỹ tăng, buộc bán giải chấp, làm biến động tăng tiếp. Bhanot & Guo (2011) kiểm định đa dạng thanh khoản
và giới hạn arbitrage trong cơ sở CDS–trái phiếu. Mạch này nối trực tiếp tới đặc thù
Việt Nam: lệnh mua vàng vật lý trong nước và lệnh short quốc tế nằm trên hai hạ tầng khác nhau (tiệm vàng
bán lẻ tiền mặt/thanh toán nội địa; futures/CFD offshore bằng USD, ký quỹ, chịu kiểm soát ngoại hối). Nhà
arbitrage không thể giao vàng ra vào tự do để khóa premium như lý thuyết cash-and-carry; cung vàng nguyên
liệu trong nước bị quản lý qua giấy phép nhập khẩu và sản xuất theo Nghị định 24/2012/NĐ-CP (hiệu lực từ
2012 với mục tiêu chống vàng hóa, độc quyền nhà nước về thương hiệu SJC và hạn chế nhập khẩu), khiến nguồn
cung nội địa kém co giãn. Kết quả là premium tồn tại dai dẳng và biến động theo kỳ vọng chính sách, kỳ
đấu thầu vàng của Ngân hàng Nhà nước, và cầu tích trữ theo mùa (Tết, cưới hỏi, ngày Thần Tài). Việc nới
chặt/xiết cơ chế nhập khẩu và sản xuất vàng miếng (điển hình các sửa đổi được thảo luận và ban hành những
năm gần đây) là các cú sốc chế độ có thể thu hẹp premium đột ngột — đúng loại biến động làm cặp lệnh lỗ dù
giá vàng thế giới tăng.

Lý thuyết này dự báo premium có thể tồn tại dai dẳng khi vốn arbitrage bị giới hạn bởi ký quỹ, kiểm soát vốn và cung vật chất bị quản lý; đồng thời dự báo rủi ro đường đi (margin call) tách biệt khỏi kết quả đầu-cuối (Mục 2.3.1.3, kiểm định H5 ở Chương 4).

**2.1.2.3. Lý thuyết phòng hộ và trú ẩn an toàn của vàng.** Nhóm nghiên cứu phòng hộ cho thấy đặc tính safe haven của vàng suy yếu khi mở rộng chân trời và thay đổi theo trạng thái thị trường (Mục 2.3.1.1). Dự báo rút ra cho luận văn là không giả định giá vàng thế giới đơn điệu tăng; ngược lại, leg short phải được mô hình hóa theo cùng khối lượng vàng và đường đi giá đầy đủ.

**Tiểu kết Mục 2.2.** Ba lý thuyết trên bổ trợ nhau: cost-of-carry giải thích chi phí duy trì leg short và dấu của carry; giới hạn arbitrage giải thích vì sao premium không bị san phẳng như lý thuyết cash-and-carry; cách tiếp cận hedge/safe haven giải thích vì sao không thể giả định giá thế giới đơn điệu. Tổ hợp này biện minh cho mô hình ở Chương 3: phân rã premium, phân phối cửa sổ thay vì hệ số trung bình tuyến tính, và mô phỏng ký quỹ đường đi.

### 2.3. Tổng quan các nghiên cứu thực nghiệm

Chương này tổng hợp 55 nghiên cứu đã kiểm chứng trong bảng chỉ điểm kèm theo (`02_literature/literature-50.csv`) theo bốn mạch tranh luận, mỗi mạch rút ra ý nghĩa trực tiếp cho thiết kế của luận văn.

#### 2.3.1. Các nghiên cứu ngoài nước

##### 2.3.1.1. Vàng như tài sản phòng hộ: kết luận phụ thuộc chân trời

Nhóm nghiên cứu về vàng như công cụ phòng hộ lạm phát và nơi trú ẩn an toàn cho kết quả trái chiều có hệ
thống. Các nghiên cứu sớm như Chua & Woodward (1982) trên sáu nước công nghiệp và Ghosh và cộng sự (2004)
thấy vàng có khả năng phòng hộ lạm phát một phần nhưng không đầy đủ và không ổn định; Adrangi và cộng sự
(2003) nhấn mạnh vai trò phòng hộ gắn với chu kỳ hoạt động kinh tế hơn là một hằng số. Sang các nghiên cứu
dùng mô hình chuyển đổi chế độ/vệ tinh theo thời gian, Beckmann & Czudaj (2012) cho thấy hệ số phòng hộ
của vàng thay đổi theo thời gian; Beckmann, Berger & Czudaj (2014) chỉ ra vàng vừa là hedge vừa là safe
haven cho cổ phiếu tùy trạng thái thị trường; Bredin, Conlon & Potì (2015) kết luận đặc tính trú ẩn suy
yếu khi mở rộng chân trời nắm giữ. Bialkowski và cộng sự (2014) tài liệu hóa phản ứng của giá vàng trong
khủng hoảng bằng kiểm định sự kiện; Ciner, Gurdgiev & Lucey (2012) so sánh đồng thời cổ phiếu, trái phiếu,
vàng, dầu và tỉ giá và thấy không tài sản nào là safe haven tuyệt đối. Ở chiều lạm phát, Bampinas &
Panagiotidis (2015) với dữ liệu hai thế kỷ, Hoàng và cộng sự (2016) với NARDL bất đối xứng, Salisu và cộng
sự (2019, 2020), Valadkhani và cộng sự (2022) đều hội tụ ở một điểm: vàng phòng hộ lạm phát ngắn hạn tốt
hơn dài hạn, và hiệu quả phụ thuộc nước/chế độ lạm phát. Apergis và cộng sự (2018) làm rõ
kênh lãi suất thực đối với giá vàng thế giới — biến vĩ mô quan trọng nhất khi phân rã giá thế giới — còn
Bilgin và cộng sự (2018) và Chirwa & Odhiambo (2020) ghi nhận vai trò của bất định chính sách và các yếu
tố vĩ mô đa dạng có điểm gãy cấu trúc. Ibrahim (2012) trên thị trường Malaysia nhắc rằng ở thị trường mới
nổi, rủi ro tài chính và cơ chế thị trường nội địa làm nhiễu quan hệ vàng–lạm phát theo kiểu tương tự điều
kiện Việt Nam.

Ý nghĩa cho đề tài: văn hiến này phủ định ngầm cách hiểu "vàng thế giới lúc nào cũng tăng trong dài hạn
theo cùng nhịp với vàng VN". Giá thế giới có chu kỳ dài giảm (điển hình giai đoạn sau 2011) và các đợt
điều chỉnh sâu; giá VN danh nghĩa tăng đều hơn một phần nhờ VND mất giá và premium, không phải vì bản chất
khác của kim loại. Đây chính là lý do leg short phải được tính theo cùng ounce chứ không theo cảm tính
"giá VN tăng".

##### 2.3.1.2. Lý thuyết lưu trữ, cost of carry và cấu trúc futures

Mạch thứ hai là nền tảng định giá của leg short. Từ lý thuyết lưu trữ cổ điển, qua Fama & French
(1987) với bằng chứng kinh điển trên 21 hàng hóa — basis biến động theo lãi suất và convenience yield theo
mùa vụ, futures có sức dự báo một phần cho spot — tới Stoll (1979) về xác định giá spot/futures trong cân
bằng thị trường vốn, Tomek (1997), Brooks, Prokopczuk & Wu (2013), và Symeonidis và cộng sự (2012) về
basis, tồn kho và biến động: giá futures của một hàng hóa lưu trữ được gồm chi phí tài trợ và lưu trữ trừ
đi tiện ích nắm giữ hàng thực (convenience yield). Với vàng, chi phí lưu trữ thấp và thị trường cho thuê
vàng (lease market) sâu (xem Lucey & O'Connor, 2013 về lease rate và bong bóng giá vàng) khiến đường cong
futures thường ở trạng thái contango vừa phải do lãi suất, nhưng khi thị trường căng thẳng, convenience
yield/lease rate có thể đẩy giá giao ngay lên trên — tức backwardation — làm chi phí roll của vị thế short
đảo dấu. Gorton, Hayashi & Rouwenhorst (2013) chứng minh lợi suất futures hàng hóa tách được thành năm
thành phần trong đó roll/spot là cốt lõi và vị thế thị trường không dự báo được premium; Gorton & Rouwenhorst
(2006) tổng quát hóa cho nhà đầu tư. Các nghiên cứu về đường cong: Taylor (2016) về hiệu quả chiến lược roll;
Bianchi, Fan, Miffre & Zhang (2023) và van Huellen (2018) về động học đường cong và tác động của đầu cơ tới độ
cong; Fernández-Pérez và cộng sự (2017, 2025) về phân phối lợi suất futures và giá trị phòng hộ của
thị trường futures; Casassus, Liu & Tang (2013) về liên kết kinh tế và khan hiếm làm biến động lợi suất
futures; Carter (1999) và Irwin & Sanders (2011) hệ thống hóa tranh luận tài chính hóa thị trường hàng hóa.
Dewally, Ederington & Fernando (2013) cho thấy lợi nhuận của trader futures phân hóa mạnh theo kỹ năng —
lời nhắc rằng "giữ lệnh short" không phải thao tác trung tính vô chi phí.

Ý nghĩa cho đề tài: leg short futures không miễn phí. Người short nhận/gi trả phần carry tùy hình dạng
đường cong tại mỗi lần roll; cộng với ký quỹ biến động (variation margin) hằng ngày. Mô phỏng trong luận văn phải dùng đường cong GC thật theo thời gian, không giả định "short = âm của long spot".

##### 2.3.1.3. Giới hạn arbitrage, thanh khoản và vi cấu trúc thị trường

Ở cấp vi mô futures, Caporin, Ranaldo & Velo (2014) dùng dữ liệu tần suất cao cho thấy cấu trúc vi mô
thị trường kim loại quý (spread, độ sâu) ảnh hưởng thực thi; Jiang, Kellard & Liu (2020) về giao dịch đêm
và chất lượng thị trường futures kim loại quý Trung Quốc–Mỹ; van Huellen (2019) về price discovery giữa
futures và cash với tác nhân không đồng nhất; Các nghiên cứu này nhắc rằng việc đóng/mở lệnh ở thời điểm
thực tế chịu spread và độ trễ, không khớp với giá đóng cửa lý thuyết — càng quan trọng khi một leg là giá
bán lẻ tại tiệm cập nhật không liên tục.

#### 2.3.2. Các nghiên cứu trong nước và đối chiếu thị trường mới nổi

Trong số 55 nghiên cứu đã kiểm chứng, Le Long và cộng sự (2013) là nghiên cứu thực nghiệm trực tiếp trên Việt Nam về vàng như công cụ phòng hộ lạm phát ex post và ex ante. Kết quả này cần được đặt cạnh thực tế giá trong nước bị chi phối bởi premium chính sách, thứ mà nghiên cứu phòng hộ lạm phát thuần túy không tách ra. Ibrahim (2012) trên thị trường Malaysia là đối chiếu thị trường mới nổi gần nhất trong mẫu tổng quan, cho thấy rủi ro tài chính và cơ chế thị trường nội địa làm nhiễu quan hệ vàng–lạm phát theo kiểu tương tự điều kiện Việt Nam. Chưa có nghiên cứu trong nước nào trong mẫu tách premium 9999 ngoài chợ thành đối tượng phân phối riêng và tính lãi lỗ của cặp lệnh hai chiều sau chi phí — đây là cơ sở trực tiếp cho thiết kế ở Chương 3.

#### Tiểu kết Chương 2: khoảng trống nghiên cứu

Ba khoảng trống được luận văn tập trung giải quyết là: (1) Hầu hết nghiên cứu vàng Việt Nam hỏi "giá vàng VN có phòng hộ lạm
phát không" (đại diện LIT017) chứ không tách premium 9999 ngoài chợ — vốn khác premium SJC — thành đối
tượng phân phối riêng và không tính P&L của cặp lệnh hai chiều. (2) Văn hiến futures/carry gần như hoàn
toàn dùng dữ liệu Mỹ/châu Âu; chưa có kiểm định chi phí roll GC gắn với premium nội địa của một thị trường
kém liên thông. (3) Chưa có nghiên cứu nào dịch phân phối premium thành "điểm hòa vốn theo premium đầu
vào" và tỉ lệ thắng theo kỳ nắm giữ mà người tích trữ có thể dùng — khoảng cách giữa lý thuyết basis và
quyết định hộ gia đình. Đề tài đặt mình đúng vào ba khoảng trống này, với thứ tự chứng minh: phân rã giá
trước, phân phối premium sau, chi phí và thanh khoản cuối cùng.

---

---

---

## CHƯƠNG 3: PHƯƠNG PHÁP NGHIÊN CỨU

### 3.1. Dữ liệu và định nghĩa biến

#### 3.1.1. Nguồn dữ liệu và mẫu nghiên cứu

Luận văn sử dụng thiết kế định lượng thuần túy trên dữ liệu chuỗi thời gian thứ cấp, gồm bốn khối nối tiếp: (i) phân rã giá trong nước thành giá thế giới quy đổi, tỉ giá và premium; (ii) mô tả và kiểm định tính dừng của premium; (iii) mô phỏng lãi lỗ của cặp lệnh theo cửa sổ trượt với các kịch bản chi phí; (iv) mô phỏng đường đi ký quỹ của leg short. Không có thành phần khảo sát trong thiết kế kiểm định; bối cảnh đời thường và tâm linh được dùng ở Chương 1 làm bối cảnh diễn giải, không đưa vào kiểm định. Thu thập chỉ sử dụng dữ liệu công khai và được phép, không thu dữ liệu cá nhân (chi tiết ở Chương 4).

Luận văn thu thập ba chuỗi ngày 2015–2026: (i) giá mua vào/bán ra vàng nhẫn PNJ
9999/24K từ các trang lịch sử theo ngày của giavang.org (đại diện cho vàng 9999 ngoài chợ, không phải
vàng miếng SJC; giai đoạn sau 30/07/2024 trang đổi tên sản phẩm thành "Nhẫn Trơn PNJ 999.9", parser đã
cập nhật và bổ sung đủ 869 ngày); (ii) giá đóng cửa futures vàng COMEX GC=F và (iii) tỉ giá USDVND=X từ
Yahoo Finance (Stooq chặn truy cập bot bằng kiểm tra JavaScript nên được thay bằng nguồn công khai tương
đương, ghi trong sổ nguồn). Chuỗi VN thu được đủ 4.367/4.367 ngày lịch sử; sau ghép nối với ngày giao
dịch GC/FX còn 4.366 quan sát, 02/01/2015–15/12/2026. Giá thế giới quy đổi dùng GC front liên tục (hạn chế
được nêu ở Mục 5.3). Toàn bộ raw, dữ liệu đã ghép, code và bảng kết quả lưu trong thư mục đề tài
(`04_data/`, `05_code/01_collect.py`, `01b_fill_missing.py`, `02_analysis.py`,
`07_results/tables/`).

Tiêu chí đưa vào mẫu: ngày có đồng thời giá nhẫn 9999 và giá GC/FX tại ngày giao dịch gần nhất không muộn hơn; không loại bỏ quan sát cực đoan vì các ngày đó chính là nơi rủi ro của cặp lệnh tập trung. Hai thay đổi nguồn được ghi minh bạch trong sổ nguồn: Stooq chặn truy cập bot bằng kiểm tra JavaScript nên giá thế giới và tỉ giá được thu từ Yahoo Finance chart API (GC=F, USDVND=X); từ 30/07/2024 trang nguồn trong nước đổi tên sản phẩm thành “Nhẫn Trơn PNJ 999.9” nên parser được cập nhật và bổ sung đủ 869 ngày thiếu, không để mẫu kết thúc giả tạo vào tháng 7/2024.

Dữ liệu thô được trích xuất và lưu nguyên trạng, sau đó ghép nối theo ngày, tính giá thế giới quy đổi và premium, rồi mới tính lãi lỗ. Thứ tự xử lý gồm: (1) chuẩn hóa giá nhẫn về VND/lượng từ đơn vị gốc triệu VND/lượng; (2) đồng bộ GC và USDVND theo ngày giao dịch gần nhất; (3) tính B(t), b(t) theo giá mid và lãi cặp lệnh theo giá mua/bán thực tế; (4) xuất toàn bộ bảng trung gian để kiểm chứng, thay vì chỉ xuất kết quả cuối.


---

#### 3.1.2. Cách thức đo lường biến số

- **Biến phụ thuộc:** premium b(t) và B(t); lãi ròng của cặp lệnh Π_net theo kỳ nắm giữ.
- **Biến/khái niệm giải thích chính:** biến động premium ΔB trong kỳ; premium tại ngày mở lệnh B(t), b(t) (vai trò điều kiện đầu vào); kỳ nắm giữ h; cách triển khai leg short.
- **Biến kiểm soát và điều tiết:** biến động tỉ giá trong kỳ (thành phần alpha·S·E); chi phí lưu giữ, carry/roll và financing theo kịch bản; tham số ký quỹ (ban đầu 8%, duy trì 6% danh nghĩa) đóng vai trò điều tiết rủi ro đường đi.

**Bảng 3.1. Tóm tắt nguồn dữ liệu và các biến nghiên cứu**

| Loại biến | Tên biến | Ký hiệu | Cách đo lường / Đơn vị | Nguồn dữ liệu |
|---|---|---|---|---|
| Biến phụ thuộc | Premium theo % | b(t) | (P_mid − α·GC·E)/(α·GC·E) × 100 (%) | Tính từ 3 chuỗi dưới |
| Biến phụ thuộc | Premium theo tiền | B(t) | P_mid − α·GC·E (VND/lượng) | Tính |
| Biến phụ thuộc | Lãi ròng cặp lệnh | Π_net | Công thức Mục 3.2 (triệu VND/lượng) | Tính theo kịch bản |
| Biến giải thích chính | Giá nhẫn 9999 mua/bán | P^bid, P^ask | Giá niêm yết tiệm (VND/lượng) | giavang.org (PNJ) |
| Biến giải thích chính | Giá vàng thế giới | GC(t) | Giá đóng cửa GC=F (USD/oz) | Yahoo Finance |
| Biến giải thích chính | Tỉ giá | E(t) | USDVND=X đóng cửa (VND/USD) | Yahoo Finance |
| Biến kiểm soát/kịch bản | Carry futures | CarryCost | carry_rate × số năm × giá trị thế giới | Kịch bản Mục 3.3.2 |
| Biến kiểm soát/kịch bản | Financing CFD | FinCost | 2,5%/năm × số năm × danh nghĩa | Kịch bản tham chiếu |
| Biến điều tiết | Ngưỡng ký quỹ | MarginReq | Ban đầu 8%, duy trì 6% danh nghĩa | Giả định mô phỏng |

### 3.2. Mô hình nghiên cứu

Cặp lệnh khảo sát giữ q lượng 9999 (leg dài, mua tại giá bán ra của tiệm P_VN^ask(0), bán tại giá mua vào
P_VN^bid(T)) và short q·α ounce vàng thế giới. Bỏ qua chi phí, lãi danh nghĩa bằng:

Π_gross = q·[P_VN(T) − P_VN(0)] − q·α·[S_USD(T)·E_đóng − S_USD(0)·E_mở],

Lãi ròng mỗi lượng được tính đầy đủ là:

Π_net(t,T) = [P_VN^bid(T) − P_VN^ask(t)] + α·[GC(t) − GC(T)]·E(T) − CarryCost(t,T) − StorageCost(t,T),

trong đó α = 1,20565 oz/lượng, GC là giá đóng cửa futures vàng COMEX (USD/oz) và E(T) là tỉ giá tại ngày đóng lệnh. Kỳ vọng dấu: Π_net tăng khi ΔB lớn hơn tổng chi phí; điều kiện hòa vốn tương đương B(T) − B(t) lớn hơn tổng chi phí quy về mỗi lượng. Mô hình premium được kiểm định bằng phương trình ADF:

Δb_t = a + ρ·b_{t−1} + γ·Δb_{t−1} + ε_t,

với giả thuyết H1 tương ứng ρ < 0 (bác bỏ nghiệm đơn vị) nhưng trung bình của b dịch chuyển theo chế độ năm.

### 3.3. Phương pháp nghiên cứu

#### 3.3.1. Kiểm định đặc tính dữ liệu và phân phối cửa sổ

Dữ liệu được làm sạch bằng cách ghép nối theo ngày giao dịch (giá GC và tỉ giá lấy ngày giao dịch gần nhất không muộn hơn ngày quan sát giá trong nước), giữ nguyên các giá trị cực đoan quan sát được để không che giấu rủi ro, và khởi đầu mẫu từ ngày đầu tiên cả ba chuỗi cùng có dữ liệu. Tính dừng của premium được kiểm định bằng ADF không xu thế (một độ trễ) trên cả premium % và premium tiền. Kiểm định VIF không áp dụng vì mô hình chính không phải hồi quy đa biến mà là phân rã cấu trúc và phân phối thực nghiệm theo cửa sổ; vấn đề phụ thuộc của các cửa sổ trượt chồng lấp được xử lý bằng cách diễn giải tỉ lệ thắng như thống kê mô tả phân phối, không gán p-value giả định độc lập cho từng cửa sổ.

#### 3.3.2. Mô phỏng cặp lệnh và phân tích theo premium đầu vào

Ước lượng chính là phân phối thực nghiệm không tham số: với mỗi ngày mở lệnh lịch sử và mỗi kỳ nắm giữ h ∈ {21; 126; 252; 756; 1.260 ngày giao dịch}, Π_net được tính theo công thức Mục 3.2.1 và tổng hợp thành tỉ lệ có lãi, trung vị, phân vị 10/90 và cực trị. Cách tiếp cận này chọn thay vì hồi quy tham số vì đối tượng kiểm định là một mệnh đề phân phối ("luôn lãi" ⇔ tỉ lệ thắng bằng 100%), và vì premium có trung bình dịch chuyển theo chế độ nên một hệ số trung bình toàn mẫu sẽ che giấu điều kiện đầu vào. Phân tích mở rộng gồm ngũ phân vị premium đầu vào và mô phỏng đường đi ký quỹ hằng ngày của leg short (ký quỹ ban đầu 8% danh nghĩa, duy trì 6%, không bổ sung tiền trong mô phỏng nền).

#### 3.3.3. Phương pháp kiểm định bổ trợ: mô phỏng ký quỹ

Mục tiêu của phương pháp bổ trợ là tách rủi ro thanh khoản đường đi khỏi kết quả đầu-cuối. Thiết lập: tại mỗi ngày mở lệnh mẫu (cách nhau 21 ngày giao dịch, kỳ 3 năm), leg short được ký quỹ ban đầu 8% giá trị danh nghĩa; equity được đánh dấu theo ngày bằng giá GC đóng cửa; cửa sổ bị ghi nhận gọi ký quỹ tại ngày đầu tiên equity xuống dưới 6% danh nghĩa hiện hành mà không bổ sung tiền. Ý nghĩa kinh tế: chỉ số này đo nhu cầu dòng tiền bổ sung để giữ vị thế, không phải xác suất lỗ cuối kỳ — phân biệt này là nội dung kiểm định H5 ở Mục 4.4.

---

## CHƯƠNG 4: KẾT QUẢ NGHIÊN CỨU VÀ THẢO LUẬN

### 4.1. Kiểm định đặc tính dữ liệu

#### 4.1.1. Thống kê mô tả

Tiền đề của nhà đầu tư đặt câu hỏi đúng một nửa. Giá nhẫn 9999 (mid) tăng danh nghĩa mạnh trong mẫu: tỉ lệ cửa sổ
đầu-cuối dương là 58,0% (1 tháng), 73,1% (1 năm), 92,2% (3 năm) và 100% (5 năm, 3.106 cửa sổ, tối thiểu
+3,89%). Nhưng "ổn định" thì không: mức giảm đầu-cuối sâu nhất theo cửa sổ là −15,5% (1 tháng), −29,1%
(1 năm); drawdown từ đỉnh tới đáy trong mẫu đạt −32,1% (đỉnh đầu năm 2026 rồi giảm dần tới cuối
năm 2026). Nói cách khác, giá VN tại hai điểm cách nhau 5 năm luôn cao hơn trong giai đoạn 2015–2026 —
một giai đoạn giá vàng thế giới và VND cùng có xu hướng hỗ trợ — chứ không phải một tính chất bất biến.
Quan trọng hơn cho câu hỏi gốc: ngay cả trong mẫu mà xu hướng 5 năm "luôn tăng" đó, cặp lệnh vẫn lỗ ở
phần lớn cửa sổ ngắn và một phần đáng kể cửa sổ dài (Mục 4.2). Xu hướng của giá VN không truyền sang lãi của
cặp lệnh.

Phân phối premium theo năm biến động mạnh theo chế độ: trung vị năm là 0,49% (2019), −0,09% (2020), 5,17% (2021), 5,46% (2022), 1,12% (2023), 4,02% (2024), 8,94% (2025) và 10,67% (2026) (chi tiết tại `07_results/tables/premium_by_year.csv`).

**Bảng 4.1. Thống kê mô tả premium nhẫn 9999 (02/01/2015–15/12/2026, N = 4.366)**

| Chỉ tiêu | Premium (%) |
|---|---:|
| Mean | 4.04 |
| Std. Dev. | 3.76 |
| Min | -8.17 |
| Max | 22.32 |
| Skewness | 0,94 |
| Kurtosis (excess) | 1,39 |

**Bảng 4.2. Kiểm định tính dừng ADF và phân phối Jarque–Bera**

| Chuỗi | Thống kê | Giá trị | Kết luận |
|---|---|---:|---|
| Premium % (ADF, 1 độ trễ) | t (ρ = -0.024) | -6.29 | Dừng (bác bỏ nghiệm đơn vị) |
| Premium tiền (ADF, 1 độ trễ) | t (ρ = -0.009) | -3.66 | Dừng (bác bỏ nghiệm đơn vị) |
| Premium % (Jarque–Bera) | JB | 992,06 | Bác bỏ chuẩn (p < 0,01) |
| Lợi suất log giá VN (Jarque–Bera) | JB | 84.655,20 | Bác bỏ chuẩn (đuôi rất dày) |

#### 4.1.2. Kiểm định tính dừng và đặc tính phân phối

Kiểm định ADF không xu thế (một độ trễ) trên premium % cho thống kê t = −6,29 (ρ = −0,024; N = 4.364); trên premium tiền, t = −3,66. Cả hai đều bác bỏ nghiệm đơn vị ở mức ý nghĩa thông thường: premium hồi phục quanh giá trị trung bình nhưng trung bình đó dịch chuyển theo chế độ năm — đúng dạng H1 hơn là một hằng số toàn mẫu. Hệ quả trực tiếp là thời điểm mở lệnh quan trọng ngang kỳ nắm giữ, vì kỳ vọng biến động premium từ một mức đã cao là âm. Kết quả này xác nhận cơ sở dùng phân phối cửa sổ trượt ở Mục 5.3 thay vì hồi quy xu thế tuyến tính toàn mẫu. Không áp dụng kiểm tra Hausman/F-test vì thiết kế không phải dữ liệu bảng có hiệu ứng cố định/ngẫu nhiên.





![Hình 4.1](../06_figures/hinh-4-1-premium-9999.png)

Hình 4.1: Premium của vàng nhẫn 9999 PNJ so với giá thế giới quy đổi (GC=F × USDVND). Nguồn: dữ liệu nghiên cứu.

![Hình 4.2](../06_figures/hinh-4-4-gia-vn-vs-the-gioi.png)

Hình 4.2: Giá nhẫn 9999 trong nước (mid) và giá thế giới quy đổi VND/lượng. Nguồn: dữ liệu nghiên cứu.



### 4.2. Kết quả mô hình định lượng 1: lợi nhuận cặp lệnh theo kỳ nắm giữ

#### 4.2.1. Phân tích trên toàn mẫu

Bảng 4.3 (toàn văn tại `07_results/tables/pair_trade_by_horizon.csv`) cho tỉ lệ cửa sổ có lãi ròng trên
mỗi lượng. Với triển khai futures, carry 0%/năm (và lưu giữ vật lý 0,1%/năm, chênh mua–bán tại tiệm đã nằm
trong giá mua/bán thực tế): 22,2% ở 1 tháng, 40,1% ở 6 tháng, 45,3% ở 1 năm, 67,2% ở 3 năm, 81,8% ở 5 năm.
Trung vị lãi ròng tương ứng −0,60; −0,32; −0,23; +0,95; +1,63 triệu VND/lượng. Ở mọi kỳ hữu hạn đều tồn tại
cửa sổ lỗ lớn (5 năm: tối thiểu −4,26 triệu/lượng) — mệnh đề "luôn lãi" bị bác bỏ trực tiếp trên dữ liệu.
Đây cũng là kiểm chứng số của phân rã lý thuyết H2: vì hai leg triệt tiêu thành phần giá thế giới, cửa sổ
lỗ tập trung ở các kỳ kết thúc khi premium thấp hơn lúc mở lệnh (so với chi phí), bất kể giá vàng thế giới
lên hay xuống trong kỳ.

**Bảng 4.3. Tỉ lệ cửa sổ có lãi ròng của cặp lệnh theo kỳ nắm giữ và kịch bản chi phí (%)**

| Kỳ nắm giữ | Futures carry 0% | Futures được hưởng carry 1%/năm | Futures tốn carry 1%/năm | CFD financing 2,5%/năm |
|---|---:|---:|---:|---:|
| 1M | 22,2 | 23,4 | 20,6 | 19,3 |
| 6M | 40,1 | 46,9 | 34,4 | 27,7 |
| 1Y | 45,3 | 55,3 | 37,5 | 27,8 |
| 3Y | 67,2 | 90,9 | 41,9 | 17,5 |
| 5Y | 81,8 | 98,6 | 37,7 | 8,6 |

#### 4.2.2. Phân tích theo kịch bản chi phí

Chi phí đổi dấu kết quả. Ở kịch bản futures tốn carry 1%/năm, tỉ lệ thắng 3 năm còn 41,9% và 5 năm 37,7%;
ngược lại kịch bản được hưởng carry 1%/năm nâng tỉ lệ thắng 3 năm lên 90,9% và 5 năm 98,6% — cho thấy
hướng của carry đường cong GC qua các lần roll là biến quyết định không kém premium, đúng dự báo của lý
thuyết lưu trữ (Mục 2.3.1.2). Chi phí giao dịch lặp lại ở leg dài (chênh mua–bán của nhẫn PNJ trong mẫu
thường quanh 0,3–0,6 triệu/lượng mỗi đầu kỳ) cộng dồn với lưu giữ, nên ở kỳ ngắn (1–6 tháng) cặp lệnh lỗ
trung vị ngay cả khi premium không đổi — đó là "thuế" của cấu trúc hai thị trường, không phải rủi ro giá.

**Bảng 4.3. Tỉ lệ cửa sổ có lãi ròng theo kỳ nắm giữ và kịch bản chi phí (%)**

| Kỳ nắm giữ | Futures carry 0% | Futures được hưởng carry 1%/năm | Futures tốn carry 1%/năm | CFD financing 2,5%/năm |
|---|---:|---:|---:|---:|
| 1M | 22,2 | 23,4 | 20,6 | 19,3 |
| 6M | 40,1 | 46,9 | 34,4 | 27,7 |
| 1Y | 45,3 | 55,3 | 37,5 | 27,8 |
| 3Y | 67,2 | 90,9 | 41,9 | 17,5 |
| 5Y | 81,8 | 98,6 | 37,7 | 8,6 |

![Hình 4.3](../06_figures/hinh-4-2-win-rate-theo-ky.png)

Hình 4.3: Tỉ lệ cửa sổ có lãi ròng theo kỳ nắm giữ và kịch bản chi phí. Nguồn: Bảng 4.3.

#### 4.2.3. Tổng hợp các phát hiện thực nghiệm từ mô hình 1

Mô hình 1 xác lập phát hiện cốt lõi: lợi nhuận cặp lệnh là một phân phối có trung vị âm ở kỳ ngắn, dương ở kỳ dài với carry trung tính, và luôn tồn tại cửa sổ lỗ ở mọi kỳ hữu hạn. Chi phí carry/financing có thể đảo chiều dấu trung vị ở kỳ 3–5 năm. Đây là cơ sở trực tiếp cho phân tích chuyên sâu theo premium đầu vào ở Mục 4.3.

### 4.3. Kết quả mô hình định lượng 2: premium đầu vào và cách triển khai leg short

#### 4.3.1. Phân tích theo ngũ phân vị premium đầu vào

Ngũ phân vị premium tại ngày mở lệnh (kỳ 3 năm, futures carry 0%): tỉ lệ có lãi giảm từ 94,5% ở ngũ phân
vị thấp nhất (premium −8,17% đến 0,81%) xuống 74,6%, 59,4%, 61,4% và còn 46,4% ở ngũ phân vị cao nhất
(5,34% đến 12,71% trong mẫu các ngày mở lệnh có đủ 3 năm theo sau). Trung vị lãi ròng cũng giảm từ +2,11
triệu xuống −0,19 triệu VND/lượng. Lưu ý mẫu mở lệnh cho kỳ 3 năm kết thúc khoảng cuối 2023, nên các mức
premium cực đoan 2025–2026 (trung vị năm trên 8%) chưa nằm trong phân tích ngũ phân vị này — theo cơ chế
hồi phục của H1, dự báo ngoài mẫu cho các lệnh mở lúc premium hai chữ số là bất lợi nhất.

**Bảng 4.4. Ngũ phân vị premium đầu vào và kết quả pair-trade 3 năm (futures, carry 0%)**

| Ngũ phân vị | Khoảng premium (%) | Số cửa sổ | Tỉ lệ có lãi (%) | Trung vị lãi ròng (triệu VND/lượng) |
|---|---|---:|---:|---:|
| 1 | -8,17,,0,81 | 721 | 94,5 | 2,11 |
| 2 | 0,81,,2,27 | 723 | 74,6 | 1,11 |
| 3 | 2,27,,3,52 | 722 | 59,4 | 0,37 |
| 4 | 3,52,,5,34 | 720 | 61,4 | 0,45 |
| 5 | 5,34,,12,71 | 724 | 46,4 | -0,19 |

![Hình 4.4](../06_figures/hinh-4-3-premium-dau-vao-vs-loi-3y.png)

Hình 4.4: Premium tại ngày mở lệnh với lãi ròng 3 năm (futures, carry 0%). Nguồn: `entry_premium_quintiles_3y.csv`.

#### 4.3.2. So sánh futures và CFD

Triển khai bằng CFD với financing 2,5%/năm (kịch bản giả định theo mặt bằng swap tham chiếu, cần đối chiếu
biểu phí nhà cung cấp cụ thể khi triển khai thật) làm tỉ lệ thắng sụp xuống 17,5% ở 3 năm và 8,6% ở 5 năm,
trung vị lỗ −2,64 và −4,64 triệu/lượng: thời gian càng dài, financing càng ăn mòn lợi thế premium. Đây là
kiểm định H4 — cùng một ý tưởng pair nhưng hai công cụ cho phân phối gần như ngược nhau ở kỳ dài.

Bằng chứng ở Mục 4.3 cho thấy quan hệ giữa premium đầu vào và lãi ròng mang tính phi tuyến theo nhóm: lợi thế tập trung ở ngũ phân vị thấp nhất, trong khi từ ngũ phân vị giữa trở lên tỉ lệ thắng dao động quanh một nửa. Khác biệt futures–CFD cũng không tuyến tính theo thời gian: financing cộng dồn theo năm làm khoảng cách nới rộng ở kỳ dài, thay vì một độ lệch cố định.

### 4.4. Kết quả mô hình kiểm định bổ trợ: thanh khoản ký quỹ

Về thanh khoản đường đi (H5): trong mô phỏng ký quỹ với ký quỹ ban đầu 8% giá trị danh nghĩa leg short và
ngưỡng duy trì 6% (không bổ sung tiền), 171/172 cửa sổ 3 năm (99,4%, lấy mẫu mỗi 21 ngày giao dịch) chạm
ngưỡng gọi ký quỹ trong hành trình. Con số này không đồng nghĩa "99,4% sẽ lỗ" — nhà đầu tư bổ sung ký quỹ
và giữ lệnh vẫn có thể kết thúc có lãi — nhưng nó bác bỏ hình dung "mở lệnh rồi quên như giữ vàng vật lý":
leg short đòi hỏi dòng tiền bổ sung đúng vào những lúc giá thế giới tăng vọt, tức lúc leg dài vật lý đang
lãi trên giấy nhưng không huy động tiền mặt được nếu không bán ứng.

**Bảng 4.5. Mô phỏng gọi ký quỹ leg short (cửa sổ 3 năm, lấy mẫu mỗi 21 ngày giao dịch)**

| Chỉ tiêu | Giá trị |
|---|---|
| Số cửa sổ mô phỏng | 172 |
| Số cửa sổ chạm ngưỡng duy trì 6% | 171 |
| Tỉ lệ chạm ngưỡng | 99,4% |
| Trung vị equity thấp nhất / danh nghĩa ban đầu | 0,056 |

Đánh giá khả năng dự báo: mô phỏng này không dự báo hướng giá; nó lượng hóa nhu cầu tiền mặt dọc đường đi. Một cửa sổ có thể kết thúc có lãi đầu-cuối nhưng vẫn bị ép đóng lệnh nếu nhà đầu tư không bổ sung ký quỹ, do đó khả năng thực hiện chiến lược phụ thuộc năng lực tài trợ của nhà đầu tư không kém phụ thuộc premium.

### 4.5. Kiểm định tính bền vững (Robustness Check)

#### 4.5.1. Thay thế biến đại diện đo lường

Premium được đo đồng thời theo % và theo tiền; cả hai đều dừng theo ADF (Bảng 4.2) và cho cùng kết luận về tính hồi phục. Lãi tiền của cặp lệnh dùng giá mua vào/bán ra thực tế của tiệm ở hai đầu kỳ thay vì giá mid lý tưởng, nên kết luận không phụ thuộc vào giả định giao dịch tại giá trung bình. Giá thế giới dùng GC front liên tục thay cho LBMA spot là giới hạn đã nêu ở Mục 5.3; các kịch bản carry ở dưới được dùng để bao phủ phần chênh spot–futures này thay vì một con số duy nhất.

#### 4.5.2. Thay đổi kịch bản chi phí và khung thời gian

Độ vững được đánh giá qua bốn trục ở Mục 3.3.3 và cho kết luận nhất quán về dấu của mệnh đề chính. Thứ nhất, thay đổi carry từ hưởng lợi 1%/năm sang tốn phí 1%/năm làm tỉ lệ thắng 3 năm dao động 90,9% → 67,2% → 41,9%: kết quả nhạy với đường cong futures nhưng không kịch bản nào cho tỉ lệ thắng 100%. Thứ hai, thay triển khai bằng CFD financing 2,5%/năm làm tỉ lệ thắng sụt xuống 17,5% (3 năm) và 8,6% (5 năm). Thứ ba, mở rộng kỳ nắm giữ làm tỉ lệ thắng tăng (nhờ thời gian để premium hồi phục) nhưng vẫn để lại cửa sổ lỗ lớn ở 5 năm (thấp nhất −4,26 triệu VND/lượng với carry 0%). Thứ tư, phân nhóm theo premium đầu vào cho gradient đơn điệu tương đối: tỉ lệ thắng giảm khi premium đầu vào tăng. Mẫu kết quả đầy đủ ở `07_results/tables/pair_trade_by_horizon.csv` và `entry_premium_quintiles_3y.csv`.

### 4.6. Thảo luận kết quả nghiên cứu

Kết quả premium hồi phục-theo-chế độ và tỉ lệ thắng phụ thuộc kỳ nắm giữ nối văn hiến phòng hộ vàng
(Mục 2.2.1.1: đặc tính trú ẩn suy yếu theo horizon — Beckmann và cộng sự; Bredin và cộng sự) với lý thuyết
basis (Mục 2.3.1.2: lãi futures tách thành spot và roll/carry — Gorton, Hayashi & Rouwenhorst; Fama &
French): cặp lệnh không phải "sở hữu vàng an toàn" mà là vị thế nhận carry của đường cong cộng vị thế
trên premium nội địa. Mức độ dai dẳng và độ lớn chế độ của premium (âm năm 2020, hai chữ số năm 2026) là
hình ảnh thực nghiệm của giới hạn arbitrage (Mục 2.3.1.3: Gabaix và cộng sự; Brunnermeier & Pedersen) trong
thị trường có kiểm soát cung vàng nguyên liệu và hai hạ tầng giao dịch không liên thông. Trường hợp Việt
Nam của Le Long và cộng sự (2013) về phòng hộ lạm phát cần được đọc lại sau tách premium: phần "phòng hộ"
quan sát được trên giá trong nước một phần là phần premium/chế độ, không phải thuộc tính thuần của kim
loại.

---

---

## CHƯƠNG 5: KẾT LUẬN VÀ HÀM Ý CHÍNH SÁCH

### 5.1. Kết luận nghiên cứu và trả lời các giả thuyết

Trả lời câu hỏi chính: **Không, cặp lệnh mua giữ vàng 9999 Việt Nam và short vàng thế giới tương đương
không luôn lãi trong dài hạn** — ở bất kỳ kỳ nắm giữ hữu hạn nào xét trong dữ liệu 2015–2026 đều tồn tại
tỉ trọng lớn cửa sổ lỗ sau chi phí (futures carry 0%: lỗ ở 77,8% cửa sổ 1 tháng, 54,7% ở 1 năm, 32,8% ở
3 năm và 18,2% ở 5 năm). Năm giả thuyết: H1 được ủng hộ theo dạng hồi phục-theo-chế độ (ADF bác bỏ nghiệm
đơn vị; trung vị premium theo năm dao động −0,09% đến 10,67%). H2 đúng về cấu trúc: dấu lãi trùng dấu biến
động premium (đã hiệu chỉnh chênh mua–bán), không trùng xu hướng giá vàng — bằng chứng là tiền đề giá VN
tăng 100% ở cửa sổ đầu-cuối 5 năm trong mẫu vẫn đi cùng tỉ lệ thắng của cặp lệnh chỉ 81,8%. H3 được ủng
hủ: chi phí (đặc biệt chênh mua–bán hai đầu và carry bất lợi) biến các cửa sổ premium đi ngang thành lỗ
trung vị ở kỳ ngắn, và hòa vốn đòi premium cuối kỳ vượt premium đầu kỳ đúng bằng tổng chi phí quy đổi.
H4 được ủng hộ mạnh: cùng ý tưởng, futures carry 0% thắng 67,2% ở 3 năm trong khi CFD financing 2,5%/năm
chỉ thắng 17,5%. H5 được ủng hộ như một rủi ro thanh khoản riêng: 99,4% cửa sổ 3 năm chạm ngưỡng ký quỹ
duy trì nếu không bổ sung tiền.

Điểm thực tiễn quan trọng nhất không nằm ở trung bình mẫu mà ở điều kiện đầu vào: mở lệnh khi premium
9999 thấp (ngũ phân vị dưới: dưới ~0,8%) cho tỉ lệ thắng 3 năm 94,5% trong mẫu lịch sử, trong khi mở lệnh
khi premium cao cho tỉ lệ thắng dưới một nửa. Hàm ý đảo ngược trực giác ban đầu: phần "ổn định tăng" của
giá trong nước không phải nguồn lãi của cặp lệnh; nguồn lãi, khi có, là việc mua chênh lệch lúc nó rẻ và
bán lúc nó đắt hơn — một giao dịch kỳ vọng premium, với mọi rủi ro kỳ vọng đi kèm.

**Bảng 5.1. Tổng hợp kiểm định giả thuyết**

| Giả thuyết | Nội dung tóm tắt | Kết luận |
|---|---|---|
| H1 | Premium hồi phục theo chế độ, không tăng đơn điệu | Ủng hộ (ADF t = −6,29; trung vị năm −0,09% đến 10,67%) |
| H2 | Lãi gộp trùng dấu biến động premium (hiệu chỉnh chênh mua–bán) | Ủng hộ về cấu trúc |
| H3 | Sau chi phí, không kỳ hữu hạn nào thắng 100%; hòa vốn phụ thuộc premium đầu vào | Ủng hộ (thắng 81,8% ở 5 năm với carry 0%) |
| H4 | Futures và CFD cho phân phối lãi khác hệ thống | Ủng hộ mạnh (thắng 3 năm: futures 67,2% so với CFD 17,5%) |
| H5 | Rủi ro margin call trên đường đi tách biệt lãi đầu-cuối | Ủng hộ (99,4% cửa sổ 3 năm chạm ngưỡng duy trì) |

### 5.2. Hàm ý chính sách và quản trị

#### 5.2.1. Đối với cơ quan quản lý nhà nước / hoạch định chính sách

(1) **Premium là biến chính sách, không phải "lỗi định giá" thuần túy:** premium 9999 dao động theo chế
độ năm (trung vị −0,09% năm 2020 đến 10,67% năm 2026) trong khi cơ chế cung vàng nguyên liệu bị quản lý;
bất kỳ sửa đổi nào về giấy phép sản xuất/nhập khẩu vàng đều là cú sốc chế độ có thể nén premium nhanh —
cần lượng hóa trước tác động phân phối lên người tích trữ đã mua ở premium cao và công bố lộ trình chuyển
đổi, thay vì để thị trường tự khám phá qua giá. (2) **Minh bạch giá bán lẻ ngoài SJC:** công bố chuỗi giá
tham chiếu độc lập cho vàng 9999 ngoài chợ, chuẩn hóa hiển thị chênh mua–bán và chính sách thu mua/ép
tuổi vàng của tiệm; đây là thông tin người tích trữ cần để tự tính điểm hòa vốn như ở 4.4. (3) **Can thiệp
cung phải đánh giá theo từng loại vàng:** hiệu ứng lên premium được đo riêng cho SJC và cho 9999 ngoài
chợ, vì hai phân khúc có tính thay thế không hoàn hảo; truyền thông tách bạch mục tiêu chống vàng hóa
khỏi kỳ vọng biến động giá. (4) **Hoàn thiện hành lang pháp lý cho phòng hộ hợp pháp:** hướng dẫn rõ cho
cá nhân về tiếp cận phái sinh vàng trong khuôn khổ quản lý ngoại hối và nghĩa vụ thuế, để nhu cầu phòng
hộ (kể cả nhu cầu đối với cặp lệnh cơ sở như đề tài này) không bị đẩy sang kênh không chính thức khó giám
sát.

#### 5.2.2. Đối với doanh nghiệp kinh doanh vàng và định chế cung cấp dịch vụ giao dịch

Đối với đơn vị bán lẻ vàng, kết quả về chênh mua–bán cho thấy minh bạch tại điểm bán là biến quản trị có tác động tiền trực tiếp đến người tích trữ: công bố đồng thời giá mua vào/bán ra, hàm lượng và chính sách thu mua lại đối với hàng không phải của chính đơn vị sẽ giảm rủi ro ép giá và tăng tính so sánh được của premium giữa các tiệm. Đối với nhà cung cấp dịch vụ phái sinh/CFD, yêu cầu quản trị tối thiểu gồm công bố financing/swap theo tỷ lệ năm rõ ràng, mô phỏng số tiền ký quỹ bổ sung trong các kịch bản giá tăng vọt, và cảnh báo rằng lợi nhuận đầu-cuối dương vẫn có thể không thực hiện được nếu tài khoản bị ép đóng lệnh — ba điểm này suy ra trực tiếp từ các kịch bản chi phí và mô phỏng ký quỹ ở Mục 4.4.

#### 5.2.3. Đối với nhà đầu tư và các chủ thể tham gia thị trường

(1) **Điều kiện vào lệnh là premium, không phải xu hướng vàng.** Trong mẫu, mở lệnh 3 năm khi premium
thuộc ngũ phân vị thấp (dưới ~0,8% so với giá thế giới quy đổi) thắng 94,5% số cửa sổ; ở ngũ phân vị cao
nhất chỉ 46,4% và trung vị lỗ. Với mức premium trung vị năm 2025–2026 ở 9–11% — vùng chưa có tiền lệ dài
hạn cho kỳ 3 năm — cơ chế hồi phục của H1 cho dự báo bất lợi, không phải tín hiệu "vàng VN vẫn tăng nên
cặp lệnh an toàn". (2) **Chốt ngân sách chi phí trước khi vào lệnh:** chênh mua–bán hai đầu tại tiệm (đã
nằm trong giá mua/bán thực tế của mô phỏng; ở kỳ 1 tháng đã đủ làm trung vị lỗ −0,60 triệu/lượng ngay cả
với carry 0%), phí roll/swap theo năm — kịch bản carry bất lợi 1%/năm làm tỉ lệ thắng 5 năm rơi từ 81,8%
xuống 37,7%, và financing CFD 2,5%/năm làm tỉ lệ thắng 3 năm còn 17,5% — cộng phần vốn khóa toàn bộ cho
leg vật lý. Nhà đầu tư giữ lệnh qua CFD dài hạn vì "chờ premium hồi phục" đang trả phí chờ đợi rất đắt.
(3) **Chuẩn bị dòng tiền cho margin call như một chi phí bắt buộc:** 99,4% cửa sổ 3 năm chạm ngưỡng duy
trì (ký quỹ ban đầu 8%, duy trì 6%, không bổ sung tiền) trong mô phỏng; cần vòng đệm tiền mặt tách riêng
khỏi tiền mua vàng vật lý để không bị ép đóng leg short đúng lúc giá thế giới tăng vọt. (4) **Rà soát
pháp lý và thuế** việc mở tài khoản/phái sinh nước ngoài trước khi triển khai (kiểm soát ngoại hối của
Việt Nam); tiện ích an tâm và giá trị tâm linh của việc nắm giữ vàng vật lý nên được ghi nhận như một
lợi ích tiêu dùng riêng — chính đáng — chứ không nhập vào kỳ vọng lãi tiền tệ của cặp lệnh.

### 5.3. Hạn chế của nghiên cứu và hướng phát triển

Thứ nhất, chuỗi 9999 dùng nhẫn trơn PNJ làm đại diện "vàng ngoài chợ": đây là sản phẩm có thương hiệu và
chuỗi bán lẻ lớn, premium/chênh mua–bán của tiệm nhỏ địa phương có thể khác; mẫu vẫn nằm trong lớp vàng
9999 không phải SJC mà câu hỏi đặt ra, nhưng ngoại suy sang mọi tiệm cần thận trọng. Thứ hai, giá thế
giới quy đổi dùng GC front liên tục của Yahoo Finance thay cho LBMA spot: chênh spot–futures (carry của
đường cong) nằm lẫn trong premium đo được, và chuỗi front liên tục chứa các bước nối kỳ hạn; đây là lý do
các kịch bản carry được trình bày theo dải nhạy thay vì một con số duy nhất. Thứ ba, chi phí CFD 2,5%/năm
và lưu giữ 0,1%/năm là kịch bản giả định có ghi rõ, không phải biểu phí quan sát của một nhà cung cấp cụ
thể tại một ngày cụ thể. Thứ tư, cửa sổ mở lệnh cho kỳ 3–5 năm kết thúc tương ứng khoảng 2021–2023, nên
chế độ premium cực đoan 2025–2026 chưa có kết quả đầu-cuối dài hạn tương ứng (chỉ có trong phân phối
premium). Thứ năm, mô phỏng ký quỹ giả định không bổ sung tiền và ngưỡng cố định; hành vi bổ sung ký quỹ
thực tế sẽ thay đổi tỉ lệ "bị ép đóng lệnh" nhưng không thay đổi nhu cầu dòng tiền. Hướng mở rộng: nối
thêm chuỗi 9999 của tiệm độc lập để đo premium mặt cắt; mô hình hóa kỳ vọng premium theo tin chính sách
cung vàng; và lượng hóa tiện ích phi tài chính (an tâm, giá trị văn hóa/tâm linh) bằng khảo sát hộ gia
đình trong một đề tài kế tiếp.

---

---

## TÀI LIỆU THAM KHẢO

Toàn bộ 55 nghiên cứu đã kiểm chứng nằm trong bảng chỉ điểm kèm theo (`02_literature/literature-50.csv`,
đối chiếu OpenAlex ngày 15/12/2026). Dưới đây liệt kê các nghiên cứu được trích dẫn trực tiếp trong bài
(theo thứ tự xuất hiện); định dạng APA rút gọn, sẽ chuẩn hóa theo văn bản UEH khi đối chiếu.

Adrangi, B., Chatrath, A., & Raffiee, K. (2003). Economic activity, inflation, and hedging: The case of gold and silver investments. Journal of Wealth Management. https://doi.org/10.3905/jwm.2003.320482

Apergis, N., Cooray, A. V., Khraief, N., & Apergis, I. (2018). Do gold prices respond to real interest rates? Evidence from the Bayesian Markov Switching VECM model. Journal of International Financial Markets, Institutions and Money. https://doi.org/10.1016/j.intfin.2018.12.014

Bampinas, G., & Panagiotidis, T. (2015). Are gold and silver a hedge against inflation? A two century perspective. International Review of Financial Analysis. https://doi.org/10.1016/j.irfa.2015.02.007

Beckmann, J., & Czudaj, R. (2012). Gold as an inflation hedge in a time-varying coefficient framework. The North American Journal of Economics and Finance. https://doi.org/10.1016/j.najef.2012.10.007

Beckmann, J., Berger, T., & Czudaj, R. (2014). Does gold act as a hedge or a safe haven for stocks? A smooth transition approach. Economic Modelling. https://doi.org/10.1016/j.econmod.2014.10.044

Bhanot, K., & Guo, L. (2011). Types of liquidity and limits to arbitrage — the case of credit default swaps. Journal of Futures Markets. 32(4), 301-329. https://doi.org/10.1002/fut.20518

Bialkowski, J. P., Bohl, M. T., Stephan, P. M., & Wisniewski, T. P. (2014). The gold price in times of crisis. International Review of Financial Analysis. 41, 329-339. https://doi.org/10.1016/j.irfa.2014.07.001

Bianchi, R. J., Fan, J. H., Miffre, J., & Zhang, T. (2023). Exploiting the dynamics of commodity futures curves. Journal of Banking & Finance. 154, 106965. https://doi.org/10.1016/j.jbankfin.2023.106965

Bilgin, M. H., Gözgör, G., Lau, C. K. M., & Sheng, X. (2018). The effects of uncertainty measures on the price of gold. International Review of Financial Analysis. https://doi.org/10.1016/j.irfa.2018.03.009

Bredin, D., Conlon, T., & Potì, V. (2015). Does gold glitter in the long-run? Gold as a hedge and safe haven across time and investment horizon. International Review of Financial Analysis. https://doi.org/10.1016/j.irfa.2015.01.010

Brooks, C., Prokopczuk, M., & Wu, Y. (2013). Commodity futures prices: More evidence on forecast power, risk premia and the theory of storage. Quarterly Review of Economics and Finance. https://doi.org/10.1016/j.qref.2013.01.003

Brunnermeier, M. K., & Pedersen, L. H. (2009). Market liquidity and funding liquidity. Review of Financial Studies. 22(6), 2201-2238. https://doi.org/10.1093/rfs/hhn098

Caporin, M., Ranaldo, A., & Velo, G. G. (2014). Precious metals under the microscope: A high-frequency analysis. Quantitative Finance. https://doi.org/10.1080/14697688.2014.947313

Carter, C. A. (1999). Commodity futures markets: A survey. Australian Journal of Agricultural and Resource Economics. https://doi.org/10.1111/1467-8489.00077

Casassus, J., Liu, P., & Tang, K. (2013). Economic linkages, relative scarcity, and commodity futures returns. Review of Financial Studies. https://doi.org/10.1093/rfs/hhs127

Chirwa, T. G., & Odhiambo, N. M. (2020). Determinants of gold price movements: An empirical investigation in the presence of multiple structural breaks. Resources Policy. 69, 101818. https://doi.org/10.1016/j.resourpol.2020.101818

Chua, J. H., & Woodward, R. S. (1982). Gold as an inflation hedge: A comparative study of six major industrial countries. Journal of Business Finance & Accounting. 9(2), 191-197. https://doi.org/10.1111/j.1468-5957.1982.tb00985.x

Ciner, C., Gurdgiev, C., & Lucey, B. M. (2013). Hedges and safe havens: An examination of stocks, bonds, gold, oil and exchange rates. International Review of Financial Analysis. 29, 202-211. https://doi.org/10.1016/j.irfa.2012.12.001

Dempster, N., & Artigas, J. C. (2010). Gold: Inflation hedge and long-term strategic asset. Journal of Wealth Management. https://doi.org/10.3905/jwm.2010.13.2.069

Dewally, M., Ederington, L. H., & Fernando, C. S. (2013). Determinants of trader profits in commodity futures markets. Review of Financial Studies. https://doi.org/10.1093/rfs/hht048

Fama, E. F., & French, K. R. (1987). Commodity futures prices: Some evidence on forecast power, premiums, and the theory of storage. Journal of Business. https://doi.org/10.1086/296385

Fernández-Pérez, A., Frijns, B., Fuertes, A.-M., & Miffre, J. (2017). The skewness of commodity futures returns. Journal of Banking & Finance. 86, 143-158. https://doi.org/10.1016/j.jbankfin.2017.06.015

Fernández-Pérez, A., Fuertes, A.-M., & Miffre, J. (2025). Does speculation in futures markets improve commodity hedging decisions? Management Science. https://doi.org/10.1287/mnsc.2024.04940

Gabaix, X., Krishnamurthy, A., & Vigneron, O. (2007). Limits of arbitrage: Theory and evidence from the mortgage-backed securities market. Journal of Finance. https://doi.org/10.1111/j.1540-6261.2007.01217.x

Geman, H., & Smith, W. O. (2012). Theory of storage, inventory and volatility in the LME base metals. Resources Policy. https://doi.org/10.1016/j.resourpol.2012.06.014

Ghosh, D. K., Levin, E. J., Macmillan, P., & Wright, R. E. (2004). Gold as an inflation hedge? Studies in Economics and Finance. https://doi.org/10.1108/eb043380

Gorton, G., Hayashi, F., & Rouwenhorst, K. G. (2013). The fundamentals of commodity futures returns. Review of Finance. https://doi.org/10.1093/rof/rfs019

Gorton, G., & Rouwenhorst, K. G. (2006). Facts and fantasies about commodity futures. CFA Digest. https://doi.org/10.2469/dig.v36.n3.4235

Hoàng, T. H. V., Lahiani, A., & Heller, D. (2016). Is gold a hedge against inflation? New evidence from a nonlinear ARDL approach. Economic Modelling. 54, 54-66. https://doi.org/10.1016/j.econmod.2015.12.013

Ibrahim, M. H. (2012). Financial market risk and gold investment in an emerging market: The case of Malaysia. International Journal of Islamic and Middle Eastern Finance and Management. https://doi.org/10.1108/17538391211216802

Irwin, S. H., & Sanders, D. R. (2011). Index funds, financialization, and commodity futures markets. Applied Economic Perspectives and Policy. https://doi.org/10.1093/aepp/ppq032

Jiang, Y., Kellard, N., & Liu, X. (2020). Night trading and market quality: Evidence from Chinese and US precious metal futures markets. Journal of Futures Markets. https://doi.org/10.1002/fut.22147

Le Long, H., De Ceuster, M. J. K., Annaert, J., & Amonhaemanon, D. (2013). Gold as a hedge against inflation: The Vietnamese case. Procedia Economics and Finance. 5, 502-511. https://doi.org/10.1016/S2212-5671(13)00059-2

Lucey, B. M., & O'Connor, F. A. (2013). Do bubbles occur in the gold price? An investigation of gold lease rates and Markov switching models. Borsa Istanbul Review. 13(3), 53-63. https://doi.org/10.1016/j.bir.2013.10.008

Salisu, A. A., Raheem, I. D., & Ndako, U. B. (2020). The inflation hedging properties of gold, stocks and real estate: A comparative analysis. Resources Policy. https://doi.org/10.1016/j.resourpol.2020.101605

Symeonidis, L., Prokopczuk, M., Brooks, C., & Lazar, E. (2012). Futures basis, inventory and commodity price volatility: An empirical analysis. Economic Modelling. https://doi.org/10.1016/j.econmod.2012.07.016

Taylor, N. J. (2016). Roll strategy efficiency in commodity futures markets. Journal of Commodity Markets. https://doi.org/10.1016/j.jcomm.2015.12.001

Tomek, W. G. (1997). Commodity futures prices as forecasts. Review of Agricultural Economics. 19(1), 23. https://doi.org/10.2307/1349677

Valadkhani, A., Nguyen, J., & Chiah, M. (2022). When is gold an effective hedge against inflation? Resources Policy. 79, 103009. https://doi.org/10.1016/j.resourpol.2022.103009

van Huellen, S. (2018). Too much of a good thing? Speculative effects on commodity futures curves. Journal of Financial Markets. 47, 100480. https://doi.org/10.1016/j.finmar.2018.12.001

van Huellen, S. (2019). Price discovery in commodity futures and cash markets with heterogeneous agents. Journal of International Money and Finance. https://doi.org/10.1016/j.jimonfin.2019.03.003

## PHỤ LỤC

**Phụ lục A.** Bảng chỉ điểm đầy đủ 55 nghiên cứu (`02_literature/literature-50.csv`).

**Phụ lục B.** Từ điển biến và sổ nguồn dữ liệu (`04_data/data-dictionary.md`, `04_data/sources.csv`).

**Phụ lục C.** Nhật ký gate và phê duyệt của đề tài (`00_admin/approvals.md`, `STATE.json`).

**Phụ lục D.** Bảng kết quả máy đọc được: `07_results/tables/premium_by_year.csv`, `pair_trade_by_horizon.csv`, `entry_premium_quintiles_3y.csv`.

