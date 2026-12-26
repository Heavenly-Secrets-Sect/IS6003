# BPMS: hệ thống quản lý quy trình nghiệp vụ

**BPMS** (Business Process Management System) là phần mềm **đọc mô hình quy trình và điều khiển việc thực hiện nó**: giao việc cho đúng người, gọi hệ thống khác, theo dõi thời hạn, ghi nhật ký. Tên mới hay gặp trên thị trường: *process orchestration*, *digital process automation*.

Đọc trước: [11](11-bpmn.md) (BPMN), [13](13-bpm.md) (BPM). Quy trình ví dụ là tình huống tự đặt.

## 1. BPMS giải quyết điều gì

| Không có BPMS | Có BPMS |
|---|---|
| Luồng duyệt nằm trong email và trí nhớ | Luồng nằm trong mô hình, hệ thống tự chuyển việc |
| Không biết đơn đang ở đâu | Xem được từng đơn đang ở bước nào |
| Đổi quy tắc phải sửa code ở nhiều nơi | Sửa mô hình hoặc bảng quyết định |
| Trễ hạn mới biết | Tự nhắc, tự chuyển cấp |
| Kiểm toán phải gom chứng từ | Có nhật ký đầy đủ |

Ý tưởng cốt lõi là **tách logic luồng khỏi code nghiệp vụ**.

## 2. Kiến trúc

```mermaid
flowchart TB
  subgraph TK["Thiết kế"]
    M[Công cụ vẽ BPMN, DMN]
  end
  subgraph CH["Vận hành"]
    R[(Kho mô hình<br/>có phiên bản)] --> E[Engine]
    E <--> DB[(Trạng thái<br/>và biến)]
    E --> T[Danh sách việc]
    E --> J[Bộ hẹn giờ, hàng đợi]
    E <--> C[Connector, API]
    E --> L[(Nhật ký)]
  end
  subgraph QT["Quản trị"]
    A[Màn hình theo dõi, xử lý sự cố]
    B[Báo cáo, process mining]
  end
  M -- "triển khai" --> R
  T <--> U[Người dùng]
  C <--> X[ERP, email, ngân hàng]
  L --> B
  E --> A
```

| Thành phần | Việc |
|---|---|
| **Engine** | Di chuyển token, giữ trạng thái, bảo đảm không mất việc khi hệ thống khởi động lại |
| **Danh sách việc** | Giao, nhận, ủy quyền việc cho người dùng |
| **Bộ hẹn giờ** | Đến hạn, nhắc việc, thử lại khi lỗi |
| **Connector** | Gọi REST, gửi email, đọc ghi ERP |
| **Rule engine** | Chạy bảng quyết định DMN |
| **Màn hình vận hành** | Xem đơn bị kẹt, sửa dữ liệu, chạy lại |

## 3. Các khái niệm khi chạy

| Khái niệm | Nghĩa | Ví dụ |
|---|---|---|
| **Process definition** | Mô hình đã triển khai, có phiên bản | Duyệt mua hàng v3 |
| **Process instance** | Một lần chạy | Yêu cầu mua số 007 |
| **Token** | Vị trí đang thực hiện | Đang ở "Duyệt yêu cầu" |
| **Variable** | Dữ liệu của lần chạy | `gia_tri = 5000000` |
| **User task** | Việc chờ người làm | Trưởng phòng duyệt |
| **Job / service task** | Việc hệ thống làm | Kiểm tra ngân sách |
| **Incident** | Lần chạy bị kẹt do lỗi | ERP không phản hồi |
| **Correlation** | Ghép thông điệp vào đúng lần chạy | Hóa đơn ghi mã đơn mua PO-007 |

Vòng đời một user task:

```mermaid
stateDiagram-v2
  Tao: Đã tạo
  Nhan: Đã nhận
  Xong: Hoàn thành
  Huy: Bị hủy
  [*] --> Tao
  Tao --> Nhan: nhận việc
  Nhan --> Tao: trả lại nhóm
  Nhan --> Xong: hoàn thành
  Tao --> Huy: hủy
  Nhan --> Huy: hủy
  Xong --> [*]
  Huy --> [*]
```

Việc bị hủy khi cả quy trình bị hủy hoặc hết hạn. Người đã nhận có thể ủy quyền cho người khác.

## 4. Từ sơ đồ đến quy trình chạy được

Sơ đồ phân tích ở [11](11-bpmn.md) **chưa chạy được** trên engine thật. Cần bổ sung:

