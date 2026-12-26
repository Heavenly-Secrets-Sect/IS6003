# Sơ đồ và đặc tả quy trình

BPMN trả lời "ai làm gì, theo thứ tự nào", nhưng không đủ để cấu hình ERP. Tài liệu này dùng **một ví dụ xuyên suốt** (mua hàng) để giới thiệu các sơ đồ còn lại và kết thúc bằng một bản đặc tả hoàn chỉnh. Tên vai trò, hạn mức và số liệu là tự đặt.

## 1. Chọn sơ đồ nào

| Câu hỏi | Sơ đồ | Mục |
|---|---|---|
| Doanh nghiệp có những quy trình nào? | Bản đồ, phân cấp quy trình | 2 |
| Phạm vi quy trình đến đâu? | SIPOC | 3 |
| Các bước và rẽ nhánh đơn giản? | Flowchart | 4 |
| Ai làm, phối hợp với ai? | **BPMN** | [11](11-bpmn.md) |
| Các hệ thống gọi nhau theo thứ tự nào? | Sequence | 5 |
| Chứng từ có những trạng thái nào? | State | 6 |
| Dữ liệu nào, quan hệ ra sao? | ERD, DFD | 7 |
| Quy tắc ra quyết định? | Bảng quyết định (DMN) | 8 |
| Chậm ở đâu? | Biểu đồ thời gian chờ | 9 |

Không cần vẽ hết. Với một quy trình trong đồ án: SIPOC, BPMN, state, bảng quyết định và ERD thường là đủ.

## 2. Bản đồ và phân cấp quy trình

```mermaid
flowchart TB
  subgraph QL["Quản lý"]
    direction LR
    A1[Chiến lược] ~~~ A2[Ngân sách] ~~~ A3[Quản lý rủi ro]
  end
  subgraph CL["Cốt lõi"]
    direction LR
    B1[Phát triển sản phẩm] --> B2[Bán hàng] --> B3[Sản xuất] --> B4[Giao hàng] --> B5[Hậu mãi]
  end
  subgraph HT["Hỗ trợ"]
    direction LR
    C1[Mua hàng] ~~~ C2[Nhân sự] ~~~ C3[Kế toán] ~~~ C4[CNTT]
  end
  QL --> CL
  HT --> CL
```

Mỗi ô được chia nhỏ dần. Dừng ở mức một người làm trọn trong một lần.

```mermaid
flowchart LR
  L1["Cấp 1<br/>Mua hàng"] --> L2a["Cấp 2<br/>Chọn nhà cung cấp"]
  L1 --> L2b["Cấp 2<br/>Mua hàng đến thanh toán"]
  L2b --> L3a["Cấp 3<br/>Duyệt mua"]
  L2b --> L3b["Cấp 3<br/>Nhận hàng"]
  L2b --> L3c["Cấp 3<br/>Thanh toán"]
  L3b --> L4a["Cấp 4<br/>Đếm hàng"]
  L3b --> L4b["Cấp 4<br/>Lập phiếu nhập"]
```

## 3. SIPOC: chốt phạm vi

Làm **trước** khi vẽ chi tiết để cả nhóm thống nhất ranh giới.

| Supplier (nguồn) | Input | Process | Output | Customer (người nhận) |
|---|---|---|---|---|
| Bộ phận yêu cầu | Yêu cầu mua | 1. Duyệt yêu cầu | Đơn mua | Nhà cung cấp |
| Nhà cung cấp | Hàng, hóa đơn | 2. Nhận và kiểm hàng | Phiếu nhập, hàng đạt | Bộ phận yêu cầu |
| Kế toán | Ngân sách | 3. Đối chiếu, thanh toán | Tiền, chứng từ | Nhà cung cấp, kiểm toán |

## 4. Flowchart

Nhanh, ai cũng đọc được, hợp cho hướng dẫn công việc của **một** vai trò. Ví dụ thủ kho nhận hàng:

```mermaid
flowchart TD
  S([Xe hàng đến]) --> A{Có đơn mua?}
  A -- Không --> X[Từ chối nhận, báo phòng mua hàng] --> Z([Kết thúc])
  A -- Có --> B[Đếm và kiểm chất lượng]
  B --> C{Đạt và đủ?}
  C -- Có --> D[Lập phiếu nhập kho]
  C -- Thiếu --> E[Nhập số thực nhận, để mở phần còn lại]
  C -- Hỏng --> F[Để khu cách ly, lập biên bản]
  D --> Z
  E --> Z
  F --> Z
```

