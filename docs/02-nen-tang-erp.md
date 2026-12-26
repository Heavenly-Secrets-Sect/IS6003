# Nền tảng ERP

## 1. ERP là gì

**ERP** là hệ thống phần mềm tích hợp, hỗ trợ các quy trình chính của doanh nghiệp (mua hàng, sản xuất, bán hàng, kho, kế toán, nhân sự) trên **một nguồn dữ liệu dùng chung**.

Ba ý cốt lõi:

1. **Tích hợp:** một nghiệp vụ nhập một lần, các bộ phận liên quan cùng dùng. Kho nhận hàng thì tồn kho và sổ cái cùng thay đổi.
2. **Quy trình chuẩn:** phần mềm mang sẵn một cách làm việc. Doanh nghiệp phải chọn giữa sửa quy trình của mình và sửa phần mềm.
3. **Thời gian thực:** báo cáo lấy từ giao dịch thật, không chờ tổng hợp cuối tháng.

Vấn đề ERP giải quyết là **ốc đảo chức năng** (functional silo): mỗi phòng một phần mềm hoặc file Excel riêng, số liệu lệch nhau và phải đối chiếu thủ công. Davenport (1998) nhấn mạnh mặt trái: hệ thống áp logic của nó lên chiến lược và tổ chức của công ty.

## 2. Lịch sử phát triển

| Giai đoạn (gần đúng) | Hệ thống | Bổ sung so với trước |
|---|---|---|
| Thập niên 1960 | Kiểm soát tồn kho | Điểm đặt hàng lại (ROP) |
| Thập niên 1970 | **MRP** | Tính nhu cầu vật tư từ kế hoạch sản xuất và BOM |
| Thập niên 1980 | **MRP II** | Năng lực, phân xưởng, tài chính; có vòng phản hồi |
| Thập niên 1990 | **ERP** | Toàn doanh nghiệp, một cơ sở dữ liệu |
| Thập niên 2000 | ERP mở rộng (ERP II) | CRM, SCM, thương mại điện tử, kết nối đối tác |
| Từ thập niên 2010 | Cloud ERP | SaaS, in-memory, API, phân tích và AI nhúng |

Đọc thêm: Jacobs & Weston (2006).

## 3. Kiến trúc

### 3.1. Ba tầng

| Tầng | Nhiệm vụ | Ví dụ Odoo |
|---|---|---|
| Trình bày | Giao diện web, di động | Trình duyệt |
| Ứng dụng | Quy tắc nghiệp vụ, phân quyền, workflow | Python, các module |
| Dữ liệu | Lưu giao dịch và danh mục | PostgreSQL |

### 3.2. Các kiểu dữ liệu

| Kiểu | Ý nghĩa | Ví dụ |
|---|---|---|
| **Tổ chức** (organizational) | Khung cấu trúc, ít đổi | Công ty, nhà máy, kho |
| **Danh mục** (master data) | Đối tượng dùng lại nhiều lần | Khách hàng, nhà cung cấp, vật tư, BOM |
| **Giao dịch** (transaction) | Sự kiện nghiệp vụ, có thời điểm | Đơn mua, phiếu nhập, hóa đơn |

Master data sai thì mọi giao dịch sau đó sai theo. Ví dụ: đơn vị tính ghi "thùng" thay vì "chai" làm sai tồn kho, giá vốn và kế hoạch mua. Cần giao rõ người chịu trách nhiệm từng loại danh mục.

### 3.3. Hình thức triển khai

| Tiêu chí | On-premise | Cloud riêng (hosted) | SaaS dùng chung |
|---|---|---|---|
| Chi phí ban đầu | Cao | Trung bình | Thấp, trả định kỳ |
| Mức tùy biến | Cao | Cao đến trung bình | Hạn chế, theo cơ chế mở rộng |
| Nâng cấp | Tự quyết, dễ trì hoãn | Thỏa thuận | Nhà cung cấp quyết định lịch |
| Trách nhiệm hạ tầng | Doanh nghiệp | Chia sẻ | Nhà cung cấp |

So sánh theo **tổng chi phí sở hữu (TCO)** nhiều năm: bản quyền hoặc thuê bao, triển khai, tùy biến, tích hợp, đào tạo, vận hành, nâng cấp.

### 3.4. Cấu hình và tùy biến

- **Cấu hình** (configuration): chọn tham số có sẵn. Ưu tiên cách này.
- **Mở rộng** (extension): thêm chức năng qua API hoặc module riêng, không sửa lõi.
- **Sửa lõi** (modification): rủi ro nhất vì mỗi lần nâng cấp phải làm lại.

Nguyên tắc **clean core**: giữ lõi chuẩn, đặt phần riêng ra ngoài. Chỉ tùy biến khi quy trình đó tạo lợi thế cạnh tranh hoặc pháp luật bắt buộc.

## 4. ERP và các hệ thống liên quan

| Hệ thống | Trọng tâm | Quan hệ với ERP |
|---|---|---|
| CRM | Khách hàng, cơ hội bán | Chuyển báo giá thành đơn hàng |
| SCM | Chuỗi cung ứng nhiều doanh nghiệp | Trao đổi dự báo, tồn kho |
| MES | Thực thi trong phân xưởng | Nhận lệnh sản xuất, trả sản lượng |
| BI | Phân tích | Đọc dữ liệu từ ERP ([tài liệu 05](05-bi-va-truc-quan-hoa.md)) |

## 5. Một số sản phẩm

- **SAP S/4HANA:** kế nhiệm SAP ECC, chạy trên cơ sở dữ liệu in-memory HANA. SAP bảo trì chính thức ECC 6.0 (EHP 6–8) đến **hết 2027**, bảo trì mở rộng tùy chọn đến **hết 2030** ([SAP][sap]). Đây là lý do nhiều dự án chuyển đổi đang diễn ra.
- **Oracle Fusion Cloud ERP, Microsoft Dynamics 365:** nhóm doanh nghiệp vừa và lớn.
- **Odoo:** bản Community mã nguồn mở, module hóa. Hợp để tự học vì cài được trên máy cá nhân và là hệ thống minh họa trong giáo trình của UIT.

## 6. Lợi ích và giới hạn

| Lợi ích kỳ vọng | Điều kiện để đạt được |
|---|---|
| Giảm tồn kho, rút ngắn chu kỳ | Dữ liệu tồn kho và lead time chính xác |
| Khóa sổ nhanh hơn | Các bộ phận ghi nhận đúng lúc |
| Kiểm soát tốt hơn | Phân quyền và phân tách nhiệm vụ đúng |

ERP **không tự tạo ra** hiệu quả. Gattiker & Goodhue (2005) cho thấy tác động ở mỗi nhà máy phụ thuộc mức **phụ thuộc lẫn nhau** (cao thì tích hợp có lợi) và mức **khác biệt** giữa các đơn vị (cao thì chuẩn hóa tốn kém).

## 7. Câu hỏi tự ôn

1. MRP, MRP II và ERP khác nhau ở phạm vi nào?
2. Phân loại: mã vật tư, kho Thủ Đức, phiếu xuất kho số 15 thuộc kiểu dữ liệu nào?
3. Khi nào nên tùy biến thay vì đổi quy trình? Cho một ví dụ mỗi loại.
4. Vì sao hai công ty dùng cùng một ERP có thể nhận kết quả trái ngược?

[sap]: https://blogs.sap.com/2022/09/20/maintenance-timelines-for-sap-erp-6.0/
