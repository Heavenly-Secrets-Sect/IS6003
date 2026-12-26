# Quy trình doanh nghiệp

Tài liệu này trả lời ba câu hỏi: doanh nghiệp có những quy trình nào, chúng nối với nhau ra sao, và làm thế nào để khảo sát một quy trình thật. Chi tiết chứng từ, bút toán ở [03](03-phan-he-va-quy-trinh.md); tái cấu trúc và AI ở [04](04-bpm-bpr-va-ai.md); BPMN ở [11](11-bpmn.md); các loại sơ đồ và bản đặc tả ở [12](12-so-do-va-dac-ta-quy-trinh.md).

Các tình huống và số liệu là **tự đặt** để minh họa.

## 1. Chức năng và quy trình

| | Chức năng (phòng ban) | Quy trình |
|---|---|---|
| Nhìn theo | Chiều dọc: ai quản lý ai | Chiều ngang: việc đi từ đầu đến cuối |
| Ví dụ | Phòng mua hàng, phòng kế toán | Từ nhu cầu mua đến trả tiền |
| Mục tiêu | Tối ưu trong phòng | Kết quả cho khách hàng |
| Câu hỏi | "Phòng tôi làm gì?" | "Ai chờ ai, và vì sao?" |

Phần lớn sự chậm trễ nằm ở **điểm bàn giao** giữa các phòng, nơi không ai chịu trách nhiệm toàn tuyến. Vì vậy mỗi quy trình cần một **chủ quy trình** (process owner).

## 2. Bản đồ quy trình

### 2.1. Ba nhóm

| Nhóm | Vai trò | Ví dụ |
|---|---|---|
| **Quản lý** | Định hướng, kiểm soát | Chiến lược, ngân sách, quản lý rủi ro |
| **Cốt lõi** | Trực tiếp tạo giá trị cho khách hàng | Phát triển sản phẩm, bán hàng, sản xuất, giao hàng |
| **Hỗ trợ** | Giúp quy trình cốt lõi chạy được | Mua hàng, nhân sự, kế toán, CNTT |

Cách phân nhóm phụ thuộc ngành: mua hàng là hỗ trợ ở công ty phần mềm, nhưng là cốt lõi ở chuỗi bán lẻ.

### 2.2. Các quy trình đầu cuối

| Quy trình | Từ → đến | Phân hệ ERP chính | KPI tiêu biểu |
|---|---|---|---|
| Lead-to-order | Khách tiềm năng → đơn hàng | CRM, bán hàng | Tỷ lệ chốt đơn |
| **Order-to-cash** (O2C) | Đơn hàng → thu tiền | Bán hàng, kho, kế toán | OTIF, DSO |
| **Procure-to-pay** (P2P) | Nhu cầu → trả tiền | Mua hàng, kho, kế toán | Thời gian duyệt, DPO |
| **Plan-to-produce** | Dự báo → thành phẩm | Sản xuất, kho | Tỷ lệ đúng kế hoạch, phế phẩm |
| **Record-to-report** (R2R) | Bút toán → báo cáo | Kế toán | Số ngày khóa sổ |
| Hire-to-retire | Tuyển dụng → nghỉ việc | Nhân sự | Thời gian tuyển, tỷ lệ nghỉ |
| Acquire-to-retire | Mua tài sản → thanh lý | Tài sản cố định | Mức sử dụng tài sản |
| Issue-to-resolution | Khiếu nại → xử lý xong | Dịch vụ, kho | Tỷ lệ giải quyết lần đầu |

### 2.3. Khung tham chiếu

- **APQC PCF:** danh mục quy trình đa ngành, 13 nhóm cấp cao nhất, phân cấp tới nhóm quy trình, quy trình, hoạt động, tác vụ ([giới thiệu][pcf]). Dùng để **không bỏ sót** khi lập bản đồ.
- **SCOR DS:** chuyên về chuỗi cung ứng, 7 quy trình: Orchestrate, Plan, Order, Source, Transform, Fulfill, Return ([ASCM][scor]).

Khung tham chiếu cho biết *nên có* gì, không cho biết doanh nghiệp *đang làm* thế nào.

## 3. Các quy trình nối với nhau thế nào

