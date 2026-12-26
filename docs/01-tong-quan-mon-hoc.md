# Tổng quan môn học và nguồn giáo trình

Tra cứu ngày **26/12/2026**.

## 1. Thông tin chính thức

| Mục | Nội dung |
|---|---|
| Tên môn | Hoạch định nguồn lực doanh nghiệp nâng cao (*Advanced Enterprise Resource Planning*) |
| Mã môn | IS6003, lớp IS6003.26.2.CH.01 |
| Tín chỉ | 3 (2 lý thuyết, 1 thực hành) |
| Vị trí | Môn **bắt buộc**, chương trình Thạc sĩ Hệ thống Thông tin, UIT |

Nguồn: [khung chương trình][ms] và [Quyết định 901/QĐ-ĐHCNTT ngày 23/8/2024][qd], mục 9.19. Quyết định là bản scan, đọc bằng OCR.

Theo tóm tắt trong quyết định, môn học cung cấp kiến thức về hệ thống doanh nghiệp hướng tích hợp, quy trình nghiệp vụ, tái cấu trúc quy trình theo hướng **ứng dụng trí tuệ nhân tạo**, và phân tích dữ liệu hỗ trợ ra quyết định.

## 2. Sáu khối nội dung và tài liệu tương ứng

| Khối nội dung trong QĐ 901 | Tài liệu trong repo |
|---|---|
| Tổng quan về hệ thống ERP | [02](02-nen-tang-erp.md), [06](06-trien-khai-erp.md) |
| Vài phân hệ tiêu biểu của ERP | [03](03-phan-he-va-quy-trinh.md) |
| Quy trình nghiệp vụ và tái cấu trúc quy trình | [10](10-quy-trinh-doanh-nghiep.md); [04](04-bpm-bpr-va-ai.md), phần A và B |
| Trí tuệ nhân tạo và học máy | [04](04-bpm-bpr-va-ai.md), phần C và D |
| Business intelligence trong ERP | [05](05-bi-va-truc-quan-hoa.md), phần A và B |
| Phân tích và biểu diễn trực quan dữ liệu | [05](05-bi-va-truc-quan-hoa.md), phần C |

Đây là tóm tắt cấp chương trình. **Đề cương chi tiết của lớp** (lịch buổi, cách chấm điểm, phần mềm thực hành) chưa tìm thấy trên mạng; khi giảng viên phát thì phải ưu tiên bản đó.

## 3. Giáo trình thuộc hệ thống ĐHQG-HCM

| Giáo trình | Nội dung theo mô tả công khai | Dùng khi nào |
|---|---|---|
| **Nguyễn Đình Thuân, Đỗ Duy Thanh**, *Hoạch định nguồn lực doanh nghiệp - ERP*, ĐHQG-HCM, 2016 ([thư viện ĐHQG-HCM][lib1], [UIT giới thiệu][uitbook]) | 3 phần: chương 1 tổng quan, kiến trúc, lịch sử; chương 2–7 các quy trình quản lý, minh họa bằng **Odoo**; chương 8 mở rộng (thương mại điện tử, CRM, dự án, POS) | Đọc đầu tiên: được UIT giới thiệu cho môn ERP |
| **Nguyễn Như Phong** (ĐH Bách khoa), *Hoạch định nguồn lực doanh nghiệp, ERP*, NXB ĐHQG, 2013 ([trang giảng viên][phong]) | Thiên về kỹ thuật công nghiệp: nhu cầu, kế hoạch sản xuất, vật tư, năng lực, mua hàng, tài chính ([mô tả bản ebook][kobo]) | Đào sâu MRP và hoạch định năng lực |

Thư viện ghi tên tác giả là "Nguyễn Đình Thuận", trang UIT ghi "Nguyễn Đình **Thuân**". Repo dùng cách viết của UIT.

### Các môn liên quan ở trường thành viên

- **UIT, môn ERP bậc đại học:** thành phần chính của ERP, điều kiện triển khai; thực hành SAP ECC và Odoo ([bảng tóm tắt môn học][daa]).
- **UEL, "Tích hợp quy trình kinh doanh với các hệ thống ERP":** quy trình kế toán, bán hàng (fulfillment), mua hàng (procurement) và cách chúng tích hợp qua master data; thực hành SAP với doanh nghiệp mẫu Global Bike ([chương trình 2015][uel]).

Chưa tìm thấy giáo trình hay đề cương ERP công khai của ĐHQG Hà Nội.

## 4. Phạm vi kiểm chứng

- Nhóm chỉ đọc được **mô tả công khai** của hai giáo trình trên, **chưa đọc toàn văn**. Các tài liệu 02–06 bám theo khung chủ đề của chúng, nhưng phần giải thích được viết lại từ kiến thức chung của ngành và tài liệu ở [07](07-tai-lieu-tham-khao.md). Đừng trích dẫn repo này như trích giáo trình.
- Ví dụ số là **số liệu tự đặt** để minh họa.
- Khi có sách, cần đối chiếu thuật ngữ và bổ sung số trang.

[ms]: https://uit.edu.vn/dao-tao-thac-si-he-thong-thong-tin
[qd]: https://sdh.uit.edu.vn/sites/default/files/uploads/files/202508/qd_901_qd_dhcntt_23_8_2024_ctdt_nganh_httt_2024.pdf
[lib1]: https://ir.vnulib.edu.vn/handle/VNUHCM/8255
[uitbook]: https://www.uit.edu.vn/moi-tuan-mot-quyen-sach-giao-trinh-so-7-hoach-dinh-nguon-luc-doanh-nghiep-erp
[phong]: https://fme.hcmut.edu.vn/gvc-ths-nguyen-nhu-phong
[kobo]: https://www.kobo.com/us/en/ebook/hoach-inh-nguon-luc-doanh-nghiep-erp
[daa]: https://daa.uit.edu.vn/content/bang-tom-tat-mon-hoc
[uel]: https://ktkt.uel.edu.vn/tieng-viet-627/chuong-trinh-dao-tao-nam-2015