## 5. Sequence: các bên trao đổi theo thời gian

Dùng khi thiết kế tích hợp giữa ERP và hệ thống khác.

```mermaid
sequenceDiagram
  actor NV as Nhân viên mua hàng
  participant ERP
  participant NCC as Nhà cung cấp
  participant NH as Ngân hàng
  NV->>ERP: Tạo đơn mua
  ERP->>ERP: Kiểm tra ngân sách
  ERP-->>NV: Mã đơn mua
  ERP->>NCC: Gửi đơn mua
  par Hàng
    NCC-->>ERP: Giao hàng (thủ kho ghi nhận)
  and Hóa đơn
    NCC-->>ERP: Hóa đơn điện tử
  end
  ERP->>ERP: Đối chiếu ba bên
  alt Khớp
    ERP->>NH: Lệnh thanh toán khi đến hạn
    NH-->>ERP: Kết quả
  else Lệch
    ERP-->>NV: Yêu cầu xử lý chênh lệch
  end
```

## 6. State: vòng đời chứng từ

ERP điều khiển chứng từ bằng **trạng thái**. Sơ đồ này quyết định nút nào hiện ra và ai được bấm.

```mermaid
stateDiagram-v2
  [*] --> Nhap
  Nhap: Nháp
  ChoDuyet: Chờ duyệt
  DaDuyet: Đã duyệt
  DaGui: Đã gửi nhà cung cấp
  NhanMotPhan: Nhận một phần
  NhanDu: Nhận đủ
  Dong: Đóng
  Huy: Hủy
  Nhap --> ChoDuyet: gửi duyệt
  ChoDuyet --> Nhap: trả lại để sửa
  ChoDuyet --> DaDuyet: duyệt
  ChoDuyet --> Huy: từ chối
  DaDuyet --> DaGui: gửi đơn
  DaGui --> NhanMotPhan: nhận thiếu
  DaGui --> NhanDu: nhận đủ
  NhanMotPhan --> NhanDu: nhận phần còn lại
  NhanMotPhan --> Dong: chấp nhận thiếu, đóng đơn
  NhanDu --> Dong: đã thanh toán
  DaGui --> Huy: hai bên đồng ý hủy
  Dong --> [*]
  Huy --> [*]
```

Câu hỏi phải trả lời cho mỗi mũi tên: ai được làm, điều kiện gì, có đảo ngược được không. Ở đây đơn đã nhận hàng thì **không hủy được**, phải đi quy trình trả hàng.

## 7. Dữ liệu

### 7.1. ERD

```mermaid
erDiagram
  NHA_CUNG_CAP ||--o{ DON_MUA : nhan
  DON_MUA ||--|{ DONG_DON_MUA : gom
  VAT_TU ||--o{ DONG_DON_MUA : duoc_dat
  DONG_DON_MUA ||--o{ DONG_PHIEU_NHAP : nhan_theo
  PHIEU_NHAP ||--|{ DONG_PHIEU_NHAP : gom
  DONG_DON_MUA ||--o{ DONG_HOA_DON : tinh_tien_theo
  HOA_DON ||--|{ DONG_HOA_DON : gom
  DON_MUA {
    string ma_don PK
    string ma_ncc FK
    date ngay_dat
    string trang_thai
  }
  DONG_DON_MUA {
    string ma_dong PK
    string ma_don FK
    string ma_vat_tu FK
    decimal so_luong
    decimal don_gia
  }
```

Phiếu nhập và hóa đơn nối vào **dòng** đơn mua chứ không nối vào đơn. Nhờ vậy mới xử lý được giao nhiều đợt và đối chiếu ba bên theo từng mặt hàng.

### 7.2. Luồng dữ liệu (DFD)

DFD cho biết dữ liệu đi đâu, **không** thể hiện thứ tự.

