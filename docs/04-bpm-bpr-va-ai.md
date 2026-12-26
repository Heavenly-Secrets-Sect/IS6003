# Quy trình nghiệp vụ, tái cấu trúc và ứng dụng AI

Đây là phần làm IS6003 khác môn ERP bậc đại học: tái cấu trúc quy trình **theo hướng ứng dụng AI**.

## A. Quản lý quy trình nghiệp vụ (BPM)

Bản đầy đủ: [13](13-bpm.md).

**Quy trình nghiệp vụ** là chuỗi hoạt động có đầu vào, đầu ra, và tạo giá trị cho khách hàng (nội bộ hoặc bên ngoài).

Vòng đời BPM (Dumas et al., 2018): nhận diện → khám phá (**as-is**) → phân tích → thiết kế lại (**to-be**) → triển khai → giám sát, rồi lặp lại.

### Ký hiệu BPMN cần nhớ

Bảng đầy đủ, sơ đồ mẫu và bài tập: [11](11-bpmn.md).

| Ký hiệu | Ý nghĩa |
|---|---|
| Hình tròn | Sự kiện (viền mảnh: bắt đầu; viền đậm: kết thúc) |
| Chữ nhật bo góc | Hoạt động |
| Hình thoi × | XOR: đi đúng một nhánh |
| Hình thoi + | AND: đi mọi nhánh song song |
| Pool, lane | Tổ chức, vai trò |
| Mũi tên liền / đứt | Luồng tuần tự / thông điệp giữa các pool |

### Bốn thước đo

