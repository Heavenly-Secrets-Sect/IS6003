# Các phần còn thiếu (gaps)

Cập nhật **26/12/2026**. Dùng để tra lại và làm dần; xong mục nào thì đánh dấu và ghi ngày.

**Ưu tiên:** Cao = ảnh hưởng bài nộp hoặc bài thi. Vừa = nên làm trước khi viết tiểu luận. Thấp = làm khi có thời gian.

## A. Cần thông tin từ lớp học

| Mã | Còn thiếu | Cần gì để đóng | Ưu tiên |
|---|---|---|---|
| A1 | Đề cương chi tiết: lịch buổi, cách chấm điểm, phần mềm thực hành | Hỏi giảng viên | Cao |
| A2 | Mẫu report sau mỗi buổi, folder Google Drive cần nộp, hạn nộp | Hỏi giảng viên hoặc lớp | Cao |
| A3 | [Ghi chú buổi 1](buoi-01.md) mới có yêu cầu nộp report, chưa có nội dung bài học; chưa có report nào | Ghi chép hoặc slide buổi 1 | Cao |
| A4 | Slide Bài 1 và các bài sau Bài 2 | Bổ sung khi được phát | Cao |
| A5 | Slide có chỗ khác BPMN 2.0 ([17, mục 7](../docs/17-bpmn-nang-cao-va-mo-phong.md#7-điểm-cần-lưu-ý-khi-đọc-slide)); chưa biết bài thi theo bản nào | Hỏi giảng viên | Cao |

## B. Nguồn chưa đọc hoặc chưa kiểm

| Mã | Còn thiếu | Ở tài liệu | Cần gì để đóng | Ưu tiên |
|---|---|---|---|---|
| B1 | Hai giáo trình ERP của ĐHQG-HCM: chưa đọc toàn văn, chưa đối chiếu thuật ngữ, chưa có số trang | [01](../docs/01-tong-quan-mon-hoc.md), 02–06 | Mượn sách ở thư viện | Vừa |
| B2 | Sách Dumas 2018: mới đọc một số đoạn ở chương 3, 4, 7. Năm bước ở mục 5.3 mới dựa trên **tên mục**, chưa đọc nội dung | [17](../docs/17-bpmn-nang-cao-va-mo-phong.md), [18](../docs/18-mo-phong-bpmn-va-bpel.md) | Đọc mục 5.3 trước, rồi chương 6, 8, 9, 10 | Vừa |
| B3 | Bài báo và sách nâng cao: mới kiểm thông tin thư mục | [07](../docs/07-tai-lieu-tham-khao.md), [08](../docs/08-tai-lieu-bac-thac-si.md), 13, 14, 18 | Đọc bài nào sẽ trích dẫn; bài 🔒 cần tài khoản thư viện | Vừa |
| B4 | Hai bài HBR đánh dấu (*) | [07](../docs/07-tai-lieu-tham-khao.md) | Mở bằng trình duyệt | Thấp |
| B5 | Đặc tả BPMN 2.0.2 của OMG chưa mở được. Bảng so sánh slide với BPMN 2.0 dựa trên kiến thức chung, một phần đối chiếu với Dumas | [11](../docs/11-bpmn.md), 17 mục 7 | Tải đặc tả, kiểm sự kiện liên kết, sự kiện lỗi, cổng OR gộp, ánh xạ BPEL | Vừa |
| B6 | Lịch sử BPEL trước 2007 và BPML: chưa có nguồn cho từng mốc | 18, mục B.1 | Tìm nguồn, nhất là mốc 2002 và BPML | Thấp |
| B7 | Phân loại theo cấp quản lý, cấu trúc, phạm vi, tự động hóa là **đánh giá của người soạn** | [15](../docs/15-phan-loai-quy-trinh.md) | Tìm nguồn trước khi đưa vào tiểu luận | Vừa |
| B8 | Danh mục 23 quy trình chưa đối chiếu từng dòng với APQC PCF và SCOR | 15 | Tải bản PCF và so | Vừa |
| B9 | Ma trận phòng ban × quy trình là minh họa, chưa có nguồn | [16](../docs/16-quy-trinh-lien-chuc-nang.md) | Đối chiếu Magal & Word (2012) | Thấp |

## C. Chưa chạy hoặc chưa thử

| Mã | Còn thiếu | Cần gì để đóng | Ưu tiên |
|---|---|---|---|
| C1 | Chưa thực hành trên ERP thật (Odoo hoặc SAP) | Cài Odoo Community, chạy một vòng P2P và một vòng O2C | Cao |
| C2 | Chưa thử BIMP, BPSimulator, Signavio; link Signavio ở slide 40 không mở được | Đưa một file trong `diagrams/` vào BIMP, so với `mini_sim.py` | Vừa |
| C3 | Ví dụ BPEL mới đúng cú pháp, chưa chạy | Viết WSDL, dựng engine. Apache ODE đã ngừng nên lợi ích thấp | Thấp |
| C4 | Đoạn cấu hình Flowable ở [14](../docs/14-bpms.md) chưa chạy; các BPMS thương mại chưa so sánh | Dựng Flowable hoặc Camunda, chạy sơ đồ 02 | Vừa |

## D. Giới hạn của script và sơ đồ

| Mã | Còn thiếu | Ưu tiên |
|---|---|---|
| D1 | `mini_sim.py` không đọc file `.bpmn`; chưa có giờ nghỉ, việc ưu tiên, làm lại, cổng AND | Vừa |
| D2 | `mini_bpms.py` chưa hỗ trợ cổng AND, thông điệp, lưu trạng thái | Thấp |
| D3 | Sơ đồ P2P thiếu nhánh giao thiếu, giao nhiều đợt; O2C thiếu nhắc nợ | Vừa |
| D4 | Chưa có file `.bpmn` cho quy trình con, việc đa thể hiện, quy trình con sự kiện; tài liệu 17 chỉ minh họa bằng Mermaid | Vừa |
| D5 | Mọi số liệu ví dụ là **tự đặt**, chưa có dữ liệu doanh nghiệp thật | Cao, nếu làm tiểu luận |

## E. Nội dung chưa có

| Mã | Còn thiếu | Ưu tiên |
|---|---|---|
| E1 | [Lộ trình 09](../docs/09-lo-trinh-hoc-tap.md) chưa xếp các tài liệu 15–18 vào tuần học | Vừa |
| E2 | Mới có sơ đồ chi tiết cho P2P và O2C. Các quy trình khác, như S&OP, trả hàng, chất lượng, Master Data, mới ở mức một dòng | Vừa |
| E3 | Khảo sát một quy trình thật: phỏng vấn, đo, as-is và to-be | Cao, nếu làm tiểu luận |
| E4 | Nội dung `docs/01`–`docs/14` chưa được người thứ hai rà soát chuyên môn | Vừa |

## Nên làm trước

1. **A1, A2, A5:** hỏi giảng viên một lần, vì quyết định cách làm các phần còn lại.
2. **A3, A4:** bổ sung nội dung buổi học để kịp nộp report.
3. **C1:** thực hành ERP, phần repo đang thiếu nhiều nhất.
4. **E3, D5:** chọn một đơn vị để khảo sát nếu có tiểu luận.