```mermaid
flowchart LR
  NCC[Nhà cung cấp]
  BP[Bộ phận yêu cầu]
  P1((1. Đặt mua))
  P2((2. Nhận hàng))
  P3((3. Thanh toán))
  D1[(Đơn mua)]
  D2[(Tồn kho)]
  D3[(Sổ cái)]
  BP -- "yêu cầu" --> P1
  P1 -- "đơn mua" --> NCC
  P1 --> D1
  NCC -- "phiếu giao" --> P2
  D1 --> P2
  P2 -- "số thực nhận" --> D2
  NCC -- "hóa đơn" --> P3
  D1 --> P3
  D2 --> P3
  P3 -- "bút toán" --> D3
```

## 8. Bảng quyết định

Đừng vẽ hàng chục cổng XOR cho quy tắc duyệt. Đặt **một** business rule task và ghi quy tắc vào bảng, theo tinh thần chuẩn **DMN** của OMG.

Bảng cho task "Xác định luồng duyệt". Đọc từ trên xuống, lấy dòng **đầu tiên** khớp:

| # | Giá trị đơn | Hàng trong danh mục giá khung? | Nhà cung cấp mới? | Luồng |
|---|---|---|---|---|
| 1 | – | – | Có | Thường |
| 2 | ≤ 20 triệu | Có | Không | **Nhanh** |
| 3 | – | – | – | Thường |

Dấu "–" nghĩa là bất kỳ. Dòng cuối bắt mọi trường hợp còn lại, nên không có tình huống bị bỏ sót. Khi đổi hạn mức chỉ sửa bảng, không vẽ lại quy trình.

**Chống lách:** giá trị đơn tính bằng tổng các đơn cùng người yêu cầu, cùng nhà cung cấp trong 7 ngày.

## 9. Tìm điểm nghẽn

