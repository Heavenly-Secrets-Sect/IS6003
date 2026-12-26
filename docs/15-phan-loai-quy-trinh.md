# Phân loại quy trình nghiệp vụ (BP)

Tài liệu liệt kê 23 quy trình nghiệp vụ thường gặp ở doanh nghiệp và xếp chúng theo từng tiêu chí. Tên gọi có thể khác nhau tùy hãng phần mềm và tài liệu. Phân hệ ghi theo cách gọi của SAP.

## 1. Danh mục quy trình

| Quy trình | Luồng chính | Phân hệ ERP |
|---|---|---|
| **Idea-to-Market** | Ý tưởng → thiết kế → thử nghiệm → ra mắt | PLM, PS |
| **Market-to-Lead** | Phân khúc → chiến dịch → khách tiềm năng | CRM |
| **Lead-to-Order** | Khách tiềm năng → cơ hội → báo giá → chốt đơn | CRM, SD |
| **Order-to-Cash** (O2C) | Đơn hàng → kiểm tra tín dụng, tồn kho → giao hàng → hóa đơn → thu tiền | SD, FI |
| **Return-to-Credit** | Yêu cầu trả → nhận, kiểm tra → nhập lại hoặc hủy → hoàn tiền | SD, MM, FI |
| **Issue-to-Resolution** | Tiếp nhận yêu cầu → phân loại → xử lý → đóng | CRM, Service |
| **Source-to-Contract** | Phân tích chi tiêu → mời thầu → chọn nhà cung cấp → hợp đồng | MM, SRM |
| **Procure-to-Pay** (P2P) | Yêu cầu mua → đơn mua → nhận hàng → hóa đơn → thanh toán | MM, FI |
| **Forecast-to-Plan** (S&OP) | Dự báo → cân đối cung cầu → chốt kế hoạch | PP, IBP |
| **Plan-to-Produce** | Kế hoạch → MRP → lệnh sản xuất → sản xuất → nhập kho | PP, MM |
| **Warehouse & Logistics** | Nhập → cất → lấy hàng → đóng gói → vận chuyển → kiểm kê | WM/EWM, TM |
| **Quality Management** | Lập kế hoạch kiểm → kiểm tra → xử lý lỗi → khắc phục | QM |
| **Plan-to-Maintain** | Lịch bảo trì → lệnh công việc → sửa chữa → nghiệm thu | PM |
| **Project-to-Cash** | Lập dự án → thực hiện → nghiệm thu mốc → hóa đơn → thu tiền | PS, SD, FI |
| **Record-to-Report** (R2R) | Ghi nhận giao dịch → đối chiếu → khóa sổ → báo cáo | FI, CO |
| **Budget-to-Control** | Lập ngân sách → phân bổ → theo dõi → phân tích chênh lệch | CO |
| **Treasury** | Dự báo dòng tiền → vay, đầu tư → đối chiếu ngân hàng | TRM |
| **Acquire-to-Retire** | Mua tài sản → sử dụng → khấu hao, bảo trì → thanh lý | FI-AA, PM |
| **Hire-to-Retire** (H2R) | Tuyển dụng → hội nhập → chấm công, lương → đánh giá → nghỉ việc | HCM |
| **IT Service** (ITSM) | Yêu cầu, sự cố → xử lý → thay đổi → đóng | Thường ngoài ERP |
| **Master Data** | Đề nghị tạo mã → kiểm tra → duyệt → dùng → ngừng | MDG |
| **Strategy-to-Execution** | Chiến lược → mục tiêu → KPI → đánh giá | BI |
| **Risk & Compliance** | Nhận diện rủi ro → kiểm soát → kiểm toán → khắc phục | GRC |

## 2. Theo vai trò

| Nhóm | Quy trình |
|---|---|
| **Cốt lõi** (9) | Idea-to-Market, Market-to-Lead, Lead-to-Order, O2C, Plan-to-Produce, Warehouse & Logistics, Return-to-Credit, Issue-to-Resolution, Project-to-Cash |
| **Hỗ trợ** (10) | Source-to-Contract, P2P, Quality, Plan-to-Maintain, H2R, R2R, Acquire-to-Retire, Treasury, ITSM, Master Data |
| **Quản lý** (4) | Strategy-to-Execution, S&OP, Budget-to-Control, Risk & Compliance |

Cách phân nhóm phụ thuộc ngành: mua hàng là hỗ trợ ở công ty phần mềm, nhưng là cốt lõi ở chuỗi bán lẻ.

## 3. Theo lĩnh vực chức năng

