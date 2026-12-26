# Mô phỏng BPMN và BPEL

Hai chủ đề được nhắc ngắn trong slide Bài 2 (slide 4, 25, 40–43). Phần A đi sâu hơn [17, mục 6](17-bpmn-nang-cao-va-mo-phong.md#6-mô-phỏng-quy-trình); phần B giải thích BPEL và quan hệ với BPMN.

| | Mô phỏng | Thực thi (BPEL, BPMS) |
|---|---|---|
| Mục đích | **Dự đoán** trước khi đổi quy trình | **Chạy** quy trình thật |
| Dữ liệu | Giả định: phân phối, xác suất | Đơn hàng, khách hàng thật |
| Thời gian | Đồng hồ ảo, vài giây cho hàng nghìn hồ sơ | Thời gian thật, có thể nhiều tuần |
| Kết quả | Thời gian, mức bận, chi phí dự kiến | Đơn được xử lý, nhật ký thực thi |

## A. Mô phỏng BPMN

### A.1. Ba mức

| Mức | Trả lời | Cần gì |
|---|---|---|
| **Chạy token** | Logic có đúng không, có khóa chết không? | Chỉ sơ đồ |
| **Một trường hợp** | Hồ sơ này đi đường nào, tốn bao lâu? | Thêm thời gian từng việc |
| **Nhiều trường hợp** | Điểm nghẽn, mức bận, thời gian chờ? | Thêm tốc độ đến, nguồn lực, xác suất |

Hai mức đầu **không thấy được hàng đợi**, vì chỉ có một hồ sơ. Điểm nghẽn chỉ hiện ra ở mức thứ ba.

### A.2. Bộ mô phỏng làm việc thế nào

```mermaid
flowchart LR
  A[Hồ sơ đến] --> B[Việc sẵn sàng] --> C{"Có người rảnh?"}
  C -- "Không" --> D[Xếp hàng chờ] --> C
  C -- "Có" --> E[Rút ngẫu nhiên thời gian xử lý] --> F[Đồng hồ ảo nhảy tới lúc xong] --> G[Trả người, ghi nhật ký] --> H{"Còn việc?"}
  H -- "Có" --> B
  H -- "Không" --> I[Tính thống kê]
```

Kỹ thuật này gọi là **mô phỏng sự kiện rời rạc**: đồng hồ nhảy từ sự kiện này sang sự kiện kế tiếp nên chạy rất nhanh. Với mỗi việc, máy ghi ba mốc: sẵn sàng, bắt đầu, hoàn thành. Từ đó suy ra:

- Thời gian chờ = bắt đầu − sẵn sàng. Chờ lâu ở đâu thì **nghẽn** ở đó.
- Mức bận = tổng thời gian làm / thời gian có mặt.

### A.3. Sáu bước

1. **Đặt câu hỏi** cụ thể: "thêm 20% đơn thì có cần tuyển thêm không?"
2. **Rút gọn sơ đồ:** bỏ chi tiết không ảnh hưởng thời gian hay nguồn lực.
3. **Điền tham số** từ log hoặc đo mẫu ([17, mục 6.2](17-bpmn-nang-cao-va-mo-phong.md#62-cần-đầu-vào-gì)).
4. **Kiểm mô hình hiện tại** với số liệu thật. Lệch nhiều thì sửa mô hình, chưa dùng để dự đoán.
5. **Chạy các kịch bản**, mỗi kịch bản nhiều lần, chỉ đổi một yếu tố.
6. **Đọc kết quả** kèm sai số, rồi hỏi lại người làm việc trực tiếp.

### A.4. Ví dụ chạy được

[`tools/mini_sim.py`](../tools/mini_sim.py) mô phỏng quy trình duyệt mua hàng rút gọn. Mọi tham số là **tự đặt**:

```mermaid
flowchart LR
  A["Kiểm tra yêu cầu<br/>Mua hàng, 10 phút"] --> B["Trưởng phòng duyệt<br/>8 phút"] --> G{"× Cần báo giá?"}
  G -- "30%" --> C["Xin báo giá<br/>Mua hàng, 45 phút"] --> D["Giám đốc duyệt<br/>20 phút"] --> M{"×"}
  G -- "70%" --> M
  M --> E["Tạo đơn mua<br/>Mua hàng, 10 phút"]
```

Có 2 nhân viên mua hàng, 1 trưởng phòng, 1 giám đốc; trung bình 2,8 yêu cầu đến mỗi giờ. Mỗi kịch bản chạy 30 lần × 3.000 yêu cầu, bỏ 10% đầu khi hệ thống còn trống.

```bash
python3 tools/mini_sim.py          # so sánh kịch bản
python3 tools/mini_sim.py --kiem   # kiểm script bằng công thức hàng đợi
```

| Kịch bản | Thời gian TB (phút) | 90% xong trong (phút) | Mua hàng bận | Trưởng phòng bận |
|---|---:|---:|---:|---:|
| A. Hiện tại | 100,3 ± 3,2 | 199 | 78% | 37% |
| B. Thêm 20% yêu cầu | **256,4 ± 35,6** | 537 | 93% | 45% |
| C. B + 1 trưởng phòng | 257,7 ± 41,6 | 551 | 93% | 22% |
| D. B + 1 nhân viên mua hàng | 66,3 ± 1,0 | 132 | 62% | 45% |
| E. B + chỉ 15% cần báo giá | 72,8 ± 1,7 | 142 | 75% | 45% |

Số sau dấu ± là khoảng tin cậy 95% của giá trị trung bình.

**Đọc kết quả:**

- **B:** thêm 20% việc, thời gian tăng khoảng **2,6 lần**, vì nhóm mua hàng gần đầy tải.
- **C:** thêm trưởng phòng **không có tác dụng**; chênh lệch với B nằm trong sai số. Trưởng phòng không phải điểm nghẽn.
- **D:** thêm người đúng điểm nghẽn thì còn nhanh hơn hiện tại.
- **E:** ký giá khung để giảm xin báo giá cho kết quả gần bằng D mà **không tuyển thêm**. Chi phí nhân công trực tiếp giảm từ 122 xuống 91 nghìn đồng mỗi yêu cầu, chưa tính công ký giá khung.
- Sai số của B và C lớn vì hệ thống gần đầy tải thì rất bất ổn. Không nên báo cáo "256,4 phút" như một con số chính xác.

**Script có đúng không?** Khi rút về một bước để so với công thức chính xác:

| Trường hợp | Mô phỏng (phút) | Công thức (phút) |
|---|---:|---:|
| 1 người, 4 hồ sơ/giờ | 61,0 ± 2,1 | 60,0 |
| 2 người, 4 hồ sơ/giờ | 14,3 ± 0,1 | 14,3 |
| 2 người, 4,8 hồ sơ/giờ | 15,6 ± 0,1 | 15,6 |

**Script bỏ qua:** giờ nghỉ và cuối tuần, việc ưu tiên, làm lại, hủy giữa chừng. Nó cũng không đọc file `.bpmn`; quy trình được khai báo ngay trong code.

### A.5. Lỗi thường gặp

| Lỗi | Hậu quả |
|---|---|
| Dùng thời gian trung bình cố định, bỏ biến động | Không thấy hàng đợi, kết quả quá đẹp |
| Chạy một lần rồi kết luận | Nhầm ngẫu nhiên thành cải tiến |
| Tính cả giai đoạn khởi động | Thời gian chờ thấp giả tạo |
| Coi nhân viên dành 100% thời gian cho một quy trình | Đánh giá thấp thời gian chờ thật |
| Nhập thời gian chu trình (đã gồm chờ) làm thời gian xử lý | Tính chờ **hai lần** |

### A.6. Công cụ và chuẩn

| | Ghi chú |
|---|---|
| [BIMP](https://bimp.cs.ut.ee/) | Tải file BPMN 2.0 lên, nhập kịch bản; hợp để bắt đầu |
| [BPSimulator](https://www.bpsimulator.com/) | Trên trình duyệt, miễn phí; trang chủ ghi hỗ trợ eEPC và BPMN |
| SAP Signavio | Công cụ trong slide; bản thương mại |
| [BPSim](https://www.bpsim.org/) | Không phải phần mềm mà là **chuẩn** của WfMC để trao đổi tham số mô phỏng |

BPMN chỉ mô tả luồng, **không có chỗ** cho tốc độ đến hay số nhân viên. Vì vậy mỗi công cụ lưu phần này một kiểu, và BPSim ra đời để thống nhất.

## B. BPEL

### B.1. BPEL là gì

**WS-BPEL** (*Web Services Business Process Execution Language*) là ngôn ngữ **XML** để viết quy trình thực thi bằng cách gọi và phối hợp các web service. Phiên bản 2.0 là chuẩn OASIS từ ngày **11/04/2007** ([đặc tả][bpel]). BPEL **không có ký hiệu hình vẽ**.

| Mốc | Sự kiện |
|---|---|
| 2001 | WSFL (IBM) và XLANG (Microsoft), hai ngôn ngữ tiền thân |
| 2002–2003 | BPEL4WS 1.0, rồi 1.1 |
| 2007 | WS-BPEL 2.0 thành chuẩn OASIS |
| 2011 | BPMN 2.0 có ngữ nghĩa thực thi và định dạng XML riêng |
| 2019 | Apache ODE, engine BPEL mã nguồn mở, ngừng phát triển ([Apache Attic][ode]) |

**BPML** ở slide 25 là một ngôn ngữ khác, của tổ chức BPMI, nơi khởi đầu BPMN. BPML đã nhường chỗ cho BPEL.

### B.2. Các thành phần

| Thành phần | Vai trò | So sánh |
|---|---|---|
| `partnerLink` | Bên trao đổi | Pool đối tác |
| `variable` | Dữ liệu của lần chạy | Data object |
| `correlationSet` | Khóa ghép thông điệp đúng lần chạy, ví dụ số đơn | Correlation ở [14](14-bpms.md) |
| Hoạt động cơ bản | `receive`, `reply`, `invoke`, `assign`, `wait`, `throw`, `exit` | Task, sự kiện |
| Hoạt động cấu trúc | `sequence`, `if`, `while`, `repeatUntil`, `forEach`, `flow`, `pick` | Cổng, vòng lặp |
| `scope` | Nhóm hoạt động có xử lý lỗi, sự kiện và bù trừ riêng | Quy trình con |

### B.3. Ánh xạ từ BPMN

| BPMN | BPEL |
|---|---|
| Các việc nối tiếp | `<sequence>` |
| XOR tách và gộp | `<if>` … `<elseif>` … `<else>` |
| AND tách và gộp | `<flow>` |
| OR tách và gộp | `<flow>` với liên kết có điều kiện, hoặc các `<if>` trong `<flow>` |
| Cổng theo sự kiện | `<pick>` với `<onMessage>`, `<onAlarm>` |
| Lặp kiểm tra trước / sau | `<while>` / `<repeatUntil>` |
| Việc đa thể hiện song song | `<forEach parallel="yes">`; dừng sớm bằng `<completionCondition>` |
| Bắt đầu bằng thông điệp | `<receive createInstance="yes">` |
| Service task, gửi thông điệp | `<invoke>` |
| Hẹn giờ ở giữa | `<wait>` |
| Bắt lỗi | `<faultHandlers>` trong `<scope>` |
| Quy trình con sự kiện, không ngắt | `<eventHandlers>` |
| Bù trừ | `<compensationHandler>` |
| Lane, user task | **Không có** trong BPEL chuẩn; cần phần mở rộng BPEL4People, WS-HumanTask |

Bảng này tương ứng gần như một-một với các cấu trúc lập trình ở [17, mục 5](17-bpmn-nang-cao-va-mo-phong.md#5-bpmn-và-lập-trình-cấu-trúc). Đó là ý của slide 25.

### B.4. Ví dụ: mua hàng

Rút gọn từ sơ đồ [mua hàng đến thanh toán](11-bpmn.md#53-mua-hàng-đến-thanh-toán): gửi đơn mua, chờ hàng **và** hóa đơn theo thứ tự bất kỳ, đối chiếu, rồi thanh toán hoặc yêu cầu điều chỉnh.

```xml
<process name="MuaHang" targetNamespace="http://example.org/muahang"
         xmlns="http://docs.oasis-open.org/wsbpel/2.0/process/executable"
         xmlns:tns="http://example.org/muahang">
  <partnerLinks>
    <partnerLink name="noiBo" partnerLinkType="tns:NoiBoLT" myRole="quyTrinh"/>
    <partnerLink name="ncc" partnerLinkType="tns:NccLT" myRole="benMua" partnerRole="benBan"/>
    <partnerLink name="keToan" partnerLinkType="tns:KeToanLT" partnerRole="dichVu"/>
  </partnerLinks>
  <variables>
    <variable name="yeuCau" messageType="tns:YeuCauMsg"/>
    <variable name="phieuGiao" messageType="tns:PhieuGiaoMsg"/>
    <variable name="hoaDon" messageType="tns:HoaDonMsg"/>
    <variable name="ketQua" messageType="tns:KetQuaMsg"/>
  </variables>
  <correlationSets>
    <correlationSet name="theoSoDon" properties="tns:soDon"/>
  </correlationSets>
  <sequence>
    <receive partnerLink="noiBo" operation="taoYeuCau" variable="yeuCau" createInstance="yes">
      <correlations><correlation set="theoSoDon" initiate="yes"/></correlations>
    </receive>
    <invoke partnerLink="ncc" operation="guiDonMua" inputVariable="yeuCau"/>
    <flow>
      <receive partnerLink="ncc" operation="baoGiaoHang" variable="phieuGiao">
        <correlations><correlation set="theoSoDon"/></correlations>
      </receive>
      <receive partnerLink="ncc" operation="guiHoaDon" variable="hoaDon">
        <correlations><correlation set="theoSoDon"/></correlations>
      </receive>
    </flow>
    <invoke partnerLink="keToan" operation="doiChieu" inputVariable="hoaDon" outputVariable="ketQua"/>
    <if>
      <condition>$ketQua.khop = 'true'</condition>
      <invoke partnerLink="keToan" operation="thanhToan" inputVariable="hoaDon"/>
      <else>
        <invoke partnerLink="ncc" operation="yeuCauDieuChinh" inputVariable="hoaDon"/>
      </else>
    </if>
  </sequence>
</process>
```

- `<flow>` chính là cổng AND: chỉ đi tiếp khi đủ cả hàng và hóa đơn.
- `correlationSet` dùng số đơn để hóa đơn của đơn 007 không rơi vào lần chạy của đơn 008.
- `initiate="yes"` chỉ có ở thông điệp đầu tiên, nơi giá trị khóa được đặt.

Đoạn này đã kiểm **đúng cú pháp** theo schema WS-BPEL 2.0 của OASIS, nhưng **chưa chạy** trên engine. Muốn chạy cần thêm file WSDL khai báo thông điệp, `partnerLinkType` và thuộc tính `soDon`.

### B.5. Vì sao chuyển BPMN sang BPEL khó

| Lý do | Giải thích |
|---|---|
| **Đồ thị và khối** | BPMN cho mũi tên đi tự do; BPEL chủ yếu là các khối lồng nhau. `<flow>` có liên kết nối chéo nhưng cấm tạo vòng |
| **Vòng lặp tùy ý** | Vòng lặp nhiều lối vào hoặc nhiều lối ra không có khối tương ứng trực tiếp |
| **Con người** | BPEL nhắm vào web service, BPMN có user task và lane |
| **Chuyển ngược** | Sửa trong BPEL rồi khó đưa lại vào sơ đồ, nên hai bản dễ lệch nhau |

Ouyang et al. (2009) đề xuất cách dịch: nhận dạng các khối có cấu trúc để đổi thành khối BPEL tương ứng, phần còn lại xử lý bằng kỹ thuật khác. Hệ quả thực tế: **sơ đồ có cấu trúc** (tách bằng cổng nào, gộp bằng cổng đó) thì dễ chuyển hơn nhiều.

### B.6. BPEL hay BPMN 2.0

| | WS-BPEL 2.0 | BPMN 2.0 |
|---|---|---|
| Người đọc | Lập trình viên | Cả nghiệp vụ và kỹ thuật |
| Hình vẽ | Không | Có |
| Cấu trúc | Khối | Đồ thị |
| Việc của người | Cần mở rộng | Có sẵn |
| Tích hợp | Web service (WSDL) | Tùy engine: REST, connector, code |
| Hiện nay | Chủ yếu ở hệ thống cũ | Lựa chọn phổ biến cho dự án mới |

Dumas et al. (2018, mục 3.10) nhận xét BPEL phổ biến trong những năm 2000 và sau đó phần lớn được BPMN thay thế.

**Vậy còn học BPEL để làm gì?** Để hiểu ý "bên dưới sơ đồ là một chương trình", để đọc và chuyển đổi các hệ thống SOA cũ, và vì các ý như correlation, bù trừ vẫn dùng trong BPMS hiện nay. Dự án mới nên bắt đầu bằng BPMN 2.0.

## C. Bài tập

1. Trong `mini_sim.py`, thêm kịch bản tăng 20% yêu cầu, có **cả** thêm một nhân viên mua hàng và giảm báo giá còn 15%. Có đáng làm cả hai không?
2. Đổi thời gian "Xin báo giá" từ `chuan(45, 10)` sang `mu(45)`. Trung bình giữ nguyên, vì sao thời gian chờ vẫn đổi?
3. Tính tay mức bận của nhóm mua hàng ở kịch bản A và so với kết quả 78%.
4. Trong ví dụ B.4, thay `<flow>` bằng `<sequence>`. Điều gì xảy ra nếu hóa đơn đến trước hàng?
5. Viết khối `<pick>` cho tình huống: chờ khách trả lời báo giá, quá 3 ngày thì đóng.

<details>
<summary>Đáp án bài 3 và 5</summary>

**Bài 3.** Mỗi yêu cầu cần nhóm mua hàng 10 + 0,3 × 45 + 10 = 33,5 phút. Mỗi giờ có 2,8 × 33,5 = 93,8 phút việc, trên 2 × 60 = 120 phút công: **78%**.

**Bài 5.** Khung chính, chưa có phần xử lý bên trong:

```xml
<pick>
  <onMessage partnerLink="khach" operation="traLoiBaoGia" variable="traLoi">
    <empty/> <!-- xử lý đơn -->
  </onMessage>
  <onAlarm>
    <for>'P3D'</for>
    <empty/> <!-- đóng báo giá -->
  </onAlarm>
</pick>
```

</details>

## D. Tài liệu

Tra ngày 26/12/2026.

- OASIS (2007), *Web Services Business Process Execution Language Version 2.0*. [Đặc tả][bpel]
- Ouyang C., Dumas M., van der Aalst W.M.P., ter Hofstede A.H.M., Mendling J. (2009), "From business process models to process-oriented software systems", *ACM TOSEM*. [DOI](https://doi.org/10.1145/1555392.1555395). Mới kiểm thông tin thư mục, chưa đọc lại toàn văn.
- van der Aalst W.M.P. (2014), "Business Process Simulation Survival Guide", *Handbook on Business Process Management 1*. [DOI](https://doi.org/10.1007/978-3-642-45100-3_15). Mới kiểm thông tin thư mục, chưa đọc lại toàn văn.
- Dumas M. et al. (2018), *Fundamentals of Business Process Management*, 2nd ed.: mục 7.3 (mô phỏng), 3.10 (BPEL). [DOI](https://doi.org/10.1007/978-3-662-56509-4)

Link Signavio trong slide 40 không mở được khi kiểm tra.

[bpel]: https://docs.oasis-open.org/wsbpel/2.0/OS/wsbpel-v2.0-OS.html
[ode]: https://attic.apache.org/projects/ode.html
