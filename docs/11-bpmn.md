# BPMN: ký hiệu, mẫu luồng và sơ đồ mẫu

**BPMN** (Business Process Model and Notation) là chuẩn ký hiệu để vẽ quy trình nghiệp vụ, do tổ chức OMG quản lý; phiên bản 2.0 cũng là chuẩn ISO/IEC 19510. Kiến thức nền về quy trình ở [10](10-quy-trinh-doanh-nghiep.md); các loại sơ đồ khác và bản đặc tả ở [12](12-so-do-va-dac-ta-quy-trinh.md); sự kiện, quy trình con, lập trình cấu trúc và mô phỏng ở [17](17-bpmn-nang-cao-va-mo-phong.md).

**Mở và sửa sơ đồ:** tải file `.bpmn` trong [`diagrams/`](../diagrams) rồi kéo thả vào [demo.bpmn.io](https://demo.bpmn.io). Bấm vào ảnh để xem cỡ lớn.

## 1. BP, BPM, BPMN, BPR

| Viết tắt | Là gì | Ví dụ |
|---|---|---|
| **BP** | Quy trình nghiệp vụ | Duyệt mua hàng |
| **BPM** | Hoạt động **quản lý** quy trình | Đo, phân tích, cải tiến việc duyệt mua |
| **BPMN** | **Ký hiệu** để vẽ quy trình | Sơ đồ ở mục 5 |
| **BPR** | Tái cấu trúc triệt để | Bỏ hẳn bước duyệt cho hàng thường mua |
| **BPMS** | Phần mềm chạy quy trình | Camunda |

## 2. Bảng ký hiệu

[![Bảng ký hiệu BPMN](../diagrams/00-ky-hieu-bpmn.svg)](../diagrams/00-ky-hieu-bpmn.svg)

Khi bắt đầu, chỉ cần: bắt đầu, kết thúc, việc, XOR, AND, pool, lane, luồng tuần tự, luồng thông điệp. Thêm ký hiệu khác khi thật sự cần.

### Cách phân biệt nhanh

- **Sự kiện:** viền mảnh = bắt đầu, viền đôi = ở giữa, viền đậm = kết thúc.
- **Phong bì:** trắng = nhận, đen = gửi.
- **Hẹn giờ gắn trên cạnh việc:** viền liền thì **hủy** việc đang làm; viền đứt thì việc vẫn tiếp tục.
- **Pool và lane:** pool là tổ chức độc lập, lane là vai trò bên trong. Luồng tuần tự **không** vượt ra ngoài pool.

## 3. Cổng rẽ nhánh hoạt động thế nào

Hình dung một **token** (thẻ) chạy từ đầu đến cuối quy trình.

| Cổng | Khi tách | Khi gộp | Dùng khi |
|---|---|---|---|
| **XOR** × | Token đi **một** nhánh | Token nào đến thì cho qua ngay | Có / không |
| **AND** + | Nhân token ra **mọi** nhánh | **Chờ đủ** mọi nhánh | Hàng và hóa đơn đến độc lập |
| **OR** ○ | Token đi một hoặc nhiều nhánh | Chờ các nhánh **đang chạy** | Tùy chọn cộng thêm; khó đọc, nên hạn chế |
| **Theo sự kiện** | Chờ, sự kiện nào đến trước thì đi | Không dùng để gộp | Khách trả lời hoặc hết hạn |

### Hai lỗi logic nguy hiểm

| Lỗi | Nguyên nhân | Hậu quả |
|---|---|---|
| **Khóa chết** (deadlock) | Tách bằng XOR, gộp bằng AND | AND chờ mãi nhánh không bao giờ đến |
| **Chạy lặp phần sau** | Tách bằng AND, gộp bằng XOR | Các bước sau chạy nhiều lần, ví dụ trả tiền hai lần |

Quy tắc: **tách bằng cổng nào, gộp bằng cổng đó.**

## 4. Các mẫu luồng cơ bản

Các sơ đồ dưới dùng Mermaid để minh họa logic, không phải ký hiệu BPMN đầy đủ. Danh mục hệ thống: van der Aalst et al. (2003), [workflowpatterns.com](http://www.workflowpatterns.com).

**Tuần tự**

```mermaid
flowchart LR
  S((Bắt đầu)) --> A[Lập yêu cầu] --> B[Duyệt] --> E(((Kết thúc)))
```

**Lựa chọn (XOR)**

```mermaid
flowchart LR
  A[Kiểm tra giá trị đơn] --> G{"×"}
  G -- "Trong hạn mức" --> B[Trưởng phòng duyệt] --> M{"×"}
  G -- "Vượt hạn mức" --> C[Giám đốc duyệt] --> M
  M --> D[Tạo đơn mua]
```

**Song song (AND)**

```mermaid
flowchart LR
  A[Nhận hồ sơ nhà cung cấp] --> G{"+"}
  G --> B[Kiểm tra pháp lý] --> J{"+"}
  G --> C[Kiểm tra năng lực] --> J
  J --> D[Ra quyết định]
```

**Lặp lại để sửa**

```mermaid
flowchart LR
  A[Lập hồ sơ] --> M{"×"} --> B[Kiểm tra] --> G{"× Đạt?"}
  G -- "Có" --> D[Lưu hồ sơ]
  G -- "Không" --> C[Sửa hồ sơ] --> M
```

**Chờ phản hồi hoặc hết hạn**

```mermaid
flowchart LR
  A[Gửi báo giá] --> G{"Theo sự kiện"}
  G --> B(["Nhận trả lời"]) --> D[Xử lý đơn]
  G --> C(["Sau 3 ngày"]) --> E[Đóng báo giá]
```

## 5. Bốn sơ đồ mẫu

Các quy trình là tình huống tự đặt, nối tiếp ví dụ ở [10](10-quy-trinh-doanh-nghiep.md).

### 5.1. Duyệt mua hàng: hiện trạng

[![Duyệt mua hàng, hiện trạng](../diagrams/01-duyet-mua-hang-as-is.svg)](../diagrams/01-duyet-mua-hang-as-is.svg)

File sửa được: [`01-duyet-mua-hang-as-is.bpmn`](../diagrams/01-duyet-mua-hang-as-is.bpmn)

- Mọi đơn đi đủ sáu việc, qua **năm vai trò**, bất kể giá trị.
- Mỗi lần mũi tên đổi lane là một lần bàn giao, thường kèm thời gian chờ.

### 5.2. Duyệt mua hàng: đề xuất

[![Duyệt mua hàng, đề xuất](../diagrams/02-duyet-mua-hang-to-be.svg)](../diagrams/02-duyet-mua-hang-to-be.svg)

File sửa được: [`02-duyet-mua-hang-to-be.bpmn`](../diagrams/02-duyet-mua-hang-to-be.bpmn)

- ERP kiểm ngân sách **trước** khi làm phiền trưởng phòng.
- "Xác định luồng duyệt" áp bảng quyết định ở [12, mục 8](12-so-do-va-dac-ta-quy-trinh.md#8-bảng-quyết-định).
- Quá 8 giờ thì nhắc việc; viền đứt nên việc duyệt không bị hủy.
- Gạch chéo ở nhánh "Thường" là **luồng mặc định**: khi không rõ thì đi đường kiểm soát chặt.

### 5.3. Mua hàng đến thanh toán

[![Mua hàng đến thanh toán](../diagrams/03-mua-hang-den-thanh-toan.svg)](../diagrams/03-mua-hang-den-thanh-toan.svg)

File sửa được: [`03-mua-hang-den-thanh-toan.bpmn`](../diagrams/03-mua-hang-den-thanh-toan.bpmn)

- Dùng **AND** vì hàng và hóa đơn đến theo thứ tự bất kỳ; phải đủ cả hai mới đối chiếu.
- Nhà cung cấp là **pool đóng**: ta không biết quy trình nội bộ của họ, chỉ biết thông điệp trao đổi.
- Nhánh giao thiếu, giao nhiều đợt **chưa có** trong sơ đồ. Đây là bài tập ở mục 8.

### 5.4. Bán hàng đến thu tiền

[![Bán hàng đến thu tiền](../diagrams/04-ban-hang-den-thu-tien.svg)](../diagrams/04-ban-hang-den-thu-tien.svg)

File sửa được: [`04-ban-hang-den-thu-tien.bpmn`](../diagrams/04-ban-hang-den-thu-tien.bpmn)

- Quy trình bắt đầu bằng **thông điệp** từ khách.
- Cổng theo sự kiện: khách đồng ý trước hoặc hết 3 ngày trước.
- Nếu khách không trả tiền thì quy trình chờ mãi. Bản đầy đủ cần thêm hẹn giờ nhắc nợ.

## 6. Cách vẽ một sơ đồ

1. Đặt tên quy trình; xác định sự kiện bắt đầu và **mọi** kết cục.
2. Liệt kê vai trò, tạo pool và lane.
3. Vẽ luồng chuẩn trước, từ trái sang phải.
4. Thêm rẽ nhánh, rồi ngoại lệ.
5. Thêm thông điệp với bên ngoài.
6. Chạy thử token bằng tay cho từng kịch bản.
7. Đọc lại cùng người trực tiếp làm việc.

### Quy tắc đặt tên

| Thành phần | Cách đặt | Tốt | Không tốt |
|---|---|---|---|
| Việc | Động từ + đối tượng | Kiểm tra ngân sách | Ngân sách; Xử lý |
| Sự kiện | Trạng thái đã xảy ra | Đã gửi đơn mua | Gửi |
| Cổng XOR | Câu hỏi | Đủ ngân sách? | Kiểm tra |
| Nhánh | Câu trả lời | Có / Không | Để trống |

Cổng **không làm việc**: việc kiểm tra phải là một task đặt trước cổng.

### Bảy hướng dẫn 7PMG

Mendling, Reijers & van der Aalst (2010), diễn giải ngắn:

1. Dùng càng ít phần tử càng tốt.
2. Giảm số đường vào, ra trên mỗi phần tử.
3. Một điểm bắt đầu, một điểm kết thúc.
4. Mô hình có cấu trúc: mỗi cổng tách có cổng gộp tương ứng.
5. Tránh cổng OR.
6. Đặt tên việc theo động từ + đối tượng.
7. Tách nhỏ khi vượt khoảng 50 phần tử.

Các sơ đồ ở mục 5 cố ý lệch hướng dẫn 3: dùng nhiều điểm kết thúc để **phân biệt kết cục** (bị từ chối, thiếu ngân sách, đã gửi). Đây là đánh đổi thường gặp, chấp nhận được nếu mỗi điểm có tên rõ.

## 7. Danh sách kiểm tra

- [ ] Có sự kiện bắt đầu và kết thúc, đều có tên.
- [ ] Không có việc nào cụt đường.
- [ ] Mọi nhánh của cổng XOR đều có nhãn.
- [ ] Tách và gộp cùng loại cổng.
- [ ] Luồng tuần tự không vượt pool; luồng thông điệp không nằm trong một pool.
- [ ] Có nhánh từ chối, quá hạn và ngoại lệ chính.
- [ ] Sơ đồ as-is phản ánh việc **đang làm**, không phải quy định trên giấy.

## 8. Bài tập

1. Mở `01-duyet-mua-hang-as-is.bpmn`, thêm nhánh cho phép người yêu cầu sửa và gửi lại khi bị trưởng phòng từ chối.
2. Trong sơ đồ 5.3, thêm trường hợp giao thiếu 10%. Bạn cần cổng nào?
3. Trong sơ đồ 5.4, thêm nhắc nợ sau 30 ngày. Hẹn giờ nên đặt ở đâu?
4. Đổi cổng AND gộp ở sơ đồ 5.3 thành XOR. Chuyện gì xảy ra với việc thanh toán?
5. Vẽ quy trình xin nghỉ phép ở nơi bạn làm hoặc học, tối đa 15 phần tử.

## 9. Tài liệu

Tra ngày 26/12/2026. Trang OMG chặn truy cập tự động nên **chưa mở kiểm được**; các DOI đã kiểm.

- OMG, đặc tả BPMN 2.0.2: <https://www.omg.org/spec/BPMN/2.0.2/>
- Chinosi M., Trombetta A. (2012), "BPMN: An introduction to the standard", *Computer Standards & Interfaces* 34(1). [DOI](https://doi.org/10.1016/j.csi.2011.06.002)
- Mendling J., Reijers H.A., van der Aalst W.M.P. (2010), "Seven process modeling guidelines (7PMG)", *Information and Software Technology* 52(2). [DOI](https://doi.org/10.1016/j.infsof.2009.08.004)
- van der Aalst W.M.P. et al. (2003), "Workflow Patterns", *Distributed and Parallel Databases* 14(1). [DOI](https://doi.org/10.1023/A:1022883727209)
- Dumas M. et al. (2018), *Fundamentals of BPM*: các chương về mô hình hóa. [DOI](https://doi.org/10.1007/978-3-662-56509-4)
- Camunda, tham khảo ký hiệu BPMN có ví dụ: <https://camunda.com/bpmn/reference/>

Sơ đồ được sinh từ [`tools/bpmn_gen.py`](../tools/bpmn_gen.py). Chạy lại script sẽ **ghi đè** các file trong `diagrams/`, nên hãy lưu bản bạn sửa tay bằng tên khác.
