# Lộ trình học tập

Lộ trình 12 tuần, dựa trên sáu khối nội dung trong Quyết định 901 ([01](01-tong-quan-mon-hoc.md)) và các tài liệu đã thu thập ([07](07-tai-lieu-tham-khao.md), [08](08-tai-lieu-bac-thac-si.md)).

> **Giả định cần chỉnh.** Chưa có đề cương chi tiết và lịch của lớp. Thứ tự tuần, ngày bắt đầu và cách chấm điểm ở đây là **kế hoạch tự học**, không phải lịch chính thức. Khi giảng viên phát đề cương, giữ nội dung từng khối và xếp lại theo lịch đó.

## 1. Mục tiêu

Kết thúc lộ trình, bạn làm được năm việc:

1. Giải thích một nghiệp vụ đi qua kho, mua hàng, bán hàng và kế toán thế nào.
2. Chạy trọn quy trình mua, bán, sản xuất trên Odoo.
3. Vẽ quy trình hiện tại, đo điểm nghẽn, đề xuất quy trình mới có AI **đúng chỗ**.
4. Xây mô hình dữ liệu hình sao và dashboard từ dữ liệu ERP.
5. Đọc phản biện bài nghiên cứu và hoàn thành một tiểu luận có thực nghiệm.

## 2. Tổng quan

| Giai đoạn | Tuần | Trọng tâm | Sản phẩm |
|---|---|---|---|
| 1. Nền tảng | 1–3 | ERP, quy trình, MRP | Ba quy trình chạy được trên Odoo |
| 2. Quy trình | 4–6 | BPMN, tái cấu trúc, process mining | Bản đồ as-is, to-be; báo cáo khám phá log |
| 3. Dữ liệu và AI | 7–9 | BI, học máy, LLM | Dashboard; mô hình có baseline |
| 4. Tổng hợp | 10–12 | Triển khai, tiểu luận, ôn tập | Tiểu luận, slide |

**Thời lượng:** khoảng **8 giờ tự học mỗi tuần**, ngoài giờ lên lớp: 3 giờ đọc, 4 giờ thực hành, 1 giờ ghi chú và tự kiểm tra.

## 3. Chi tiết từng tuần

