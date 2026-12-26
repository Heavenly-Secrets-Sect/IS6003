# BPMN nâng cao và mô phỏng quy trình

Tài liệu bổ sung cho [11](11-bpmn.md), soạn theo slide **Bài 2: Mô hình hóa qui trình kinh doanh dùng BPMN** (GS.TS. Đỗ Phúc) và đối chiếu với sách Dumas et al. (2018), gọi tắt là **Dumas**. Ký hiệu cơ bản, cổng và 4 sơ đồ mẫu đã có ở 11 nên không nhắc lại.

| Slide | Nội dung | Ở đâu |
|---|---|---|
| 2–8, 13–15 | Khái niệm, ký hiệu, pool/lane, cổng | [11](11-bpmn.md), mục 1–3 |
| 9–10 | Quy trình qua nhiều bên, nhiều phòng | [16](16-quy-trinh-lien-chuc-nang.md) |
| 11–12 | Dữ liệu trong sơ đồ | Mục 1 |
| 16–19 | Quy trình con | Mục 2 |
| 20–22 | Các loại sự kiện | Mục 3 |
| 23–24 | Từ đoạn văn đến sơ đồ | Mục 4 |
| 25–39 | BPMN và lập trình cấu trúc | Mục 5 |
| 40–43 | Mô phỏng | Mục 6 |

## 1. Dữ liệu trong sơ đồ (artifacts)

| Phần tử | Ký hiệu | Ý nghĩa | Ví dụ |
|---|---|---|---|
| **Data object** | Tờ giấy gấp góc | Đầu vào hoặc đầu ra của một việc | Đơn mua, hóa đơn |
| **Data store** | Hình trụ | Dữ liệu còn lại **sau khi** lần chạy kết thúc | CSDL kho, danh mục nhà cung cấp |
| **Data association** | Mũi tên nét chấm | Nối dữ liệu với việc; chiều mũi tên cho biết vào hay ra | Đơn mua → Kiểm tra tồn |
| **Text annotation** | Ngoặc vuông mở | Ghi chú cho người đọc | "Chỉ áp dụng cho hàng nhập" |

- Trạng thái ghi trong ngoặc vuông: `Đơn hàng [đã xác nhận]` → `Đơn hàng [đã thanh toán]`.
- Liên kết dữ liệu **không thay thế** luồng tuần tự: vẫn phải vẽ mũi tên từ việc A sang việc B.
- Thiếu dữ liệu đầu vào thì việc chưa chạy được, dù token đã đến.
- Dữ liệu làm sơ đồ rối. Chỉ vẽ khi cần, ví dụ khi giao cho đội phát triển phần mềm.

(Dumas, mục 3.3)

## 2. Quy trình con (sub-process)

Quy trình con là một việc phức hợp, tách được thành các bước nhỏ hơn. **Task** thì không tách tiếp. Ý tưởng giống chương trình chính gọi chương trình con.

| Mục đích | Cách làm |
|---|---|
| **Phân cấp:** sơ đồ lớn thành nhiều sơ đồ nhỏ | Quy trình con nhúng trong quy trình cha |
| **Dùng chung** ở nhiều quy trình | Tách thành quy trình riêng, gọi bằng *call activity* (viền đậm) |

Ví dụ hoàn tất đơn hàng trong slide 17–18: gom các bước tìm nguyên liệu thành **Mua nguyên liệu [+]**, gom giao hàng và thu tiền thành **Giao và xuất hóa đơn [+]**. Sơ đồ cấp trên chỉ còn sáu việc:

```mermaid
flowchart LR
  S((Nhận đơn)) --> A[Kiểm tra tồn kho] --> G{"× Còn hàng?"}
  G -- "Không" --> B["Mua nguyên liệu [+]"] --> C[Sản xuất] --> M{"×"}
  G -- "Có" --> D[Lấy hàng từ kho] --> M
  M --> E[Xác nhận đơn] --> F["Giao và xuất hóa đơn [+]"] --> H[Lưu đơn] --> Z(((Hoàn tất)))
```