Thời gian, chi phí, chất lượng, linh hoạt. Cải thiện một thước đo thường làm xấu thước đo khác (**devil's quadrangle**).

- **Hiệu suất chu trình** = thời gian xử lý thật / tổng thời gian. Ví dụ duyệt PO mất 5 ngày làm việc (40 giờ), xử lý thật 1 giờ: 1/40 = **2,5%**. Cần giảm thời gian chờ, không phải làm nhanh hơn.
- **Định luật Little:** WIP = tốc độ đến × thời gian chu trình. Có 20 đơn/ngày và chu trình 5 ngày thì luôn có khoảng **100** đơn dở dang.

## B. Tái cấu trúc quy trình (BPR)

Hammer (1990): đừng tự động hóa quy trình tồi, hãy **thiết kế lại** nó.

| | Cải tiến liên tục (Kaizen) | BPR |
|---|---|---|
| Mức thay đổi | Từng bước | Triệt để |
| Khởi đầu | Quy trình hiện tại | Có thể từ trang trắng |
| Rủi ro | Thấp | Cao |

### Quy tắc thiết kế lại hay dùng

Chọn từ tổng hợp của Reijers & Liman Mansar (2005):

| Quy tắc | Ví dụ trong P2P |
|---|---|
| Loại bỏ bước | Bỏ duyệt cho đơn dưới hạn mức |
| Gộp bước | Một người làm trọn một hồ sơ |
| Song song hóa | Kiểm ngân sách và kiểm nhà cung cấp cùng lúc |
| Xử lý theo ngoại lệ | Chỉ người xem các hóa đơn lệch |
| Phân luồng | Đơn thường đi nhanh, đơn rủi ro đi kỹ |
| Tự động hóa | Đọc hóa đơn điện tử, đối chiếu ba bên |

### Fit-gap khi gắn với ERP

Với mỗi yêu cầu, xác định ERP chuẩn đáp ứng đến đâu rồi chọn: theo chuẩn, cấu hình, mở rộng, hoặc xử lý ngoài hệ thống. Soh et al. (2000) cho thấy độ lệch thường đến từ **khác biệt về pháp luật, ngành và văn hóa**, rất đáng chú ý khi đưa ERP nước ngoài vào Việt Nam.

## C. Khai phá quy trình (process mining)

ERP ghi lại dấu vết của từng nghiệp vụ. Process mining dựng lại quy trình **thật sự diễn ra** từ dấu vết đó. Event log cần tối thiểu ba cột:

| Case ID | Hoạt động | Thời điểm |
|---|---|---|
| PO-001 | Tạo PO | 02/03 08:10 |
| PO-001 | Duyệt | 04/03 16:20 |
| PO-001 | Nhận hàng | 10/03 09:05 |

Ba dạng bài: **khám phá** (dựng mô hình từ log), **kiểm tra tuân thủ** (so log với quy trình chuẩn), **cải tiến** (tìm nút thắt). Xem van der Aalst (2016).

Dataset công khai phù hợp đồ án: **BPI Challenge 2019**, log quy trình mua hàng ([DOI](https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1)).

Bẫy: trong ERP, một PO có nhiều dòng, nhiều lần nhận và nhiều hóa đơn. Chọn case ID là PO hay dòng PO sẽ cho ra hai mô hình khác nhau.

## D. AI và học máy trong ERP

### D.1. Bài toán theo phân hệ

| Phân hệ | Bài toán | Loại học máy | Thước đo |
|---|---|---|---|
| Bán hàng, kho | Dự báo nhu cầu | Chuỗi thời gian, hồi quy | WAPE, MASE; chi phí tồn kho |
| Mua hàng | Hóa đơn bất thường | Phát hiện bất thường | Precision@k, PR-AUC |
| Mua hàng, bán hàng | Đơn có trễ không | Phân loại (predictive monitoring) | AUC, độ sớm của cảnh báo |
| Kế toán | Đọc chứng từ, gợi ý tài khoản | NLP, phân loại | Độ chính xác theo trường |
| Sản xuất | Bảo trì dự đoán | Phân loại, thời gian sống | Recall, thời gian dừng máy |
| Toàn hệ thống | Hỏi dữ liệu bằng ngôn ngữ tự nhiên | LLM (RAG, text-to-SQL) | Tỷ lệ câu trả lời đúng |

Tổng quan: Jawad & Balázs (2024); Ranasinghe & Gide (2026).

### D.2. Quy trình làm một bài toán

1. Xác định **quyết định** sẽ thay đổi nhờ dự đoán. Không có quyết định thì không cần mô hình.
2. Lập baseline đơn giản: quy tắc hiện hành, naive theo mùa.
3. Chia dữ liệu **theo thời gian**, không trộn ngẫu nhiên.
4. Đánh giá bằng thước đo kỹ thuật **và** chi phí nghiệp vụ.
5. Thử nghiệm song song với quy trình cũ, rồi theo dõi drift.

### D.3. Bẫy thường gặp

- **Rò rỉ dữ liệu:** dùng trường chỉ có sau sự kiện (ngày nhận thực tế) để dự đoán giao trễ.
- **Mất cân bằng:** nếu 1% hóa đơn gian lận, mô hình luôn đoán "bình thường" vẫn đạt accuracy 99%.
- **Nhãn thiên lệch:** chỉ các hóa đơn từng bị kiểm tra mới có nhãn.
- **Doanh số khác nhu cầu:** hết hàng thì doanh số bằng 0, nhưng nhu cầu không bằng 0.
- **LLM và quyền truy cập:** trợ lý phải tuân theo đúng quyền của người hỏi trong ERP. Thao tác ghi sổ cần người duyệt.

### D.4. Ví dụ tái cấu trúc có AI: xử lý hóa đơn

| Bước | As-is | To-be |
|---|---|---|
| Nhập liệu | Kế toán gõ tay | Đọc trực tiếp hóa đơn điện tử; OCR cho bản giấy |
| Đối chiếu | So thủ công | Đối chiếu ba bên bằng **quy tắc** |
| Hóa đơn lệch | Xếp hàng chung | Mô hình chấm điểm rủi ro, xếp thứ tự ưu tiên |
| Phê duyệt | Mọi hóa đơn qua quản lý | Khớp thì tự động; lệch hoặc rủi ro cao thì người duyệt |

Bước nào quy tắc làm đúng tuyệt đối thì dùng quy tắc. AI chỉ dùng ở chỗ cần phán đoán.

## E. Câu hỏi tự ôn

1. Vẽ BPMN as-is và to-be cho quy trình duyệt mua hàng của một đơn vị bạn biết.
2. Tự động hóa toàn bộ bước duyệt làm tốt và làm xấu thước đo nào?
3. Nêu ba trường gây rò rỉ dữ liệu khi dự đoán đơn mua trễ.
4. Khi nào nên dùng quy tắc thay cho học máy?