Cột "Bài báo" là bài đọc kỹ, ghi theo mẫu sáu dòng ở [08, mục 5](08-tai-lieu-bac-thac-si.md#5-cách-đọc-ở-bậc-thạc-sĩ).

### Giai đoạn 1. Nền tảng

| Tuần | Học | Bài báo | Thực hành |
|---|---|---|---|
| **1** | [02](02-nen-tang-erp.md); giáo trình Nguyễn Đình Thuân, chương 1 | Klaus et al. (2000) | Cài Odoo Community; tạo công ty, kho, 5 sản phẩm, 3 đối tác |
| **2** | [03](03-phan-he-va-quy-trinh.md), mục 1, 2, 5, 6; [10](10-quy-trinh-doanh-nghiep.md), mục 1–4; giáo trình, các chương về mua và bán | Strong & Volkoff (2010) | Chạy một vòng mua và một vòng bán; ghi lại tồn kho và hóa đơn sau **từng bước** |
| **3** | [03](03-phan-he-va-quy-trinh.md), mục 3, 4; sách Nguyễn Như Phong hoặc Kurbel, phần MRP | Lee et al. (1997) | Tự tính lại ví dụ MRP cái bàn, rồi nhập BOM vào Odoo và so kết quả |

**Mốc 1 (cuối tuần 3).** Không nhìn tài liệu: vẽ được luồng mua hàng kèm chứng từ và bút toán; tính đúng một bảng MRP hai cấp.

Lưu ý: Odoo Community không có đủ phần kế toán như bản Enterprise. Nếu không xem được bút toán, hãy tự định khoản trên giấy.

### Giai đoạn 2. Quy trình

| Tuần | Học | Bài báo | Thực hành |
|---|---|---|---|
| **4** | [13](13-bpm.md), mục 1–4; [10](10-quy-trinh-doanh-nghiep.md), mục 5, 6; [11](11-bpmn.md) | Dumas et al. (2023) | Vẽ BPMN **as-is** cho quy trình mua hàng của một đơn vị thật; tính hiệu suất chu trình |
| **5** | [04](04-bpm-bpr-va-ai.md), phần B; [12](12-so-do-va-dac-ta-quy-trinh.md); [13](13-bpm.md), mục 5–7; [14](14-bpms.md) | Reijers & Liman Mansar (2005) | Vẽ **to-be**, ghi rõ dùng quy tắc nào và thước đo nào xấu đi |
| **6** | [04](04-bpm-bpr-va-ai.md), phần C; *Process Mining Handbook*, các chương nhập môn | Berti et al. (2022) | Mở log BPI Challenge 2019 trên **mẫu nhỏ**; tìm các biến thể phổ biến và nút thắt |

**Mốc 2 (cuối tuần 6).** Có báo cáo 2 trang về log và **chốt hướng tiểu luận**. Không đổi hướng sau mốc này.

### Giai đoạn 3. Dữ liệu và AI

| Tuần | Học | Bài báo | Thực hành |
|---|---|---|---|
| **7** | [05](05-bi-va-truc-quan-hoa.md) | Chaudhuri et al. (2011) | Lược đồ hình sao cho mua hàng; dashboard có 4 KPI |
| **8** | [04](04-bpm-bpr-va-ai.md), phần D | Teinemaa et al. (2019) | Baseline quy tắc và một mô hình đơn giản; chia **theo thời gian** |
| **9** | [04](04-bpm-bpr-va-ai.md), mục D.3, D.4 | Ranasinghe & Gide (2026); lướt Vidgof et al. (2023) | Phân tích lỗi, kiểm tra rò rỉ dữ liệu, quy kết quả ra chi phí nghiệp vụ |

**Mốc 3 (cuối tuần 9).** Có một bảng kết quả so mô hình với baseline, chạy lại được từ đầu. Mô hình thua baseline vẫn là kết quả hợp lệ nếu giải thích được.

### Giai đoạn 4. Tổng hợp

| Tuần | Học | Bài báo | Thực hành |
|---|---|---|---|
| **10** | [06](06-trien-khai-erp.md) | Ram & Corkindale (2014); Ngụy & Phạm (2013) | Viết phần tổng quan và phương pháp |
| **11** | Đọc lại tài liệu của phần mình viết | Bài gần nhất với tiểu luận | Hoàn thành bản nháp; nhờ một người đọc phản biện |
| **12** | Câu hỏi tự ôn của 02–06 và 10 | Không đọc bài mới | Sửa bản cuối, làm slide, tập trình bày |

**Mốc 4 (cuối tuần 12).** Tiểu luận hoàn chỉnh; trả lời được mọi câu hỏi tự ôn mà không mở tài liệu.

## 4. Tiểu luận chạy song song

Mặc định theo **H1** ([08, mục 6](08-tai-lieu-bac-thac-si.md#6-gợi-ý-hướng-tiểu-luận)): phát hiện sai lệch và dự đoán trễ trong quy trình mua hàng.

| Tuần | Việc | Dừng lại khi |
|---|---|---|
| 1–3 | Ghi ý tưởng, chưa chọn | Có 3 câu hỏi khả dĩ |
| 4–6 | **Tra tính mới**, thử dữ liệu | Chốt một câu hỏi, một thước đo |
| 7–9 | Thực nghiệm | Có bảng kết quả |
| 10–12 | Viết | Nộp |

Hai điều phải định nghĩa **trước khi chạy mô hình**: "trễ" là so với mốc nào, và dự đoán tại **thời điểm nào** của quy trình. Thiếu hai điều này thì rất dễ rò rỉ dữ liệu.

**Phương án lùi:** nếu cuối tuần 7 chưa xử lý được log, bỏ phần dự đoán và chỉ làm khám phá, kiểm tra tuân thủ và dashboard.

## 5. Lịch mẫu

Giả sử bắt đầu ngày **28/12/2026** và nghỉ hai tuần quanh Tết Đinh Mùi (mùng 1 là 06/02/2027):

| Tuần | Bắt đầu thứ Hai | | Tuần | Bắt đầu thứ Hai |
|---|---|---|---|---|
| 1 | 28/12/2026 | | 7 | 22/02/2027 |
| 2 | 04/01/2027 | | 8 | 01/03/2027 |
| 3 | 11/01/2027 (Mốc 1) | | 9 | 08/03/2027 (Mốc 3) |
| 4 | 18/01/2027 | | 10 | 15/03/2027 |
| 5 | 25/01/2027 | | 11 | 22/03/2027 |
| *Nghỉ* | 01/02 và 08/02/2027 | | 12 | 29/03/2027 (Mốc 4) |
| 6 | 15/02/2027 (Mốc 2) | | | |

## 6. Điều chỉnh theo nền tảng

| Bạn đã vững | Rút ngắn | Dồn thời gian vào |
|---|---|---|
| Lập trình, học máy | Tuần 8 | Tuần 2–3: nghiệp vụ và kế toán thường là chỗ yếu |
| Kế toán, quản trị | Tuần 2 | Tuần 6–9: SQL, Python, đánh giá mô hình |
| Đã dùng ERP khi đi làm | Tuần 1–2 | Tuần 4–5: lấy quy trình thật ở công ty (ẩn thông tin nhạy cảm) |

**Chỉ còn 4 tuần?** Tuần 1: 02 và 03. Tuần 2: 04. Tuần 3: 05 và 06. Tuần 4: tiểu luận dạng phân tích quy trình. Chỉ đọc sáu tài liệu ưu tiên ở [08, mục 1](08-tai-lieu-bac-thac-si.md#1-đọc-gì-trước).

## 7. Việc cần làm ngay

- [ ] Xin đề cương chi tiết: lịch, tỷ lệ điểm, phần mềm thực hành (Odoo hay SAP).
- [ ] Mượn hai giáo trình ở thư viện UIT hoặc Thư viện Trung tâm ĐHQG-HCM.
- [ ] Thử tài khoản thư viện với bài Strong & Volkoff (2010).
- [ ] Cài Odoo Community.
- [ ] Hỏi giảng viên: tiểu luận làm cá nhân hay nhóm, có bắt buộc thực nghiệm không.