| Lĩnh vực | Quy trình |
|---|---|
| **Khách hàng, bán hàng** (5) | Market-to-Lead, Lead-to-Order, O2C, Return-to-Credit, Issue-to-Resolution |
| **Mua hàng** (2) | Source-to-Contract, P2P |
| **Sản xuất, chuỗi cung ứng** (5) | S&OP, Plan-to-Produce, Warehouse & Logistics, Quality, Plan-to-Maintain |
| **Sản phẩm, dự án** (2) | Idea-to-Market, Project-to-Cash |
| **Tài chính** (4) | R2R, Budget-to-Control, Treasury, Acquire-to-Retire |
| **Nhân sự** (1) | H2R |
| **CNTT, dữ liệu** (2) | ITSM, Master Data |
| **Quản trị** (2) | Strategy-to-Execution, Risk & Compliance |

> Các mục 4 đến 7 xếp theo **đặc điểm nổi trội**, là đánh giá của người soạn chứ không trích từ chuẩn nào. Kết quả có thể khác ở từng doanh nghiệp.

## 4. Theo cấp quản lý

| Cấp | Quy trình |
|---|---|
| **Chiến lược** (năm) | Strategy-to-Execution, Idea-to-Market |
| **Chiến thuật** (tháng, quý) | S&OP, Budget-to-Control, Source-to-Contract, Market-to-Lead, Risk & Compliance |
| **Tác nghiệp** (hằng ngày) | 16 quy trình còn lại |

## 5. Theo mức cấu trúc

| Mức | Quy trình |
|---|---|
| **Có cấu trúc** (luật rõ, lặp lại) | P2P, O2C, Plan-to-Produce, Warehouse & Logistics, Return-to-Credit, R2R, Acquire-to-Retire, Master Data |
| **Bán cấu trúc** (có luật, cần phán đoán) | Market-to-Lead, Lead-to-Order, Source-to-Contract, S&OP, Quality, Plan-to-Maintain, Project-to-Cash, Issue-to-Resolution, H2R, Budget-to-Control, Treasury, Risk & Compliance, ITSM |
| **Ít cấu trúc** (sáng tạo, tùy tình huống) | Idea-to-Market, Strategy-to-Execution |

Mức cấu trúc càng cao thì càng dễ chuẩn hóa và tự động hóa trong ERP.

## 6. Theo phạm vi

| Phạm vi | Quy trình tiêu biểu |
|---|---|
| **Chủ yếu trong một phòng** | Treasury, ITSM |
| **Liên phòng ban** | Plan-to-Produce, S&OP, R2R, H2R, Budget-to-Control, Quality, Master Data |
| **Liên doanh nghiệp** | P2P, Source-to-Contract (nhà cung cấp); O2C, Return-to-Credit (khách hàng); Logistics (hãng vận chuyển) |

Chi tiết về quy trình liên phòng ban ở [16](16-quy-trinh-lien-chuc-nang.md).

## 7. Theo mức tự động hóa

Nên xét **từng bước** thay vì cả quy trình.

| Mức | Bước ví dụ |
|---|---|
| **Tự động** | Chạy MRP, đối chiếu ba bên, tính khấu hao, tính lương |
| **Bán tự động** | Duyệt đơn mua, duyệt tín dụng, phân loại yêu cầu hỗ trợ |
| **Thủ công** | Đàm phán hợp đồng, phỏng vấn, lập chiến lược |

## 8. Theo chiến lược sản xuất

Tiêu chí này chỉ phân biệt các biến thể của Plan-to-Produce.

| Biến thể | Sản xuất khi |
|---|---|
| **Make-to-Stock** (MTS) | Trước khi có đơn, theo dự báo |
| **Assemble-to-Order** (ATO) | Lắp ráp khi có đơn, từ bán thành phẩm có sẵn |
| **Make-to-Order** (MTO) | Sau khi có đơn |
| **Engineer-to-Order** (ETO) | Thiết kế riêng cho từng đơn |

## 9. Quy trình đặc thù theo ngành

- **Bán lẻ:** quản lý ngành hàng, bổ sung hàng, bán đa kênh.
- **Ngân hàng:** mở tài khoản và KYC, cho vay từ hồ sơ đến thu nợ.
- **Bảo hiểm:** thẩm định, bồi thường.
- **Y tế:** tiếp nhận → khám → điều trị → viện phí.
- **Giáo dục:** tuyển sinh → đào tạo → tốt nghiệp.

## 10. Chọn tiêu chí nào

| Mục đích | Tiêu chí |
|---|---|
| Lập bản đồ quy trình | Vai trò (mục 2) |
| Chọn phân hệ ERP | Lĩnh vực chức năng (mục 3) |
| Chọn quy trình để tự động hóa hoặc áp dụng AI | Mức cấu trúc và mức tự động hóa (mục 5, 7) |

## Khung tham chiếu

- [APQC Process Classification Framework](https://www.apqc.org/process-frameworks): danh mục quy trình đa ngành.
- [SCOR Digital Standard](https://www.ascm.org/corporate-solutions/standards-tools/scor-ds/): quy trình chuỗi cung ứng.
