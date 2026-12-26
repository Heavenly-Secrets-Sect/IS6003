# Phân hệ tiêu biểu và quy trình tích hợp

**Phân hệ** (module) chia theo chức năng; **quy trình** đi xuyên qua nhiều phân hệ. Hiểu ERP là hiểu các quy trình.

| Quy trình | Bắt đầu → kết thúc | Phân hệ tham gia |
|---|---|---|
| Mua hàng (**procure-to-pay**, P2P) | Nhu cầu → trả tiền nhà cung cấp | Mua hàng, kho, kế toán |
| Bán hàng (**order-to-cash**, O2C) | Đơn hàng → thu tiền | Bán hàng, kho, kế toán |
| Sản xuất (**plan-to-produce**) | Kế hoạch → nhập kho thành phẩm | Sản xuất, kho, mua hàng, giá thành |
| Kế toán (**record-to-report**) | Bút toán → báo cáo tài chính | Kế toán, mọi phân hệ khác |

> **Về bút toán.** Các bút toán dưới đây được đơn giản hóa để thấy sự tích hợp. Chế độ kế toán doanh nghiệp hiện hành là **Thông tư 99/2025/TT-BTC**, hiệu lực từ 01/01/2026, thay Thông tư 200/2014 ([KPMG][tt99]). Số hiệu tài khoản ở đây là số quen thuộc theo Thông tư 200 và **chưa đối chiếu với phụ lục của Thông tư 99**; phải kiểm tra trước khi dùng vào cấu hình thật.

## 1. Mua hàng (P2P)

```text
Yêu cầu mua → Đơn mua (PO) → Nhận hàng (GR) → Hóa đơn (IR) → Đối chiếu 3 bên → Thanh toán
```

Ví dụ: mua 100 kg nguyên liệu, giá 50.000 đ/kg, giả định VAT 10%. Hàng và hóa đơn về cùng kỳ.

| Bước | Kho | Bút toán (đồng) |
|---|---|---|
| Tạo PO | Hàng đang đặt +100 | Không có |
| Nhận hàng kèm hóa đơn | Tồn +100 | Nợ 152: 5.000.000; Nợ 133: 500.000; Có 331: 5.500.000 |
| Thanh toán | Không đổi | Nợ 331: 5.500.000; Có 112: 5.500.000 |

Nhiều ERP tách nhận hàng và hóa đơn bằng một **tài khoản trung gian** (GR/IR). Số dư treo lâu ở đó báo hiệu hàng đã về nhưng chưa có hóa đơn, hoặc ngược lại.

**Đối chiếu ba bên** (three-way match): so PO, phiếu nhận và hóa đơn. Ví dụ PO 100 kg, nhận 95 kg, hóa đơn ghi 100 kg thì hệ thống chặn thanh toán. Đây là điểm kiểm soát gian lận quan trọng nhất của P2P.

## 2. Bán hàng (O2C)

```text
Báo giá → Đơn bán (SO) → Kiểm tra tín dụng và tồn → Giao hàng → Hóa đơn → Thu tiền
```

Ví dụ: bán 10 sản phẩm, giá 1.000.000 đ, giá vốn 600.000 đ, giả định VAT 10%.

| Bước | Kho | Bút toán (đồng) |
|---|---|---|
| Xác nhận SO | Giữ chỗ 10 | Không có |
| Giao hàng | Tồn −10 | Nợ 632: 6.000.000; Có 155: 6.000.000 |
| Xuất hóa đơn | Không đổi | Nợ 131: 11.000.000; Có 511: 10.000.000; Có 3331: 1.000.000 |
| Thu tiền | Không đổi | Nợ 112: 11.000.000; Có 131: 11.000.000 |

- **ATP** (available-to-promise) = tồn hiện có + nhập dự kiến − lượng đã cam kết. Dùng để hứa ngày giao.
- **Hóa đơn điện tử** tại Việt Nam: từ 01/7/2026 áp dụng **Nghị định 254/2026/NĐ-CP** và Thông tư 91/2026/TT-BTC, thay Nghị định 123/2020 và 70/2025 ([Cổng Chính phủ][hd]). ERP nước ngoài thường cần module bản địa hóa cho phần này.

## 3. Hoạch định và sản xuất

### 3.1. Các cấp kế hoạch

```text
Dự báo + đơn hàng → S&OP → MPS (thành phẩm) → MRP (vật tư) → Lệnh sản xuất / Đơn mua
                                      ↕ RCCP         ↕ CRP (kiểm tra năng lực)
```

- **MPS:** sản xuất thành phẩm nào, bao nhiêu, tuần nào.
- **BOM:** một thành phẩm gồm những gì. **Routing:** qua công đoạn nào, mất bao lâu.
- Nhu cầu **độc lập** (thành phẩm) thì dự báo; nhu cầu **phụ thuộc** (linh kiện) thì **tính** từ BOM.

### 3.2. Ví dụ MRP

Một bàn gồm 1 mặt bàn và 4 chân. Nhu cầu bàn: 100 ở tuần 4 và 150 ở tuần 6.

