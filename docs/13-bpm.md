# BPM: quản lý quy trình nghiệp vụ

**BPM** (Business Process Management) là cách doanh nghiệp **liên tục** phát hiện, phân tích, cải tiến, vận hành và giám sát các quy trình của mình. BPM là một hoạt động quản lý, không phải một phần mềm và không phải một dự án làm một lần.

Đọc trước: [10](10-quy-trinh-doanh-nghiep.md) về quy trình. Liên quan: [11](11-bpmn.md) về ký hiệu, [12](12-so-do-va-dac-ta-quy-trinh.md) về đặc tả, [04](04-bpm-bpr-va-ai.md) về AI. Ví dụ và số liệu là tự đặt.

## 1. Vị trí của BPM

```mermaid
flowchart LR
  CL[Chiến lược] -- "mục tiêu" --> BPM[BPM<br/>quản lý quy trình]
  BPM -- "vẽ bằng" --> BPMN[BPMN]
  BPM -- "thay đổi lớn" --> BPR[BPR]
  BPM -- "chạy trên" --> IT[ERP, BPMS, RPA]
  IT -- "dữ liệu thực tế" --> PM[Process mining, BI]
  PM -- "phát hiện" --> BPM
```

| | BPM | ERP | BPMS | RPA |
|---|---|---|---|---|
| Là gì | Phương pháp quản lý | Phần mềm nghiệp vụ tích hợp | Phần mềm chạy và theo dõi quy trình | Robot phần mềm thao tác giao diện |
| Quy trình nằm ở | Tài liệu, con người | Dựng sẵn trong phân hệ | Mô hình tự thiết kế | Kịch bản thao tác |
| Hợp với | Mọi quy trình | Quy trình phổ biến: kế toán, kho | Quy trình riêng, đi qua nhiều hệ thống | Việc lặp lại, hệ thống cũ không có API |
| Rủi ro | Dừng ở giấy tờ | Ép theo quy trình chuẩn | Tốn công xây dựng, tích hợp | Hỏng khi giao diện đổi |

Một cách phối hợp hay gặp: ERP giữ giao dịch chuẩn, BPMS điều phối phần đi qua nhiều hệ thống, RPA vá tạm chỗ chưa có API.

## 2. Vòng đời BPM

Theo Dumas et al. (2018), diễn giải lại:

```mermaid
flowchart TD
  A["1. Nhận diện<br/>Có những quy trình nào, chọn cái nào?"] --> B["2. Khám phá<br/>Đang làm thế nào?"]
  B --> C["3. Phân tích<br/>Vấn đề ở đâu, vì sao?"]
  C --> D["4. Thiết kế lại<br/>Nên làm thế nào?"]
  D --> E["5. Triển khai<br/>Đổi con người và hệ thống"]
  E --> F["6. Giám sát<br/>Có đạt mục tiêu không?"]
  F -- "lệch mục tiêu" --> C
  F -- "bối cảnh đổi" --> A
```