| Phần tử | Bổ sung |
|---|---|
| Cổng XOR | Điều kiện trên từng nhánh, một nhánh mặc định |
| User task | Người hoặc nhóm được giao, form, hạn |
| Service task | Đoạn code hoặc connector được gọi |
| Business rule task | Mã bảng quyết định |
| Hẹn giờ | Thời lượng, ví dụ `PT8H` (8 giờ, chuẩn ISO 8601) |
| Thông điệp | Tên và khóa để ghép đúng lần chạy |

Ví dụ rút gọn theo cú pháp của Flowable (**minh họa, chưa chạy**; mỗi engine có phần mở rộng riêng):

```xml
<userTask id="duyetYeuCau" name="Duyệt yêu cầu" flowable:candidateGroups="truong_phong"/>

<boundaryEvent id="qua8Gio" attachedToRef="duyetYeuCau" cancelActivity="false">
  <timerEventDefinition><timeDuration>PT8H</timeDuration></timerEventDefinition>
</boundaryEvent>

<exclusiveGateway id="luongNao" default="diThuong"/>
<sequenceFlow id="diNhanh" sourceRef="luongNao" targetRef="gopLuong">
  <conditionExpression xsi:type="tFormalExpression">${luong == 'NHANH'}</conditionExpression>
</sequenceFlow>
<sequenceFlow id="diThuong" sourceRef="luongNao" targetRef="xinBaoGia"/>
```

BPMN là chuẩn nên **hình vẽ** chuyển được giữa các công cụ, nhưng phần cấu hình thực thi thì thường phải làm lại. Đây là một dạng phụ thuộc nhà cung cấp.

## 5. Thử ngay: engine thu nhỏ

[`tools/mini_bpms.py`](../tools/mini_bpms.py) là engine khoảng 150 dòng Python, viết để **học**. Nó đọc thẳng [`02-duyet-mua-hang-to-be.bpmn`](../diagrams/02-duyet-mua-hang-to-be.bpmn), không cần cài thêm gì:

```bash
python3 tools/mini_bpms.py          # chạy các kịch bản
python3 tools/mini_bpms.py --log    # xuất nhật ký CSV
```

Kết quả đã chạy ngày 26/12/2026 (thời gian là mô phỏng):

| # | Kịch bản | Kết cục | Luồng | Giờ | Nhắc |
|---|---|---|---|---:|---:|
| 1 | 5 triệu, đủ điều kiện | Đã gửi đơn mua | Nhanh | 4,2 | 0 |
| 2 | Nhà cung cấp mới | Đã gửi đơn mua | Thường | 33,2 | 0 |
| 3 | Đúng 20 triệu | Đã gửi đơn mua | Nhanh | 4,2 | 0 |
| 4 | Thiếu ngân sách | Thiếu ngân sách | – | 0,2 | 0 |
| 5 | Tự duyệt | Bị chặn theo BR-01 | – | 4,2 | 0 |
| 6 | Tách đơn 15 + 15 triệu | Đã gửi đơn mua | Thường | 33,2 | 0 |
| 7 | Duyệt sau 10 giờ | Đã gửi đơn mua | Nhanh | 10,2 | **1** |