**Khi nào tách?** Dumas (mục 3.5) gợi ý khi vượt khoảng **30** phần tử luồng; 7PMG ở [11](11-bpmn.md#bảy-hướng-dẫn-7pmg) dùng mốc 50. Cả hai là kinh nghiệm, không phải luật. Gom các bước cùng phục vụ **một mục tiêu**, không cắt theo số lượng.

## 3. Các loại sự kiện

Sự kiện xảy ra **tức thời**, còn việc thì tốn thời gian. Đọc một sự kiện theo ba câu hỏi:

1. **Vị trí?** Viền mảnh: bắt đầu. Viền đôi: ở giữa. Viền đậm: kết thúc.
2. **Bắt hay phát?** Biểu tượng rỗng: **bắt** (chờ điều gì đó đến). Biểu tượng tô đen: **phát** (tự gửi đi).
3. **Loại gì?** Theo biểu tượng bên trong.

| Loại | Bắt đầu | Ở giữa | Kết thúc |
|---|---|---|---|
| **Không loại** | Bắt đầu, không nêu nguyên nhân | Đánh dấu một mốc | Kết thúc bình thường |
| **Thông điệp** | Nhận thông điệp thì tạo lần chạy mới | Chờ nhận, hoặc gửi đi | **Gửi** thông điệp rồi kết thúc |
| **Hẹn giờ** | Theo lịch, ví dụ 18 giờ thứ Sáu | Chờ đến thời điểm hoặc hết khoảng thời gian | Không có |
| **Lỗi** | Chỉ trong quy trình con sự kiện | Bắt lỗi, gắn trên cạnh việc | Phát lỗi |
| **Liên kết** (link) | Không có | Nối hai đoạn của sơ đồ dài | Không có |

**Bắt đầu bằng thông điệp hay bằng việc "Nhận…"?** Nếu chính thông điệp tạo ra lần chạy thì dùng sự kiện bắt đầu. Nếu quy trình đã chạy rồi mới chờ thì dùng sự kiện ở giữa.

### Xử lý điều xảy ra giữa chừng

| Tình huống | Dùng | Ví dụ |
|---|---|---|
| Liên quan **một việc**, phải dừng việc đó | Sự kiện trên cạnh, viền liền | Quá 2 ngày thì hủy chờ báo giá |
| Liên quan một việc, việc **vẫn tiếp tục** | Sự kiện trên cạnh, viền đứt | Quá 8 giờ thì nhắc người duyệt |
| Có thể xảy ra **bất cứ lúc nào** | Quy trình con sự kiện (*event sub-process*) | Khách hỏi tình trạng đơn |

(Dumas, mục 4.2–4.3)

## 4. Từ đoạn văn đến sơ đồ

Người thiết kế thường nhận một đoạn mô tả và phải chuyển thành sơ đồ. Tóm tắt bài ở slide 23:

> Quy trình bắt đầu khi nhận đơn mua (PO) và đăng ký PO. Nếu không phải ngày làm việc thì chờ đến ngày làm việc tiếp theo. Sau đó kiểm tra tính sẵn sàng và trả lời khách. Bất cứ lúc nào, khách có thể gửi yêu cầu thay đổi; khi đó chỉ đăng ký yêu cầu.

Năm bước theo Dumas (mục 5.3), áp dụng vào bài:

| Bước | Tìm gì | Kết quả |
|---|---|---|
| 1. Ranh giới | Bắt đầu, kết thúc | Nhận PO → Đã trả lời PO |
| 2. Việc và sự kiện | Động từ là việc; "khi nhận", "chờ đến" là sự kiện | Việc: đăng ký, kiểm tra, trả lời. Sự kiện: nhận PO, đến ngày làm việc, nhận yêu cầu thay đổi |
| 3. Nguồn lực, bàn giao | Ai làm | Bài không nêu, **phải hỏi lại** |
| 4. Luồng điều khiển | "Nếu", "đồng thời", "bất cứ lúc nào" | Một cổng XOR, một quy trình con sự kiện |
| 5. Bổ sung | Dữ liệu, ngoại lệ | PO, yêu cầu thay đổi |

```mermaid
flowchart LR
  S(["✉ Nhận PO"]) --> A[Đăng ký PO] --> G{"× Ngày làm việc?"}
  G -- "Không" --> T(["⏱ Đến ngày làm việc tiếp theo"]) --> M{"×"}
  G -- "Có" --> M
  M --> B[Kiểm tra tính sẵn sàng] --> C[Trả lời PO] --> E(((Đã trả lời)))
  subgraph X["Quy trình con sự kiện, không ngắt"]
    P(["✉ Nhận yêu cầu thay đổi"]) --> Q[Đăng ký thay đổi] --> R(((Đã đăng ký)))
  end
```

### Từ khóa trong văn bản

| Trong văn bản | Trong BPMN |
|---|---|
| Nếu… thì… ngược lại | XOR |
| Đồng thời, trong khi đó, không cần theo thứ tự | AND |
| Một hoặc nhiều trong các… | OR |
| Cho đến khi, lặp lại, làm lại | Vòng lặp |
| Với mỗi, tất cả nhà cung cấp | Việc đa thể hiện |
| Sau 3 ngày, mỗi thứ Sáu | Hẹn giờ |
| Khi nhận được | Sự kiện thông điệp |
| Bất cứ lúc nào | Quy trình con sự kiện |

## 5. BPMN và lập trình cấu trúc

Mỗi cấu trúc lập trình có một khối BPMN tương ứng, với **một lối vào và một lối ra**. Sơ đồ ghép từ các khối này thì dễ đọc, dễ chuyển thành chương trình.

| Cấu trúc | Mã giả | BPMN |
|---|---|---|
| Tuần tự | `T1; T2; T3` | Các việc nối tiếp |
| Rẽ nhánh | `IF c THEN T1 ELSE T2` | XOR tách, XOR gộp |
| Chỉ có THEN | `IF c THEN T1` | Như trên, một nhánh để trống |
| Nhiều nhánh | `DO CASE … END CASE` | XOR tách nhiều nhánh, có nhánh mặc định |
| IF lồng nhau | `IF … IF …` | Khối XOR nằm trong khối XOR |
| Song song | `DO PARALLEL … END PARALLEL` | AND tách, AND gộp |
| Một hoặc nhiều nhánh | Xét **từng** điều kiện, chạy song song các nhánh đúng | OR tách, OR gộp |
| Lặp | `WHILE`, `REPEAT … UNTIL` | XOR gộp ở đầu, XOR tách ở cuối |

### Hai kiểu lặp

**WHILE:** kiểm tra trước, thân vòng lặp có thể không chạy lần nào.

```mermaid
flowchart LR
  S((Bắt đầu)) --> M{"×"} --> C[Kiểm tra hồ sơ] --> G{"× Còn thiếu?"}
  G -- "Có" --> B[Bổ sung hồ sơ] --> M
  G -- "Không" --> E(((Hồ sơ đủ)))
```

**REPEAT … UNTIL:** làm trước, kiểm tra sau, thân chạy ít nhất một lần.

```mermaid
flowchart LR
  S((Bắt đầu)) --> M{"×"} --> B[Soạn công văn] --> C[Duyệt công văn] --> G{"× Đạt?"}
  G -- "Không" --> M
  G -- "Có" --> E(((Đã duyệt)))
```

Vòng lặp phải quay về cổng **XOR gộp**. Quay về cổng AND sẽ khóa chết, vì AND chờ thêm một nhánh không bao giờ đến.

### Lặp song song: việc đa thể hiện

Slide 37 vẽ năm việc "Lấy báo giá từ nhà cung cấp 1…5" giữa hai cổng AND. Cách này có hai nhược điểm: sơ đồ phình ra theo số nhà cung cấp, và phải vẽ lại khi số này đổi.

Cách gọn hơn là một việc **đa thể hiện** (*multi-instance*, ba vạch đứng ở đáy), chạy một lần cho mỗi phần tử trong danh sách. Có thể thêm điều kiện dừng sớm, ví dụ "xong khi đủ 5 báo giá" dù đã hỏi 20 nơi. (Dumas, mục 4.1.1)

### Ví dụ: hoàn tất đơn hàng

Chuyển từ sơ đồ ở slide 39:

```text
BẮT ĐẦU  // nhận đơn đặt hàng
  Kiểm tra tồn kho
  IF hết hàng THEN
    Kiểm tra nguồn nguyên liệu
    DO PARALLEL                       // cổng OR: chạy các nhánh có điều kiện đúng
      IF cần nhà cung cấp 1 THEN Yêu cầu NCC1; Nhận nguyên liệu từ NCC1
    CONCURRENT
      IF cần nhà cung cấp 2 THEN Yêu cầu NCC2; Nhận nguyên liệu từ NCC2
    END PARALLEL
    Sản xuất
  ELSE
    Lấy hàng từ kho
  ENDIF
  Xác nhận đơn
  DO PARALLEL                         // cổng AND
    Lấy địa chỉ giao; Giao hàng
  CONCURRENT
    Xuất hóa đơn; Nhận thanh toán
  END PARALLEL
  Lưu đơn
KẾT THÚC
```

Cổng OR được viết thành các `IF` độc lập chạy song song, thay cho việc liệt kê mọi tổ hợp như trong slide. Với 2 nhà cung cấp có 3 tổ hợp, với 5 nhà cung cấp đã là 2⁵ − 1 = **31**.

**Giới hạn của phép so sánh:** chương trình thường không có pool, thông điệp, chờ nhiều ngày hay sự kiện "bất cứ lúc nào". Đó là lý do cần engine riêng, xem [14](14-bpms.md).

## 6. Mô phỏng quy trình

Mô phỏng là cho máy chạy **rất nhiều lần** quy trình giả định, rồi thống kê thời gian, chi phí, mức bận và điểm nghẽn. Dùng khi công thức ở [13, mục 4.3–4.4](13-bpm.md#43-phân-tích-luồng) không đủ, thường là khi nhiều việc tranh nhau một nhóm người.

Ví dụ chạy được với năm kịch bản, cách kiểm mô hình và lỗi thường gặp ở [18, phần A](18-mo-phong-bpmn-va-bpel.md#a-mô-phỏng-bpmn).

### 6.1. Trả lời được câu hỏi gì

- Một lần chạy tốn trung bình bao nhiêu? Chi phí nằm ở vai trò nào?
- Điểm nghẽn ở đâu?
- Thêm 20% yêu cầu thì thời gian thay đổi thế nào?
- Thêm một người thì có nhanh hơn không?

### 6.2. Cần đầu vào gì

| Đầu vào | Ví dụ | Lấy từ đâu |
|---|---|---|
| Tốc độ đến | 3 hồ sơ/giờ, phân phối mũ | Log hệ thống |
| Thời gian xử lý từng việc | Trung bình 10 phút, độ lệch 2 phút | Đo mẫu, log |
| Xác suất rẽ nhánh | 80% được duyệt | Dữ liệu quá khứ |
| Nguồn lực | 2 nhân viên, chi phí theo giờ | Nhân sự |
| Lịch làm việc | 9–17 giờ, thứ Hai đến thứ Sáu | Quy định |
| Độ dài mô phỏng | 1.000 lần chạy | Người phân tích chọn |

**Chọn phân phối thời gian:**

| Phân phối | Khi nào |
|---|---|
| Cố định | Việc tự động |
| Chuẩn | Việc đơn giản, dao động đều quanh trung bình |
| Mũ | Thường nhanh nhưng thỉnh thoảng rất lâu, ví dụ thẩm định hồ sơ |

### 6.3. Ví dụ "nếu… thì…"

Tình huống tự đặt: một bộ phận duyệt hồ sơ, mỗi hồ sơ xử lý trung bình 12 phút, trung bình 4 hồ sơ đến mỗi giờ. Trường hợp một bước này đủ đơn giản để tính bằng công thức hàng đợi (M/M/1 và M/M/2), nên dùng được để **kiểm tra kết quả** của công cụ mô phỏng.

| Kịch bản | Mức bận mỗi người | Thời gian trung bình mỗi hồ sơ |
|---|---:|---:|
| Hiện tại: 1 người, 4 hồ sơ/giờ | 80% | 60 phút |
| Thêm 20% hồ sơ: 1 người, 4,8/giờ | 96% | **300 phút** |
| Thêm người: 2 người, 4/giờ | 40% | 14,3 phút |
| Thêm cả hai: 2 người, 4,8/giờ | 48% | 15,6 phút |

Thêm **20%** việc làm thời gian tăng **gấp năm**, vì bộ phận vốn đã gần đầy tải. Nhưng nếu bước này không phải điểm nghẽn thì thêm người gần như vô ích.

Công thức, với *s* là thời gian xử lý và *ρ* là mức bận mỗi người: một người, T = s / (1 − ρ); hai người, T = s / (1 − ρ²).

### 6.4. Cẩn thận khi dùng

- Kết quả chỉ tốt bằng đầu vào. Số đoán thì kết quả cũng là đoán.
- Mỗi lần chạy cho kết quả khác nhau. Chạy **nhiều lần** rồi lấy trung bình.
- Mô phỏng as-is trước và so với số liệu thật. Khớp rồi mới thử to-be.
- Người thật bị ngắt quãng, mệt và đổi cách làm; mô hình thì không.

(Dumas, mục 7.3)

### 6.5. Công cụ

| Công cụ | Ghi chú |
|---|---|
| **SAP Signavio** | Slide 40 giới thiệu; chạy một hoặc nhiều trường hợp trên sơ đồ BPMN |
| **BPSimulator** | Ảnh ở slide 43; chạy trên trình duyệt; ảnh trong slide dùng ký hiệu kiểu eEPC, không phải BPMN |
| **BIMP** | Dumas khuyên người mới bắt đầu dùng; nhận file BPMN |

Ba công cụ này **chưa được chạy thử** khi soạn tài liệu; hãy kiểm tra điều kiện sử dụng hiện tại trước khi chọn cho bài tập.

## 7. Điểm cần lưu ý khi đọc slide

Một số chỗ trong slide theo BPMN đời đầu hoặc viết gọn. So với BPMN 2.0:

| Slide | Trong slide | Hiểu theo BPMN 2.0 |
|---|---|---|
| 4, 25 | Bên dưới BPMN là BPEL / BPML | BPMN 2.0 có ngữ nghĩa thực thi và định dạng XML riêng. Ánh xạ sang BPEL chỉ áp dụng được cho một phần sơ đồ, xem [18, phần B](18-mo-phong-bpmn-va-bpel.md#b-bpel) |
| 15 | OR gộp chờ hoàn thành **tất cả** nhánh | Chỉ chờ các nhánh **đã được kích hoạt** |
| 20 | Kết thúc thông điệp: xảy ra khi **nhận** thông điệp | Quy trình **gửi** thông điệp khi kết thúc |
| 21–22 | Có sự kiện liên kết bắt đầu và kết thúc | Liên kết chỉ còn ở dạng sự kiện giữa |
| 24 | "Nhận thay đổi PO" là sự kiện giữa đứng riêng | Nên dùng quy trình con sự kiện, không ngắt (mục 4) |
| 39 | Trường hợp NCC2 ghi "Obtain… from supplier1"; thiếu bước sản xuất | Phải là supplier2; sơ đồ bên cạnh có bước sản xuất |

Khi làm bài kiểm tra, nên hỏi giảng viên dùng phiên bản nào nếu câu hỏi chạm đến các điểm này.

## 8. Bài tập

1. Viết mã giả cho sơ đồ [duyệt mua hàng đề xuất](11-bpmn.md#52-duyệt-mua-hàng-đề-xuất). Phần nào không viết được bằng IF, WHILE, PARALLEL?
2. Vẽ lại slide 37 bằng việc đa thể hiện, dừng khi đủ 3 báo giá hoặc hết 2 ngày.
3. Bài ở mục 4: nếu khách gửi thay đổi **sau** khi đã trả lời PO thì sao? Đoạn văn có trả lời không?
4. Ở mục 6.3, tính thời gian trung bình khi một người nhận 4,5 hồ sơ/giờ.
5. Chuyển đoạn sau thành BPMN: "Mỗi thứ Hai, kho kiểm tồn. Mặt hàng nào dưới mức tối thiểu thì lập đề nghị mua. Trưởng kho duyệt; nếu không đạt thì sửa và gửi lại. Quá 2 ngày chưa duyệt thì nhắc."

<details>
<summary>Đáp án bài 4</summary>

Mức bận = 4,5 × 12 / 60 = 90%. T = 12 / (1 − 0,9) = **120 phút**, gấp đôi hiện tại dù chỉ thêm 12,5% hồ sơ.

</details>

## 9. Tài liệu

- Đỗ Phúc (2026), slide *Bài 2: Mô hình hóa qui trình kinh doanh dùng BPMN*, Trường ĐH Công nghệ Thông tin, ĐHQG-HCM. Tài liệu lớp, không lưu trong repo.
- Dumas M., La Rosa M., Mendling J., Reijers H.A. (2018), *Fundamentals of Business Process Management*, 2nd ed., Springer. Đọc chương 3, 4; mục 5.3, 7.3. [DOI](https://doi.org/10.1007/978-3-662-56509-4)