| Bước | Sản phẩm | Áp vào ví dụ duyệt mua hàng |
|---|---|---|
| 1. Nhận diện | Bản đồ quy trình, danh sách ưu tiên | Chọn duyệt mua hàng vì chậm và làm nhiều |
| 2. Khám phá | Sơ đồ as-is | [Sơ đồ hiện trạng](11-bpmn.md#51-duyệt-mua-hàng-hiện-trạng) |
| 3. Phân tích | Danh sách vấn đề, nguyên nhân, số đo | Chờ 50 giờ, xử lý 1,8 giờ |
| 4. Thiết kế lại | Sơ đồ to-be, đánh đổi | [Sơ đồ đề xuất](11-bpmn.md#52-duyệt-mua-hàng-đề-xuất) |
| 5. Triển khai | Đặc tả, cấu hình, đào tạo | [Bản đặc tả](12-so-do-va-dac-ta-quy-trinh.md#10-bản-đặc-tả-quy-trình) |
| 6. Giám sát | Dashboard, hành động khắc phục | Mục 6 bên dưới |

## 3. Chọn quy trình để cải tiến

Không làm tất cả cùng lúc. Chấm điểm 1–5 theo ba tiêu chí:

- **Tầm quan trọng** với chiến lược (trọng số 0,4).
- **Mức độ có vấn đề** (0,3).
- **Tính khả thi** của thay đổi (0,3).

| Quy trình | Quan trọng | Có vấn đề | Khả thi | Tổng |
|---|---:|---:|---:|---:|
| Duyệt mua hàng | 5 | 4 | 4 | **4,4** |
| Tính lương | 4 | 2 | 3 | 3,1 |
| Tuyển dụng | 2 | 3 | 2 | 2,3 |

Quy trình rất quan trọng, nhiều vấn đề nhưng khả thi thấp thì chưa bỏ qua: hãy tìm phần nhỏ làm trước được.

## 4. Phân tích quy trình

### 4.1. Phân tích giá trị

Xếp từng bước vào một trong ba loại:

| Loại | Câu hỏi | Ví dụ | Xử lý |
|---|---|---|---|
| **VA**, tạo giá trị | Khách hàng có sẵn lòng trả tiền cho nó? | Giao đúng hàng cần | Giữ, làm tốt hơn |
| **BVA**, cần cho doanh nghiệp | Pháp luật hoặc kiểm soát có đòi hỏi? | Kiểm tra ngân sách | Giảm tối đa, tự động hóa |
| **NVA**, không tạo giá trị | Bỏ đi có ai phàn nàn? | Chờ, nhập lại dữ liệu, chuyển giấy | Loại bỏ |

### 4.2. Tìm nguyên nhân gốc

**5 Whys** cho tình huống giám đốc duyệt chậm:

1. Vì sao đơn chờ 12 giờ? Giám đốc chỉ duyệt vào cuối ngày.
2. Vì sao cuối ngày? Có quá nhiều đơn, phải gom lại.
3. Vì sao nhiều đơn? Mọi đơn đều qua giám đốc.
4. Vì sao mọi đơn? Quy định không có hạn mức.
5. Vì sao không có? Quy định viết khi công ty còn nhỏ, chưa ai rà lại.

Nguyên nhân gốc là **quy tắc lỗi thời**, không phải giám đốc chậm. Nhắc giám đốc duyệt nhanh hơn sẽ không giải quyết được.

**Biểu đồ xương cá** giúp không bỏ sót nhóm nguyên nhân:

```mermaid
flowchart LR
  CN["Con người<br/>thiếu người thay thế"] --> KQ[Duyệt mua chậm]
  QT["Quy tắc<br/>không có hạn mức"] --> KQ
  HT["Hệ thống<br/>duyệt qua email"] --> KQ
  DL["Dữ liệu<br/>không thấy ngân sách còn lại"] --> KQ
  DO["Đo lường<br/>không ai theo dõi thời gian"] --> KQ
```

### 4.3. Phân tích luồng

Tính thời gian chu trình trung bình từ cấu trúc sơ đồ:

| Cấu trúc | Công thức |
|---|---|
| Tuần tự | T₁ + T₂ + … |
| XOR | p₁T₁ + p₂T₂ + … |
| AND | max(T₁, T₂, …) |
| Làm lại với xác suất r | T / (1 − r) |

Ví dụ: nhận hồ sơ 10 phút; song song kiểm pháp lý 30 và kiểm năng lực 45; sau đó 80% hồ sơ duyệt nhanh 5 phút, 20% họp 60 phút.

T = 10 + max(30, 45) + (0,8 × 5 + 0,2 × 60) = **71 phút**.

Muốn nhanh hơn phải rút việc kiểm năng lực; rút việc kiểm pháp lý không có tác dụng gì. Ví dụ về làm lại: một bước 20 phút, 25% phải làm lại, thực tế tốn 20 / 0,75 ≈ **26,7 phút**.

Công thức AND lấy max của các giá trị trung bình nên chỉ **gần đúng** khi thời gian biến động: giá trị thật thường cao hơn.

### 4.4. Hàng đợi: vì sao bận 95% là quá bận

Với mô hình đơn giản nhất (M/M/1: một người xử lý, việc đến ngẫu nhiên), thời gian trung bình = thời gian xử lý / (1 − mức bận). Xử lý mỗi đơn 10 phút:

| Mức bận | Thời gian trung bình mỗi đơn |
|---:|---:|
| 50% | 20 phút |
| 80% | 50 phút |
| 90% | 100 phút |
| 95% | 200 phút |

Từ 80% lên 95%, thời gian tăng **gấp bốn** dù tốc độ làm không đổi. Dùng nhân sự hết công suất thường làm quy trình chậm đi. Khi quy trình phức tạp hơn, dùng **mô phỏng** ([17, mục 6](17-bpmn-nang-cao-va-mo-phong.md#6-mô-phỏng-quy-trình)).

## 5. Từ to-be đến thực tế

### 5.1. Chọn cách triển khai

```mermaid
flowchart TD
  A{Bỏ hẳn bước này được không?} -- Có --> A1[Bỏ]
  A -- Không --> B{ERP chuẩn có sẵn?}
  B -- Có --> B1[Cấu hình ERP]
  B -- Không --> C{Đi qua nhiều hệ thống?}
  C -- Có --> C1[BPMS hoặc workflow]
  C -- Không --> D{Lặp lại, theo quy tắc rõ?}
  D -- Có --> D1[Tự động hóa: API trước, RPA sau]
  D -- Không --> D2[Người làm, AI hỗ trợ gợi ý]
```

Câu hỏi đầu tiên luôn là **bỏ được không**. Tự động hóa một bước thừa chỉ làm lãng phí nhanh hơn.

### 5.2. Kiến trúc BPMS

Chi tiết và ví dụ chạy được: [14](14-bpms.md).

```mermaid
flowchart LR
  M[Công cụ mô hình hóa] --> R[(Kho mô hình)]
  R --> E[Engine thực thi]
  E --> W[Danh sách việc của người dùng]
  E --> S[ERP, email, dịch vụ khác]
  E --> L[(Nhật ký thực thi)]
  L --> D[Dashboard, process mining]
```

### 5.3. Quản lý thay đổi

Quy trình mới thất bại chủ yếu khi người dùng vẫn làm theo cách cũ. Tối thiểu cần:

- Mời người trực tiếp làm tham gia từ bước khám phá.
- Giải thích **họ được gì và mất gì**. Trưởng phòng mất quyền duyệt một số đơn thì phải nói rõ lý do.
- Chạy thử ở một bộ phận, có ngày **tắt cách cũ**.
- Đo và công bố kết quả sau 30 và 90 ngày.

## 6. Giám sát

| KPI | Trước | Mục tiêu | Ngưỡng hành động |
|---|---:|---:|---|
| Thời gian chu trình trung bình | 51,8 giờ | < 20 giờ | > 25 giờ trong 2 tuần liền |
| Tỷ lệ luồng nhanh | 0% | ≥ 70% | < 55% |
| Đơn hợp thức hóa sau | chưa đo | < 2% | > 5% |
| Đơn tách nhỏ bị phát hiện | chưa đo | 0 | Từ 1 trở lên |

Đọc số liệu cho đúng:

- **Nhìn phân bố, không chỉ trung bình.** Trung bình 18,5 giờ có thể gồm 70% đơn 4 giờ và 30% đơn hơn 50 giờ. Nên báo cáo thêm trung vị và phân vị 90.
- **Đi theo cặp:** đo tốc độ cùng với chất lượng, nếu không sẽ có người duyệt bừa cho nhanh.
- **Định luật Goodhart:** khi chỉ số thành mục tiêu, người ta sẽ tối ưu chỉ số. KPI "tỷ lệ luồng nhanh" khuyến khích tách đơn, vì vậy mới có dòng cuối bảng.

## 7. Tổ chức BPM

### 7.1. Vai trò

| Vai trò | Trách nhiệm |
|---|---|
| Lãnh đạo bảo trợ | Cấp nguồn lực, gỡ xung đột giữa các phòng |
| **Chủ quy trình** | Chịu trách nhiệm kết quả **đầu cuối**, có quyền thay đổi quy trình |
| Chuyên viên phân tích | Khảo sát, vẽ, đo, đề xuất |
| Người tham gia | Làm việc hằng ngày, phát hiện vấn đề |
| Đội CNTT | Cấu hình, tích hợp, dữ liệu |
| Nhóm BPM trung tâm (CoE) | Phương pháp, chuẩn, kho quy trình |

Vướng mắc hay gặp: chủ quy trình **có trách nhiệm nhưng không có quyền** với các phòng khác.

### 7.2. Sáu yếu tố cốt lõi

Theo Rosemann & vom Brocke (2014):

| Yếu tố | Câu hỏi tự kiểm |
|---|---|
| Gắn với chiến lược | Quy trình này phục vụ mục tiêu nào? |
| Quản trị | Ai có quyền quyết định thay đổi? |
| Phương pháp | Có cách vẽ và phân tích thống nhất không? |
| Công nghệ | Hệ thống có hỗ trợ và ghi log không? |
| Con người | Có đủ kỹ năng không? |
| Văn hóa | Báo cáo vấn đề có bị phạt không? |

Hai yếu tố cuối thường bị bỏ quên khi dự án do CNTT dẫn dắt.

### 7.3. Mức trưởng thành

Thang năm mức thường gặp, bắt nguồn từ các mô hình kiểu CMM:

| Mức | Dấu hiệu |
|---|---|
| 1. Tự phát | Mỗi người một cách, phụ thuộc cá nhân |
| 2. Lặp lại được | Từng phòng có cách làm ổn định |
| 3. Chuẩn hóa | Quy trình đầu cuối được mô tả, có chủ |
| 4. Đo lường | Quản lý bằng số liệu |
| 5. Tối ưu | Cải tiến liên tục, thử nghiệm có kiểm soát |

Röglinger et al. (2012) rà soát các mô hình trưởng thành BPM và chỉ ra rằng chúng còn **hạn chế về hướng dẫn hành động**. Hãy dùng để chẩn đoán, đừng coi "lên mức 5" là mục tiêu.

## 8. BPM trong bối cảnh mới

- **Process mining** thay một phần phỏng vấn ở bước khám phá, nhưng không thấy được việc làm ngoài hệ thống.
- **AI** giúp dự đoán trễ hạn, gợi ý bước tiếp theo, tạo bản nháp sơ đồ từ văn bản. Người vẫn phải kiểm tra. Xem Dumas et al. (2023) và Calvanese et al. (2026) ở [08](08-tai-lieu-bac-thac-si.md).
- **Quy trình linh hoạt:** quy trình tri thức (tư vấn, nghiên cứu) khó vẽ trước toàn bộ. Cố chuẩn hóa chặt sẽ phản tác dụng.
- Beverungen et al. (2020) bàn về các **nghịch lý** của BPM khi mọi thứ kết nối, hợp để đọc phản biện.

## 9. Sai lầm thường gặp

1. Vẽ hàng trăm sơ đồ rồi không ai dùng.
2. Mua phần mềm trước, tìm vấn đề sau.
3. Chỉ phỏng vấn quản lý.
4. Tối ưu từng phòng, làm chậm toàn tuyến.
5. Kết thúc khi go-live, không giám sát.
6. Đổ lỗi cho người khi nguyên nhân là quy tắc.

## 10. Câu hỏi tự ôn

1. Phân biệt BPM, BPR, BPMN và BPMS bằng một ví dụ của bạn.
2. Phân loại VA, BVA, NVA cho sáu bước ở [sơ đồ as-is](11-bpmn.md#51-duyệt-mua-hàng-hiện-trạng).
3. Ở mục 4.3, nếu 40% hồ sơ phải họp thì thời gian trung bình là bao nhiêu?
4. Một nhân viên bận 90%. Giảm thời gian xử lý mỗi đơn từ 10 xuống 9 phút, lượng đơn giữ nguyên. Mức bận mới và thời gian trung bình mới là bao nhiêu? Vì sao cải thiện lớn như vậy?
5. Chọn một KPI và chỉ ra cách người ta có thể "lách" nó.
6. Nơi bạn làm hoặc học đang ở mức trưởng thành nào? Nêu bằng chứng.

<details>
<summary>Đáp án câu 3 và 4</summary>

- Câu 3: 10 + 45 + (0,6 × 5 + 0,4 × 60) = **82 phút**.
- Câu 4: mức bận giảm còn 0,9 × 9/10 = 81%. Thời gian trung bình = 9 / (1 − 0,81) ≈ **47,4 phút**, so với 100 phút trước đó. Khi gần quá tải, một chút dư công suất làm hàng đợi ngắn đi rất nhiều.

</details>

## 11. Tài liệu

Các DOI đã kiểm ngày 26/12/2026; chưa đọc lại toàn văn.

- Dumas M. et al. (2018), *Fundamentals of Business Process Management*, 2nd ed. **Sách chính cho phần này.** [DOI](https://doi.org/10.1007/978-3-662-56509-4)
- van der Aalst W.M.P. (2013), "Business Process Management: A Comprehensive Survey", *ISRN Software Engineering*. [DOI](https://doi.org/10.1155/2013/507984)
- vom Brocke J. et al. (2014), "Ten principles of good business process management", *BPMJ* 20(4). [DOI](https://doi.org/10.1108/BPMJ-06-2013-0074)
- Rosemann M., vom Brocke J. (2014), "The Six Core Elements of Business Process Management", *Handbook on BPM 1*. [DOI](https://doi.org/10.1007/978-3-642-45100-3_5)
- Röglinger M., Pöppelbuß J., Becker J. (2012), "Maturity models in business process management", *BPMJ* 18(2). [DOI](https://doi.org/10.1108/14637151211225225)
- Beverungen D. et al. (2020), "Seven Paradoxes of Business Process Management in a Hyper-Connected World", *BISE*. [DOI](https://doi.org/10.1007/s12599-020-00646-z)