| Vật tư | Tồn đầu | Tồn an toàn | Cỡ lô | Lead time |
|---|---:|---:|---|---:|
| Bàn | 30 | 0 | Đúng nhu cầu (lot-for-lot) | 1 tuần |
| Mặt bàn | 20 | 10 | Bội số 50 | 1 tuần |
| Chân | 200 | 0 | Bội số 200 | 2 tuần |

Nhu cầu ròng = nhu cầu gộp + tồn an toàn − tồn dự kiến − lượng sắp về (lấy 0 nếu âm).

**Bàn**

| Tuần | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Nhu cầu gộp | 0 | 0 | 0 | 100 | 0 | 150 |
| Nhu cầu ròng | 0 | 0 | 0 | 70 | 0 | 150 |
| Tồn cuối tuần | 30 | 30 | 30 | 0 | 0 | 0 |
| **Phát lệnh** | 0 | 0 | **70** | 0 | **150** | 0 |

**Mặt bàn** (gộp = lệnh bàn × 1)

| Tuần | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Nhu cầu gộp | 0 | 0 | 70 | 0 | 150 | 0 |
| Nhu cầu ròng | 0 | 0 | 60 | 0 | 110 | 0 |
| Nhận theo lô | 0 | 0 | 100 | 0 | 150 | 0 |
| Tồn cuối tuần | 20 | 20 | 50 | 50 | 50 | 50 |
| **Phát lệnh** | 0 | **100** | 0 | **150** | 0 | 0 |

**Chân** (gộp = lệnh bàn × 4)

| Tuần | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Nhu cầu gộp | 0 | 0 | 280 | 0 | 600 | 0 |
| Nhu cầu ròng | 0 | 0 | 80 | 0 | 480 | 0 |
| Nhận theo lô | 0 | 0 | 200 | 0 | 600 | 0 |
| Tồn cuối tuần | 200 | 200 | 120 | 120 | 120 | 120 |
| **Phát lệnh** | **200** | 0 | **600** | 0 | 0 | 0 |

Nhận xét: lệnh mua chân đầu tiên phải phát **ngay tuần 1** cho nhu cầu bàn ở tuần 4. MRP cơ bản giả định **năng lực vô hạn**, nên phải kiểm tra lại bằng CRP. Lead time sai thì kế hoạch sai.

## 4. Tồn kho

**EOQ** = √(2DS/H). Ví dụ D = 12.000 cái/năm, S = 500.000 đ/lần đặt, H = 12.000 đ/cái/năm: EOQ = **1.000** cái, tức 12 lần đặt mỗi năm.

**ROP** = nhu cầu ngày × lead time + tồn an toàn, với tồn an toàn = z·σ·√L. Ví dụ 40 cái/ngày, L = 5 ngày, σ = 10 cái/ngày, z = 1,65 (mức phục vụ khoảng 95%): ROP = 200 + 36,9 ≈ **237** cái.

EOQ giả định nhu cầu đều và độc lập. Với nhu cầu phụ thuộc, dùng MRP.

**Hiệu ứng bullwhip:** dao động đơn hàng khuếch đại khi đi ngược chuỗi cung ứng. Lee et al. (1997) nêu bốn nguyên nhân: xử lý tín hiệu nhu cầu, trò chơi phân bổ khi khan hàng, gom đơn hàng, biến động giá.

## 5. Kế toán và nhân sự

- **Kế toán tài chính (FI):** sổ cái, phải thu, phải trả, tài sản; phục vụ báo cáo ra ngoài.
- **Kế toán quản trị (CO):** trung tâm chi phí, giá thành, lợi nhuận theo sản phẩm; phục vụ nội bộ.
- **Nhân sự (HCM):** hồ sơ, chấm công, tính lương. Chứa dữ liệu cá nhân nên cần phân quyền chặt.

## 6. Kiểm soát nội bộ

**Phân tách nhiệm vụ (SoD):** một người không nắm hai bước xung đột.

| Cặp quyền xung đột | Rủi ro |
|---|---|
| Tạo nhà cung cấp + duyệt thanh toán | Trả tiền cho nhà cung cấp ma |
| Tạo PO + xác nhận nhận hàng | Ghi nhận hàng không có thật |
| Bán hàng + ghi giảm công nợ | Che giấu tiền đã thu |

Kèm theo: hạn mức duyệt, nhật ký thay đổi (audit trail), rà soát quyền định kỳ.

## 7. Câu hỏi tự ôn

1. Vì sao tạo PO không sinh bút toán, còn nhận hàng thì có?
2. Tính lại ví dụ MRP khi lead time của chân là 3 tuần. Điều gì xảy ra với lệnh đầu tiên?
3. Lập bảng SoD cho quy trình O2C.
4. Vì sao không nên dự báo nhu cầu linh kiện độc lập với thành phẩm?

[tt99]: https://kpmg.com/vn/vi/insights/2025/11/key-changes-in-vietnamese-accounting-system-for-enterprises.html
[hd]: https://xaydungchinhsach.chinhphu.vn/nhung-diem-moi-cua-nghi-dinh-254-2026-nd-cp-va-thong-tu-91-2026-tt-btc-ve-hoa-don-dien-tu-chung-tu-dien-tu-119260717143502375.htm
