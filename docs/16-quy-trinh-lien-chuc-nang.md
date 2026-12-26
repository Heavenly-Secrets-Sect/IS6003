# Quy trình liên chức năng (Cross-functional Business Process)

**Quy trình liên chức năng** là quy trình đi qua từ hai phòng ban (chức năng) trở lên để tạo ra một kết quả chung cho khách hàng. Ví dụ: để giao một đơn hàng và thu được tiền, cần cả bán hàng, kho và kế toán.

Danh mục và cách phân loại quy trình ở [15](15-phan-loai-quy-trinh.md). Các tình huống dưới đây là **tự đặt** để minh họa.

## 1. So với quy trình trong một chức năng

| | Trong một chức năng | Liên chức năng |
|---|---|---|
| Phạm vi | Một phòng | Nhiều phòng |
| Ví dụ | Kế toán đối chiếu sổ ngân hàng | Order-to-Cash, Procure-to-Pay |
| Người chịu trách nhiệm | Trưởng phòng | Chủ quy trình (process owner) |
| Đo bằng | KPI của phòng | KPI toàn tuyến |
| Rủi ro chính | Làm sai, làm chậm | Chậm và sai ở **điểm bàn giao** |

## 2. Phòng nào tham gia quy trình nào

●: tham gia chính. ○: tham gia phụ. Mức tham gia thay đổi tùy doanh nghiệp.

| Quy trình | Bán hàng | Mua hàng | Kho | Sản xuất | Kế toán | Nhân sự |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| Order-to-Cash | ● | | ● | ○ | ● | |
| Procure-to-Pay | | ● | ● | ○ | ● | |
| Plan-to-Produce | ○ | ○ | ● | ● | ○ | |
| Return-to-Credit | ● | | ● | | ● | |
| S&OP | ● | ● | ○ | ● | ● | |
| Hire-to-Retire | ○ | ○ | ○ | ○ | ● | ● |

Đọc theo **cột** là góc nhìn phòng ban, đọc theo **hàng** là góc nhìn quy trình. Kế toán có mặt ở mọi hàng vì hầu hết quy trình đều phát sinh giá trị cần ghi sổ.

## 3. Ví dụ: Order-to-Cash

```mermaid
flowchart LR
  subgraph S[Bán hàng]
    A[Nhận đơn hàng]
  end
  subgraph K["Kế toán (tín dụng)"]
    B{Đạt hạn mức tín dụng?}
  end
  subgraph W[Kho]
    C[Lấy hàng, đóng gói]
    D[Xuất kho, giao hàng]
  end
  subgraph H["Kế toán (công nợ)"]
    E[Xuất hóa đơn]
    F[Thu tiền]
  end
  X[Giữ đơn, báo khách]
  A --> B
  B -- Có --> C --> D --> E --> F
  B -- Không --> X
```

| Bàn giao | Dữ liệu chuyển đi | Lỗi hay gặp |
|---|---|---|
| Bán hàng → Kế toán | Khách hàng, giá trị đơn | Sai mã khách, hạn mức chưa cập nhật |
| Kế toán → Kho | Đơn đã được duyệt | Kho không biết đơn đã được duyệt |
| Kho → Kế toán | Số lượng **thực giao** | Xuất hóa đơn theo số đặt, không theo số giao |

## 4. Vấn đề khi các phòng làm việc tách rời

Hiện tượng mỗi phòng chỉ thấy phần việc và dữ liệu của mình gọi là **functional silo**.

| Biểu hiện | Hậu quả |
|---|---|
| Mỗi phòng một file, một hệ thống | Nhập lại nhiều lần, số liệu không khớp |
| Việc nằm chờ giữa hai phòng | Thời gian chu trình dài dù từng bước làm nhanh |
| KPI mâu thuẫn | Tối ưu từng phòng nhưng hỏng kết quả chung |
| Không ai chịu trách nhiệm toàn tuyến | Lỗi bị đẩy qua lại |

Ví dụ KPI mâu thuẫn: bán hàng muốn tồn nhiều để giao ngay, kho muốn tồn ít để giảm chi phí, sản xuất muốn chạy lô lớn. Quy trình S&OP tồn tại để cân đối các mục tiêu này.

## 5. ERP hỗ trợ thế nào

| Cơ chế | Tác dụng |
|---|---|
| **Cơ sở dữ liệu chung** | Dữ liệu nhập một lần, các phòng cùng dùng |
| **Luồng chứng từ** | Lần theo được từ đơn hàng đến giao hàng, hóa đơn, thu tiền |
| **Tích hợp với kế toán** | Giao dịch có giá trị tự sinh bút toán |
| **Workflow** | Tự chuyển việc và nhắc người duyệt |
| **Phân quyền** | Tách người lập, người duyệt và người thanh toán |

Tự sinh bút toán trong O2C, giả định kê khai thường xuyên và bỏ qua thuế:

| Sự kiện | Phòng thao tác | Bút toán |
|---|---|---|
| Xuất kho giao hàng | Kho | Nợ Giá vốn / Có Hàng tồn kho |
| Xuất hóa đơn | Kế toán | Nợ Phải thu / Có Doanh thu |
| Thu tiền | Kế toán | Nợ Tiền / Có Phải thu |

Nhân viên kho không làm kế toán, nhưng thao tác xuất kho vẫn tác động đến sổ sách. Đây là biểu hiện rõ nhất của tích hợp liên chức năng.

**ERP không tự giải quyết được** việc thiếu chủ quy trình, KPI mâu thuẫn hay dữ liệu gốc sai.

## 6. Quản lý quy trình liên chức năng

1. **Chỉ định chủ quy trình** có quyền quyết định qua ranh giới phòng ban.
2. **Vẽ sơ đồ có làn bơi** (swimlane), mỗi làn một vai trò. Mỗi lần luồng đổi làn là một điểm bàn giao cần xem xét.
3. **Lập RACI**, mỗi bước chỉ một người chịu trách nhiệm cuối cùng.
4. **Đặt quy ước bàn giao:** chuyển gì, đủ điều kiện nào, trong bao lâu.
5. **Đo toàn tuyến:** ví dụ thời gian từ lúc nhận đơn đến lúc thu tiền, tỷ lệ giao đủ và đúng hạn (OTIF).
6. **Kiểm soát phân tách nhiệm vụ:** người tạo nhà cung cấp không đồng thời là người duyệt thanh toán.

## 7. Câu hỏi tự ôn

1. Quy trình "nghỉ phép" có phải liên chức năng không? Nêu các phòng tham gia và điểm bàn giao.
2. Khách đặt 100, kho giao 90, hóa đơn ghi 100. Lỗi nằm ở bàn giao nào, và ERP ngăn được bằng cách nào?
3. Nêu một cặp KPI mâu thuẫn giữa hai phòng và một KPI toàn tuyến để thay thế.
4. Vì sao có ERP rồi mà quy trình vẫn có thể chậm ở điểm bàn giao?

## Đọc thêm

- Magal S.R., Word J. (2012), *Integrated Business Processes with ERP Systems*, Wiley.
- Dumas M. et al. (2018), *Fundamentals of Business Process Management*, 2nd ed., Springer. [DOI](https://doi.org/10.1007/978-3-662-56509-4)
