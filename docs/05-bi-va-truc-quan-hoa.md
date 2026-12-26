# Business intelligence và trực quan hóa dữ liệu ERP

## A. Từ ERP đến BI

| | OLTP (ERP) | OLAP (kho dữ liệu) |
|---|---|---|
| Mục đích | Ghi giao dịch | Phân tích |
| Truy vấn | Ngắn, ít dòng | Tổng hợp nhiều dòng |
| Mô hình | Chuẩn hóa (3NF) | Hình sao, phi chuẩn hóa |
| Lịch sử | Trạng thái hiện tại là chính | Lưu nhiều năm |

```text
ERP, CRM, file → ETL/ELT → Kho dữ liệu → Mô hình ngữ nghĩa (chỉ số) → Báo cáo, dashboard, học máy
```

Các hệ thống in-memory làm mờ ranh giới này vì phân tích được ngay trên dữ liệu giao dịch (**HTAP**). Kho dữ liệu vẫn cần khi ghép nhiều nguồn hoặc giữ lịch sử dài. Tổng quan: Chaudhuri et al. (2011).

Bốn mức phân tích: **mô tả** (đã xảy ra gì) → **chẩn đoán** (vì sao) → **dự đoán** (sẽ ra sao) → **đề xuất** (nên làm gì).

## B. Mô hình đa chiều

### B.1. Lược đồ hình sao

- **Bảng sự kiện (fact):** số đo của sự kiện, như số lượng, doanh thu.
- **Bảng chiều (dimension):** ngữ cảnh, như ngày, sản phẩm, khách hàng.
- **Độ mịn (grain):** một dòng fact đại diện cho cái gì. **Chốt điều này đầu tiên.** Ví dụ: một dòng trên hóa đơn bán.

```sql
-- Đã chạy trên SQLite với dữ liệu giả
CREATE TABLE dim_date    (date_key INTEGER PRIMARY KEY, year INT, month INT);
CREATE TABLE dim_product (product_key INTEGER PRIMARY KEY, name TEXT, category TEXT);
CREATE TABLE fact_sales  (date_key INT, product_key INT, invoice_no TEXT,
                          qty INT, revenue INT, cogs INT);

SELECT d.year, d.month, p.category,
       SUM(f.revenue) AS revenue,
       ROUND(100.0 * (SUM(f.revenue) - SUM(f.cogs)) / SUM(f.revenue), 1) AS margin_pct
FROM fact_sales f
JOIN dim_date d    ON d.date_key = f.date_key
JOIN dim_product p ON p.product_key = f.product_key
GROUP BY d.year, d.month, p.category
ORDER BY d.year, d.month, p.category;
```

Tính biên lợi nhuận từ **tổng**, không lấy trung bình các tỷ lệ của từng dòng.

### B.2. Khái niệm cần nhớ

- **Thao tác OLAP:** roll-up (gộp), drill-down (chi tiết hóa), slice, dice, pivot.
- **Tính cộng được:** doanh thu cộng được theo mọi chiều; **tồn kho không cộng được theo thời gian**, phải lấy cuối kỳ hoặc bình quân; tỷ lệ thì không cộng được.
- **SCD (chiều thay đổi chậm):** khách hàng chuyển vùng. Loại 1 ghi đè, mất lịch sử; loại 2 thêm dòng mới có ngày hiệu lực, giữ lịch sử.

### B.3. KPI theo quy trình

| Quy trình | KPI | Công thức |
|---|---|---|
| O2C | DSO (số ngày thu tiền) | Phải thu bình quân / doanh thu bán chịu × số ngày |
| P2P | DPO (số ngày trả tiền) | Phải trả bình quân / giá vốn × số ngày |
| Kho | Vòng quay tồn kho | Giá vốn / tồn kho bình quân |
| Kho | DIO (số ngày tồn kho) | Số ngày / vòng quay |
| Giao hàng | OTIF | Đơn đúng hạn **và** đủ hàng / tổng đơn |
| Tổng hợp | Chu kỳ tiền mặt (CCC) | DSO + DIO − DPO |

Ví dụ DSO = 45, DIO = 60, DPO = 40: CCC = **65 ngày**, là khoảng thời gian vốn bị giữ trong hoạt động.

Mỗi KPI cần định nghĩa thống nhất, người chịu trách nhiệm, nguồn dữ liệu và ngưỡng hành động.

## C. Trực quan hóa

### C.1. Chọn biểu đồ theo câu hỏi

| Câu hỏi | Biểu đồ |
|---|---|
| Thay đổi theo thời gian? | Đường |
| So sánh các nhóm? | Thanh ngang, đã sắp xếp |
| Phân bố ra sao? | Histogram, boxplot |
| Hai biến có liên quan? | Phân tán |
| Vì sao lợi nhuận đổi? | Thác nước (waterfall) |
| Thực tế so với mục tiêu? | Bullet chart |
| Vài nguyên nhân gây phần lớn lỗi? | Pareto |

### C.2. Nguyên tắc

- Biểu đồ **cột phải bắt đầu từ 0**; biểu đồ đường thì không bắt buộc.
- Tiêu đề nêu kết luận: "Giao trễ tăng gấp đôi từ tháng 6" tốt hơn "Tỷ lệ giao trễ".
- Màu để nhấn mạnh, không để trang trí. Không dùng riêng đỏ và xanh lá để phân biệt.
- Tránh hai trục tung và biểu đồ 3D; tránh biểu đồ tròn nhiều lát.
- Luôn ghi đơn vị, kỳ dữ liệu và thời điểm cập nhật.

### C.3. Ba loại dashboard

| Loại | Người dùng | Nhịp cập nhật | Ví dụ |
|---|---|---|---|
| Chiến lược | Ban giám đốc | Tháng, quý | CCC, biên lợi nhuận |
| Chiến thuật | Trưởng bộ phận | Tuần | OTIF theo kho |
| Tác nghiệp | Nhân viên | Phút, giờ | Đơn quá hạn cần xử lý |

## D. Câu hỏi tự ôn

1. Xác định grain, fact và dimension cho phân tích giao hàng trễ của nhà cung cấp.
2. Vì sao cộng tồn kho 12 tháng lại vô nghĩa?
3. DPO tăng làm CCC giảm. Điều đó luôn tốt không?
4. Khách hàng đổi vùng giữa năm: SCD loại 1 và loại 2 cho báo cáo doanh thu theo vùng khác nhau thế nào?
