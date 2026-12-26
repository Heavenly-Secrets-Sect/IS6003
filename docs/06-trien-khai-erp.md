# Triển khai ERP

## 1. Vòng đời dự án

| Giai đoạn | Việc chính | Sản phẩm |
|---|---|---|
| 1. Chuẩn bị | Mục tiêu, phạm vi, ngân sách, nhân sự | Business case, điều lệ dự án |
| 2. Lựa chọn | Yêu cầu, demo theo kịch bản, chấm điểm | Hợp đồng |
| 3. Thiết kế | As-is, to-be, fit-gap | Bản thiết kế (blueprint) |
| 4. Xây dựng | Cấu hình, mở rộng, tích hợp, làm sạch dữ liệu | Hệ thống thử nghiệm |
| 5. Kiểm thử, đào tạo | Đơn vị, tích hợp, **UAT**, chạy thử chuyển đổi | Biên bản nghiệm thu |
| 6. Go-live | Chuyển số dư, chuyển hệ thống | Hệ thống chạy thật |
| 7. Ổn định, cải tiến | Hỗ trợ tăng cường, tối ưu | Báo cáo lợi ích |

Hiệu suất **thường giảm tạm thời** ngay sau go-live, nên tránh go-live vào mùa cao điểm hoặc kỳ quyết toán.

## 2. Chọn phần mềm

Mô hình tổng trọng số: điểm = Σ (trọng số × điểm tiêu chí). Ví dụ thang 10:

| Tiêu chí | Trọng số | A | B |
|---|---:|---:|---:|
| Phù hợp nghiệp vụ | 0,35 | 8 | 6 |
| TCO 5 năm | 0,25 | 5 | 9 |
| Năng lực đơn vị triển khai | 0,20 | 8 | 7 |
| Bản địa hóa Việt Nam | 0,20 | 6 | 8 |
| **Tổng** | 1,00 | **6,85** | **7,35** |

Chốt trọng số **trước** khi xem demo, và thử đổi trọng số để xem kết quả có đảo không. Ở ví dụ này, nâng "phù hợp nghiệp vụ" lên 0,55 và hạ TCO còn 0,05 thì A được 7,45 còn B được 6,75: thứ hạng đảo ngược.

## 3. Chiến lược chuyển đổi

| Cách | Ưu | Nhược |
|---|---|---|
| **Big bang** | Nhanh, ít giao diện tạm | Rủi ro tập trung |
| **Theo giai đoạn** (module hoặc địa điểm) | Rủi ro nhỏ, học dần | Kéo dài, cần giao diện tạm |
| **Song song** | Đối chiếu được | Nhân viên nhập liệu hai lần |
| **Thí điểm** | Kiểm chứng ở phạm vi nhỏ | Nơi thí điểm có thể không đại diện |

## 4. Yếu tố thành công quan trọng (CSF)

Các nhóm hay gặp trong tài liệu (Umble et al., 2003; Finney & Corbett, 2007):

1. Lãnh đạo cấp cao cam kết và **tham gia thật**.
2. Mục tiêu rõ, đo được.
3. Quản lý dự án và kiểm soát phạm vi.
4. Quản lý thay đổi và truyền thông.
5. Đội dự án có người giỏi nghiệp vụ, được giảm việc thường ngày.
6. Dữ liệu chính xác.
7. Đào tạo theo quy trình, không chỉ theo màn hình.
8. Hạn chế tùy biến.

Nhìn phê phán:

- Ram & Corkindale (2014): nhiều CSF **ít bằng chứng thực nghiệm** về tác động đến kết quả. Đây là khoảng trống nghiên cứu.
- Akkermans & van Helden (2002): các yếu tố **tương tác** thành vòng xoáy tốt hoặc xấu, không độc lập như một checklist.
- Hong & Kim (2002): **độ phù hợp với tổ chức** (organizational fit) có vai trò lớn.

## 5. Rủi ro và cách giảm

| Rủi ro | Dấu hiệu sớm | Cách giảm |
|---|---|---|
| Phình phạm vi | Yêu cầu mới liên tục | Quy trình duyệt thay đổi |
| Dữ liệu bẩn | Trùng mã, thiếu đơn vị tính | Làm sạch sớm, chạy thử chuyển đổi nhiều lần |
| Người dùng né hệ thống | Vẫn dùng Excel song song | Người dùng nòng cốt, đào tạo, tắt hệ thống cũ |
| Phụ thuộc nhà tư vấn | Nội bộ không tự cấu hình được | Chuyển giao kiến thức trong hợp đồng |

Đọc về dự án thất bại và học từ thất bại: Scott & Vessey (2000).

## 6. Đánh giá thành công

**Mô hình DeLone & McLean (2003):** chất lượng hệ thống, thông tin và dịch vụ → ý định sử dụng/sử dụng và hài lòng → lợi ích ròng. "Đúng hạn, đúng ngân sách" chỉ là thành công của dự án, không phải của hệ thống.

**TAM (Davis, 1989):** cảm nhận hữu ích và cảm nhận dễ sử dụng ảnh hưởng đến việc chấp nhận. Lưu ý ERP thường **bắt buộc dùng**, nên chỉ đo "có dùng hay không" là không đủ; cần đo chất lượng sử dụng.

## 7. Câu hỏi tự ôn

1. Doanh nghiệp có 5 nhà máy giống nhau nên chọn cách chuyển đổi nào? Nếu 5 nhà máy khác ngành thì sao?
2. Dự án đúng hạn nhưng nhân viên vẫn dùng Excel: thành công hay thất bại theo DeLone & McLean?
3. Chọn hai CSF và mô tả một vòng xoáy xấu giữa chúng.