Luồng thường ở đây là 33,2 giờ, thấp hơn 51,8 giờ dùng ở [10, mục 6](10-quy-trinh-doanh-nghiep.md#6-ví-dụ-phân-tích-duyệt-mua-hàng), vì ngân sách và tạo đơn đã tự động. Ước tính ở tài liệu 10 giữ nguyên thời gian cũ cho luồng thường nên **thận trọng hơn**.

Nhật ký của kịch bản 7, đúng dạng *event log* mà process mining cần:

```text
case_id,activity,resource,timestamp
007,"Chọn hàng, lập yêu cầu",Người yêu cầu,2027-01-04 08:12
007,Kiểm tra ngân sách,Hệ thống ERP,2027-01-04 08:12
007,Quá 8 giờ,Trưởng phòng,2027-01-04 16:12
007,Gửi nhắc việc,Trưởng phòng,2027-01-04 16:12
007,Đã nhắc,Trưởng phòng,2027-01-04 16:12
007,Duyệt yêu cầu,Trưởng phòng,2027-01-04 18:12
007,Xác định luồng duyệt,Hệ thống ERP,2027-01-04 18:12
007,Tạo và gửi đơn mua,Hệ thống ERP,2027-01-04 18:12
007,Đã gửi đơn mua,Hệ thống ERP,2027-01-04 18:12
```

Engine này **thiếu** những thứ làm nên một BPMS thật: lưu trạng thái, chạy đồng thời, phân quyền, form, thử lại khi lỗi, quản lý phiên bản, cổng AND và thông điệp. Giờ mô phỏng cũng chạy liên tục, chưa tính giờ làm việc.

## 6. BPMS và workflow trong ERP

| Tình huống | Nên dùng |
|---|---|
| Duyệt đơn mua trong ERP, một hai cấp | Workflow có sẵn của ERP |
| Quy trình đi qua ERP, CRM, email và đối tác | BPMS |
| Quy trình đổi thường xuyên, cần thấy trạng thái | BPMS |
| Hệ thống cũ không có API | RPA, có thể do BPMS điều phối |
| Chỉ vài đơn mỗi tháng | Biểu mẫu và email là đủ |

Nguyên tắc phân vai: **ERP giữ dữ liệu gốc và bút toán; BPMS giữ trạng thái luồng.** Biến trong BPMS chỉ nên chứa mã đơn và vài giá trị cần để rẽ nhánh. Sao chép cả đơn hàng sang BPMS sẽ sinh hai bản dữ liệu lệch nhau.

```mermaid
sequenceDiagram
  participant B as BPMS
  participant E as ERP
  actor T as Trưởng phòng
  B->>E: Lấy yêu cầu mua 007
  E-->>B: Giá trị, nhà cung cấp
  B->>T: Giao việc duyệt
  T-->>B: Đồng ý
  B->>E: Tạo đơn mua (kèm khóa chống trùng 007)
  alt Thành công
    E-->>B: Mã PO-007
  else Lỗi mạng
    B->>E: Thử lại với cùng khóa
    E-->>B: Mã PO-007, không tạo đơn thứ hai
  end
```

## 7. Các vấn đề kỹ thuật quan trọng

- **Idempotency (chống trùng):** engine có thể gọi lại một việc khi lỗi. Lệnh tạo đơn hoặc trả tiền phải kèm khóa để gọi hai lần vẫn chỉ có một kết quả.
- **Giao dịch dài:** quy trình kéo dài nhiều ngày nên không thể rollback như cơ sở dữ liệu. Dùng **hành động bù trừ** (*compensation*, mẫu *saga*): đã giữ ngân sách mà đơn bị từ chối thì nhả ngân sách.
- **Đổi phiên bản:** có 50 đơn đang chạy v2 khi triển khai v3. Chọn: để chạy hết theo v2 (an toàn, mặc định), hoặc di chuyển sang v3 (phải ánh xạ từng bước).
- **Lỗi nghiệp vụ và lỗi kỹ thuật:** thiếu ngân sách là **nhánh trong sơ đồ**; mất mạng là **thử lại rồi báo sự cố**. Đừng vẽ lỗi mạng vào BPMN.
- **Bảo mật:** nhật ký và biến có thể chứa dữ liệu cá nhân. Phân quyền cả màn hình vận hành, không chỉ danh sách việc.

## 8. Sản phẩm

Tra ngày **26/12/2026**; giấy phép thay đổi nhanh, hãy kiểm lại trước khi chọn.

| Sản phẩm | Giấy phép | Ghi chú |
|---|---|---|
| [Flowable](https://github.com/flowable/flowable-engine) | Apache 2.0 | BPMN, CMMN, DMN; bản engine mở mới nhất là 8.0.0 (02/2026); có bản thương mại riêng |
| [Operaton](https://github.com/operaton/operaton) | Apache 2.0 | Nhánh cộng đồng nối tiếp Camunda 7; bản 2.2.3 (12/2026) |
| [CIB seven](https://github.com/cibseven/cibseven) | Apache 2.0 | Một nhánh khác của Camunda 7; bản 3.0.0 (11/2026) |
| [Camunda 8](https://github.com/camunda/camunda) | Bản tự cài cần **mua giấy phép khi chạy production** ([chi tiết](https://docs.camunda.io/docs/reference/licenses/)) | Miễn phí cho môi trường không phải production; có SaaS |
| [Bonita](https://github.com/bonitasoft/bonita-engine) | LGPL 2.1 (engine) | Có công cụ dựng ứng dụng |
| [SpiffWorkflow](https://github.com/sartography/SpiffWorkflow) | LGPL 3.0 | Thư viện Python, hợp để nhúng và thử nghiệm |

> **Camunda 7 Community đã ngừng phát triển** từ tháng 10/2025, không còn cả bản vá bảo mật; bản Enterprise được hỗ trợ đến 04/2030 ([thông báo](https://camunda.com/blog/2025/02/camunda-7-enterprise-end-of-life-extension/)). Rất nhiều hướng dẫn trên mạng vẫn dùng Camunda 7: khái niệm còn đúng, nhưng đừng bắt đầu dự án mới trên đó.

Nhóm thương mại lớn: Appian, Pega, IBM, ServiceNow, Microsoft Power Automate (mỗi sản phẩm hỗ trợ BPMN ở mức khác nhau, chưa kiểm trong tài liệu này).

**Đề xuất cho đồ án:** Flowable hoặc Operaton nếu nhóm quen Java; SpiffWorkflow nếu quen Python. Vẽ bằng bpmn.io.

### Tiêu chí chọn cho doanh nghiệp

1. Hỗ trợ BPMN và DMN đến đâu, có xuất được mô hình không?
2. Tích hợp với ERP đang dùng.
3. Ai sẽ xây dựng: lập trình viên hay người dùng nghiệp vụ (low-code)?
4. Chi phí theo người dùng, theo lượt chạy hay theo máy chủ? Tính ở quy mô 3 năm tới.
5. Nơi lưu dữ liệu, giấy phép, thời hạn hỗ trợ.

## 9. AI trong BPMS

- **Trước khi chạy:** LLM tạo bản nháp BPMN từ mô tả bằng lời. Người phải kiểm nhánh thiếu và cổng gộp.
- **Trong khi chạy:** AI là **một service task** trong quy trình, ví dụ phân loại hóa đơn. Sơ đồ quy định khi độ tin cậy thấp thì chuyển người.
- **Tác tử AI (agent):** tự chọn bước tiếp theo trong một phạm vi. BPMS đóng vai khung kiểm soát: giới hạn quyền, bắt buộc duyệt ở bước rủi ro, ghi nhật ký. Xem Calvanese et al. (2026) ở [08](08-tai-lieu-bac-thac-si.md).

Nguyên tắc: thao tác **không đảo ngược** (trả tiền, gửi đơn) luôn qua quy tắc cứng hoặc người duyệt.

## 10. Bài tập

1. Chạy `mini_bpms.py`, đổi `HAN_MUC` thành 10 triệu. Kịch bản nào đổi kết quả?
2. Thêm kịch bản giám đốc từ chối (gợi ý: `'gd': False` và nhà cung cấp mới). Kết cục mong đợi là gì?
3. Sửa sơ đồ trên bpmn.io, lưu tên khác, rồi cho engine đọc file đó. Đổi tên nhánh "Có" thành "Đồng ý" thì chuyện gì xảy ra, và engine thật tránh lỗi này thế nào?
4. Thêm cổng AND vào engine để chạy được sơ đồ 03. Cần lưu thêm thông tin gì cho cổng gộp?
5. Với quy trình mua hàng, chỉ ra hai bước cần khóa chống trùng và một bước cần hành động bù trừ.

<details>
<summary>Đáp án câu 1 và 2</summary>

- Câu 1: kịch bản 3 (đúng 20 triệu) chuyển sang luồng **Thường**, nên chương trình báo LỖI so với kỳ vọng cũ. Các kịch bản khác giữ nguyên.
- Câu 2: "Giám đốc từ chối", đi luồng Thường.

</details>

## 11. Tài liệu

- Weske M. (2019), *Business Process Management: Concepts, Languages, Architectures*, 3rd ed., Springer. Sách mạnh về **kiến trúc và thực thi**. [DOI](https://doi.org/10.1007/978-3-662-59432-2)
- Dumas M. et al. (2018), *Fundamentals of BPM*: các chương về hệ thống và triển khai quy trình. [DOI](https://doi.org/10.1007/978-3-662-56509-4)
- vom Brocke J., Rosemann M. (eds., 2015), *Handbook on Business Process Management 2*, Springer. [DOI](https://doi.org/10.1007/978-3-642-45103-4)
- van der Aalst W.M.P., Bichler M., Heinzl A. (2018), "Robotic Process Automation", *BISE* 60(4). [DOI](https://doi.org/10.1007/s12599-018-0542-4)
- Camunda, [Best practices](https://docs.camunda.io/docs/components/best-practices/best-practices-overview/): kinh nghiệm thực tế, đọc được dù không dùng Camunda.
- [Tài liệu Flowable mã nguồn mở](https://www.flowable.com/open-source/docs/).

Các DOI và giấy phép đã kiểm; sách chưa đọc lại toàn văn.
