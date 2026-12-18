---
name: hr-gross-to-net-salary-2026
description: >-
  Kích hoạt khi: Khi đàm phán mức lương Net với ứng viên và cần quy đổi sang tổng chi phí Gross để lập Offer Letter. Tính toán chính xác bảng lương, quy đổi lương Gross sang Net và Net sang Gross theo quy định BHXH, BHYT, BHTN, mức lương tối thiểu vùng và quy định thuế TNCN áp dụng năm 2026. Đầu ra: Bảng tính chi tiết Gross -> Net hoặc Net -> Gross với đầy đủ từng cấu phần thu nhập.
---

# Quy đổi lương Gross sang Net và Net sang Gross chuẩn 2026

> **Nhóm chuyên môn:** Nhân sự, Lao động, Lương & BHXH 2026 | **Repository:** `vbc-official/hr-gross-to-net-salary-2026`

## 1. Khi nào kích hoạt
- Khi đàm phán mức lương Net với ứng viên và cần quy đổi sang tổng chi phí Gross để lập Offer Letter.
- Khi lập bảng lương hàng tháng, kiểm tra lại số tiền thực nhận (Net), tiền đóng bảo hiểm và thuế TNCN phải khấu trừ.
- Khi lập dự toán ngân sách nhân sự (Headcount Budget) bao gồm cả phần đóng góp của người sử dụng lao động.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Luật Thuế thu nhập cá nhân và các nghị quyết điều chỉnh mức giảm trừ gia cảnh có hiệu lực áp dụng năm 2026 (cần xác nhận mức giảm trừ gia cảnh hiện hành tại thời điểm chi trả).
- Luật BHXH 2024 (41/2024/QH15), Luật BHYT sửa đổi, Luật Việc làm về tỷ lệ và mức trần đóng bảo hiểm bắt buộc.
- Nghị định quy định mức lương tối thiểu vùng và mức lương cơ sở (hoặc mức tham chiếu theo Luật BHXH 2024) áp dụng trong năm 2026.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Loại lương đầu vào và giá trị** | Lương Gross hoặc lương Net thỏa thuận, phân tách phần lương đóng BHXH và các khoản phụ cấp miễn thuế (ăn trưa, điện thoại, trang phục). |
| **Vùng lương tối thiểu và đối tượng** | Vùng I, II, III hoặc IV; lao động Việt Nam hay lao động nước ngoài (khác tỷ lệ BHTN). |
| **Số người phụ thuộc** | Số lượng người phụ thuộc đã đăng ký giảm trừ gia cảnh hợp lệ. |
| **Thông số tham chiếu năm 2026** | Mức tham chiếu đóng BHXH/BHYT, mức lương tối thiểu vùng đóng BHTN và mức giảm trừ gia cảnh bản thân/người phụ thuộc áp dụng tại kỳ tính lương. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Xác định các khoản thu nhập chịu thuế và miễn thuế
  - Tách riêng các khoản được miễn thuế TNCN theo đúng hạn mức quy chế công ty (tiền ăn giữa ca/trưa, phụ cấp điện thoại, công tác phí, trang phục).
  - Xác định tổng thu nhập làm căn cứ tính đóng BHXH bắt buộc (lương chính + phụ cấp lương).

### Bước 2: Tính các khoản bảo hiểm bắt buộc phần NLĐ đóng
  - Áp dụng tỷ lệ NLĐ Việt Nam: 8% BHXH + 1.5% BHYT + 1% BHTN = 10.5% trên quỹ lương đóng BHXH.
  - Áp dụng trần đóng: BHXH và BHYT tối đa bằng 20 lần mức tham chiếu (lương cơ sở); BHTN tối đa bằng 20 lần mức lương tối thiểu vùng.

### Bước 3: Tính thu nhập tính thuế và thuế TNCN (Gross -> Net)
  - Tính Thu nhập chịu thuế = Tổng thu nhập - Các khoản miễn thuế.
  - Tính Thu nhập tính thuế = Thu nhập chịu thuế - Bảo hiểm NLĐ đóng - Giảm trừ bản thân - (Số người phụ thuộc x Giảm trừ người phụ thuộc) - Từ thiện hợp lệ.
  - Áp dụng biểu thuế lũy tiến từng phần để ra Thuế TNCN, từ đó suy ra Lương Net = Tổng thu nhập - Bảo hiểm NLĐ - Thuế TNCN.

### Bước 4: Thực hiện quy đổi ngược (Net -> Gross)
  - Tính Thu nhập làm căn cứ quy đổi = Lương Net - Các khoản miễn thuế - Giảm trừ gia cảnh (nếu lương Net chưa trừ bảo hiểm thì xử lý đồng thời biến bảo hiểm theo trần).
  - Tra bảng quy đổi thu nhập tính thuế (hoặc giải phương trình lặp theo từng bậc lũy tiến) để ra Thu nhập tính thuế, cộng lại Bảo hiểm NLĐ và Giảm trừ để ra Lương Gross.

### Bước 5: Tính tổng chi phí công ty (Total Cost to Company)
  - Cộng phần đóng góp của NSDLĐ: 17.5% BHXH (14% hưu trí tử tuất, 3% ốm đau thai sản, 0.5% TNLĐ-BNN) + 3% BHYT + 1% BHTN = 21.5% (cộng thêm 2% Kinh phí công đoàn nếu thuộc diện đóng).
  - Xuất bảng giải trình chi tiết từng dòng để NLĐ và bộ phận tài chính đối chiếu.

## 5. Công thức & Quy tắc kiểm soát
- Tỷ lệ bảo hiểm bắt buộc chuẩn (NLĐ Việt Nam): NLĐ đóng 10.5% (8% BHXH + 1.5% BHYT + 1% BHTN); NSDLĐ đóng 21.5% (17.5% BHXH + 3% BHYT + 1% BHTN) + 2% KPCĐ.
- Tỷ lệ bảo hiểm NLĐ nước ngoài: NLĐ đóng 9.5% (8% BHXH + 1.5% BHYT, không đóng BHTN); NSDLĐ đóng 20.5% (17.5% BHXH + 3% BHYT).
- Lương Net = Lương Gross - Bảo hiểm NLĐ đóng - Thuế TNCN (đã trừ các khoản miễn thuế hợp lệ).

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Quên áp dụng mức trần 20 lần mức tham chiếu cho BHXH/BHYT và 20 lần lương tối thiểu vùng cho BHTN đối với nhân sự lương cao.
- [!] Tính nhầm BHTN cho lao động nước ngoài hoặc đóng BHXH trên cả phụ cấp ăn trưa, xăng xe.
- [!] Quy đổi Net sang Gross sai khi mức lương Net rơi vào ranh giới giữa hai bậc thuế hoặc khi mức đóng bảo hiểm vượt trần.

### Checklist đầu ra bắt buộc
- [ ] Bảng tính chi tiết Gross -> Net hoặc Net -> Gross với đầy đủ từng cấu phần thu nhập.
- [ ] Bảng tính Tổng chi phí sử dụng lao động (Gross + 21.5% bảo hiểm NSDLĐ + 2% KPCĐ).
- [ ] Kiểm tra đối chiếu lại kết quả quy đổi ngược (Net -> Gross -> Net phải khớp chính xác).
- [ ] Ghi chú rõ giả định về mức tham chiếu, lương tối thiểu vùng và mức giảm trừ gia cảnh đang áp dụng.