Thời gian chờ trước mỗi bước, số liệu từ [10, mục 6](10-quy-trinh-doanh-nghiep.md#6-ví-dụ-phân-tích-duyệt-mua-hàng):

```mermaid
xychart-beta
  title "Thời gian chờ trước mỗi bước (giờ)"
  x-axis ["Báo giá", "GĐ duyệt", "TP duyệt", "Ngân sách", "Lập yêu cầu", "Tạo PO"]
  y-axis "Giờ" 0 --> 18
  bar [16, 12, 8, 8, 4, 2]
```

| Bước | Giờ chờ | Cộng dồn |
|---|---:|---:|
| Xin báo giá | 16 | 32% |
| Giám đốc duyệt | 12 | 56% |
| Trưởng phòng duyệt | 8 | 72% |
| Kiểm tra ngân sách | 8 | 88% |
| Lập yêu cầu | 4 | 96% |
| Tạo PO | 2 | 100% |

Hai bước đầu chiếm **56%** thời gian chờ. Đó là lý do phương án đề xuất bỏ đúng hai bước này cho luồng nhanh.

## 10. Bản đặc tả quy trình

Mẫu dưới điền sẵn cho quy trình đề xuất ([sơ đồ](11-bpmn.md#52-duyệt-mua-hàng-đề-xuất)). Sao chép và thay nội dung cho quy trình của bạn.

### 10.1. Thông tin chung

| Mục | Nội dung |
|---|---|
| Mã, tên | P2P-01, Duyệt mua hàng |
| Phiên bản | 1.0 |
| Chủ quy trình | Trưởng phòng mua hàng |
| Mục tiêu | Chu trình trung bình dưới 20 giờ làm việc |
| Phạm vi | Từ có nhu cầu đến gửi đơn mua. Không gồm nhận hàng, thanh toán |
| Kích hoạt | Nhân viên có nhu cầu mua |
| Kết cục | Đã gửi đơn mua; bị từ chối; thiếu ngân sách |

### 10.2. Các bước

| # | Việc | Vai trò | Đầu vào | Đầu ra | Thời hạn |
|---|---|---|---|---|---|
| 1 | Chọn hàng, lập yêu cầu | Người yêu cầu | Danh mục | Yêu cầu mua | – |
| 2 | Kiểm tra ngân sách | ERP | Yêu cầu, ngân sách | Đủ / thiếu | Tức thì |
| 3 | Duyệt yêu cầu | Trưởng phòng | Yêu cầu | Đồng ý / từ chối, lý do | 8 giờ, sau đó nhắc |
| 4 | Xác định luồng | ERP | Yêu cầu, bảng quyết định | Nhanh / thường | Tức thì |
| 5 | Xin ba báo giá | Mua hàng | Yêu cầu | Ba báo giá | 16 giờ |
| 6 | Duyệt mua | Giám đốc | Báo giá | Đồng ý / từ chối | 12 giờ |
| 7 | Tạo và gửi đơn mua | ERP | Yêu cầu đã duyệt | Đơn mua | Tức thì |

### 10.3. Quy tắc nghiệp vụ

| Mã | Quy tắc |
|---|---|
| BR-01 | Không ai duyệt yêu cầu do chính mình lập |
| BR-02 | Luồng duyệt theo bảng quyết định ở mục 8 |
| BR-03 | Yêu cầu được duyệt thì giữ chỗ ngân sách ngay |
| BR-04 | Từ chối phải ghi lý do |

### 10.4. Ngoại lệ

| Mã | Tình huống | Xử lý |
|---|---|---|
| EX-01 | Trưởng phòng vắng | Chuyển cho người được ủy quyền trong ERP |
| EX-02 | Không đủ ba nhà cung cấp | Ghi lý do, giám đốc quyết định |
| EX-03 | Gửi đơn thất bại | Thử lại, sau đó báo phòng mua hàng |

### 10.5. Phân quyền

| Vai trò | Tạo | Duyệt | Xem | Sửa bảng quyết định |
|---|:-:|:-:|:-:|:-:|
| Người yêu cầu | ✓ | | Của mình | |
| Trưởng phòng | ✓ | ✓ | Phòng mình | |
| Mua hàng | ✓ | | Tất cả | |
| Giám đốc | | ✓ | Tất cả | ✓ |

### 10.6. Chỉ số

| KPI | Công thức | Mục tiêu |
|---|---|---|
| Thời gian chu trình | Lúc gửi đơn mua − lúc gửi yêu cầu | < 20 giờ làm việc |
| Tỷ lệ luồng nhanh | Đơn nhanh / tổng đơn | ≥ 70% |
| Đơn hợp thức hóa sau | Đơn mua tạo sau ngày nhận hàng / tổng | < 2% |

### 10.7. Kịch bản kiểm thử

| # | Cho trước | Khi | Thì |
|---|---|---|---|
| 1 | Đơn 5 triệu, hàng giá khung, nhà cung cấp cũ, đủ ngân sách | Trưởng phòng duyệt | Đơn mua được gửi, không qua giám đốc |
| 2 | Đơn 5 triệu, nhà cung cấp **mới** | Trưởng phòng duyệt | Đi luồng thường |
| 3 | Đơn đúng 20 triệu, hàng giá khung, nhà cung cấp cũ | Trưởng phòng duyệt | Đi luồng nhanh (kiểm giá trị biên) |
| 4 | Thiếu ngân sách | Gửi yêu cầu | Dừng, trưởng phòng không nhận việc |
| 5 | Trưởng phòng tự lập yêu cầu | Tự duyệt | Hệ thống chặn (BR-01) |
| 6 | Hai đơn 15 triệu, cùng người, cùng nhà cung cấp, trong 7 ngày | Gửi đơn thứ hai | Tính 30 triệu, đi luồng thường |

## 11. Công cụ

| Công cụ | Hợp cho |
|---|---|
| [bpmn.io](https://demo.bpmn.io) | BPMN, DMN; chạy trên trình duyệt |
| Camunda Modeler | BPMN chạy được bằng engine |
| [draw.io](https://app.diagrams.net) | Mọi loại sơ đồ, vẽ tự do |
| [Mermaid](https://mermaid.js.org) | Sơ đồ viết bằng chữ, hiện thẳng trên GitHub, dễ so sánh phiên bản |

## 12. Bài tập

1. Viết SIPOC cho quy trình đăng ký môn học ở trường.
2. Vẽ sơ đồ trạng thái của đơn bán, có trường hợp trả hàng.
3. Bảng ở mục 8 cho kết quả gì với đơn 25 triệu, hàng giá khung, nhà cung cấp cũ?
4. Thêm quy tắc "thiết bị CNTT luôn cần phòng CNTT xem". Sửa BPMN hay sửa bảng quyết định?
5. Điền bản đặc tả mục 10 cho một quy trình thật.