Tình huống: công ty nội thất nhận đơn **100 bàn**, trong kho có 30.

```text
[Bán hàng]  Đơn 100 bàn ─► kiểm tra tín dụng ─► kiểm tra tồn: có 30, thiếu 70
                                                        │
[Sản xuất]                         MRP: lệnh làm 70 bàn ◄┘
                                        │ thiếu chân bàn
[Mua hàng]            Đơn mua chân bàn ◄┘─► nhận hàng ─► hóa đơn ─► trả tiền
                                                 │
[Sản xuất]                    xuất vật tư ◄──────┘─► nhập kho 70 bàn
                                                          │
[Kho, bán hàng]             giao 100 bàn ◄────────────────┘─► hóa đơn ─► thu tiền
                                                                            │
[Kế toán]   mọi bước có giá trị tự động ghi sổ ─────────────► khóa sổ, báo cáo
```

Ba điều rút ra:

1. Một đơn hàng kích hoạt **bốn quy trình** (bán, sản xuất, mua, kế toán).
2. Một dữ liệu sai lan khắp chuỗi. Lead time chân bàn ghi 1 tuần thay vì 2 thì giao hàng trễ, dù mọi phòng đều làm đúng việc.
3. Tiền chi cho vật tư ra **trước** tiền bán hàng về. Khoảng cách này là chu kỳ tiền mặt ([05, mục B.3](05-bi-va-truc-quan-hoa.md#b3-kpi-theo-quy-trình)).

## 4. Biến thể và ngoại lệ

Luồng chuẩn (*happy path*) dễ vẽ. Phần khó, và là nơi ERP hay vướng, là ngoại lệ.

| Quy trình | Ngoại lệ hay gặp | Phải quyết định trước |
|---|---|---|
| P2P | Giao thiếu, giao thừa | Dung sai bao nhiêu phần trăm? |
| P2P | Hóa đơn lệch giá so với PO | Ai duyệt chênh lệch? |
| P2P | Mua gấp, có hàng rồi mới làm PO | Cho phép không, hạn mức nào? |
| O2C | Khách vượt hạn mức tín dụng | Chặn cứng hay cảnh báo? |
| O2C | Khách trả hàng | Nhập lại kho nào, hoàn tiền thế nào? |
| Sản xuất | Hết vật tư giữa chừng | Có vật tư thay thế không? |
| R2R | Chứng từ về sau khi khóa sổ | Ghi vào kỳ nào? |

Biến thể theo mô hình kinh doanh cũng làm thay đổi quy trình:

| Mô hình | Sản xuất khi | Hệ quả |
|---|---|---|
| Make-to-stock | Trước khi có đơn | Phụ thuộc dự báo, tồn thành phẩm cao |
| Assemble-to-order | Lắp ráp khi có đơn | Tồn bán thành phẩm |
| Make-to-order | Sau khi có đơn | Tồn thấp, giao lâu hơn |
| Engineer-to-order | Thiết kế riêng từng đơn | Quản lý như dự án |

## 5. Khảo sát một quy trình thật

1. **Chốt phạm vi:** sự kiện bắt đầu, kết thúc, ai là khách hàng.
2. **Thu thập từ ba nguồn:** phỏng vấn, quan sát tại chỗ, chứng từ hoặc log. Ba nguồn thường **mâu thuẫn**, và chỗ mâu thuẫn là phát hiện đáng giá.
3. **Vẽ as-is** đúng như đang làm, kể cả Excel và tin nhắn Zalo ngoài hệ thống.
4. **Đo:** thời gian xử lý, thời gian chờ, số lượng, tỷ lệ làm lại.
5. **Tìm nguyên nhân** (5 Whys, Pareto).
6. **Xác nhận** với người trực tiếp làm, không chỉ với quản lý.

### Câu hỏi phỏng vấn

- Việc này bắt đầu khi nào? Bạn nhận gì, từ ai?
- Lần gần nhất làm việc này diễn ra thế nào? (Hỏi ca cụ thể, tránh "thường thì".)
- Khi nào bạn phải chờ? Khi nào phải làm lại?
- Có file riêng nào ngoài hệ thống không? Vì sao cần nó?
- Nếu bạn nghỉ một tuần thì việc nào dừng?

### Phiếu mô tả quy trình

| Mục | Ví dụ: duyệt mua hàng |
|---|---|
| Chủ quy trình | Trưởng phòng mua hàng |
| Bắt đầu / kết thúc | Có yêu cầu mua / PO gửi nhà cung cấp |
| Đầu vào / đầu ra | Phiếu yêu cầu, ngân sách / PO |
| Quy tắc | Trên hạn mức thì giám đốc duyệt |
| KPI | Thời gian chu trình, tỷ lệ PO tạo sau khi nhận hàng |
| Hệ thống | ERP, email |

### Ma trận RACI

R: thực hiện. A: chịu trách nhiệm cuối cùng, **mỗi dòng một người**. C: được hỏi ý kiến. I: được thông báo.

| Bước | Người yêu cầu | Trưởng bộ phận | Mua hàng | Kế toán |
|---|---|---|---|---|
| Lập yêu cầu | R | A | I | |
| Kiểm tra ngân sách | I | A | | R |
| Chọn nhà cung cấp | C | I | R/A | |
| Đối chiếu, thanh toán | | I | C | R/A |

## 6. Ví dụ phân tích: duyệt mua hàng

**As-is**

| Bước | Xử lý (phút) | Chờ trước bước (giờ) |
|---|---:|---:|
| Lập yêu cầu | 15 | 4 |
| Trưởng phòng duyệt | 5 | 8 |
| Kiểm tra ngân sách | 10 | 8 |
| Xin ba báo giá | 60 | 16 |
| Giám đốc duyệt | 5 | 12 |
| Tạo PO | 15 | 2 |
| **Tổng** | **110** | **50** |

Thời gian chu trình = 50 + 110/60 ≈ **51,8 giờ làm việc**. Hiệu suất chu trình = 1,83 / 51,8 ≈ **3,5%**. Làm mỗi bước nhanh gấp đôi chỉ tiết kiệm chưa tới 1 giờ; vấn đề nằm ở thời gian chờ.

**To-be:** phân luồng. Hàng thường mua, dưới hạn mức, chọn từ danh mục đã ký giá khung thì bỏ bước báo giá và giám đốc duyệt; ERP tự kiểm ngân sách và tạo PO. Luồng nhanh còn 15 phút xử lý và 4 giờ chờ, tức **4,25 giờ**.

Nếu 70% đơn đi luồng nhanh: trung bình = 0,7 × 4,25 + 0,3 × 51,8 ≈ **18,5 giờ**, giảm khoảng **64%**.

**Đánh đổi:** ít người kiểm hơn. Bù bằng danh mục giá khung, chặn việc **tách nhỏ đơn** để né hạn mức, và hậu kiểm theo mẫu.

## 7. Đặc thù ở doanh nghiệp Việt Nam

Đây là các điểm cần **kiểm tra khi khảo sát**, dựa trên kinh nghiệm chung, không phải kết luận từ khảo sát của nhóm:

- Hóa đơn điện tử và chế độ kế toán riêng, cần bản địa hóa ERP ([03](03-phan-he-va-quy-trinh.md)).
- Phê duyệt qua tin nhắn hoặc miệng, hồ sơ hoàn thiện sau.
- Một người giữ nhiều vai ở doanh nghiệp nhỏ, khó phân tách nhiệm vụ. Bù bằng rà soát định kỳ của chủ doanh nghiệp.
- Dữ liệu song song giữa ERP và Excel.

## 8. Câu hỏi tự ôn

1. Một trường đại học có quy trình cốt lõi nào? Quy trình đầu cuối nào tương đương O2C?
2. Ở ví dụ mục 3, nếu kho ghi nhầm tồn 30 thành 130 thì từng phòng gặp hậu quả gì?
3. Tính lại mục 6 khi chỉ 40% đơn đi luồng nhanh.
4. Vì sao mỗi dòng RACI chỉ nên có một chữ A?
5. Chọn một quy trình ở nơi bạn làm hoặc học, điền phiếu mô tả và tìm hai ngoại lệ chưa có quy tắc.

[pcf]: https://www.apqc.org/process-frameworks
[scor]: https://www.ascm.org/corporate-solutions/standards-tools/scor-ds/
