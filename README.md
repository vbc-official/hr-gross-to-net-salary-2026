# Quy đổi lương Gross sang Net và Net sang Gross chuẩn 2026

> **Nhóm chuyên môn:** Nhân sự, Lao động, Lương & BHXH 2026 | **Kho độc lập:** `vbc-official/hr-gross-to-net-salary-2026` | **Giấy phép:** MIT

Tính toán chính xác bảng lương, quy đổi lương Gross sang Net và Net sang Gross theo quy định BHXH, BHYT, BHTN, mức lương tối thiểu vùng và quy định thuế TNCN áp dụng năm 2026.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Quy đổi lương Gross sang Net và Net sang Gross chuẩn 2026** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi đàm phán mức lương Net với ứng viên và cần quy đổi sang tổng chi phí Gross để lập Offer Letter.
- Khi lập bảng lương hàng tháng, kiểm tra lại số tiền thực nhận (Net), tiền đóng bảo hiểm và thuế TNCN phải khấu trừ.
- Khi lập dự toán ngân sách nhân sự (Headcount Budget) bao gồm cả phần đóng góp của người sử dụng lao động.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `hr-gross-to-net-salary-2026` để thực hiện: Quy đổi lương Gross sang Net và Net sang Gross chuẩn 2026."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Quy đổi lương Gross sang Net và Net sang Gross chuẩn 2026."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Quy đổi lương Gross sang Net và Net sang Gross chuẩn 2026."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Thuế thu nhập cá nhân và các nghị quyết điều chỉnh mức giảm trừ gia cảnh có hiệu lực áp dụng năm 2026 (cần xác nhận mức giảm trừ gia cảnh hiện hành tại thời điểm chi trả).
- Luật BHXH 2024 (41/2024/QH15), Luật BHYT sửa đổi, Luật Việc làm về tỷ lệ và mức trần đóng bảo hiểm bắt buộc.
- Nghị định quy định mức lương tối thiểu vùng và mức lương cơ sở (hoặc mức tham chiếu theo Luật BHXH 2024) áp dụng trong năm 2026.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Loại lương đầu vào và giá trị** | Lương Gross hoặc lương Net thỏa thuận, phân tách phần lương đóng BHXH và các khoản phụ cấp miễn thuế (ăn trưa, điện thoại, trang phục). |
| **Vùng lương tối thiểu và đối tượng** | Vùng I, II, III hoặc IV; lao động Việt Nam hay lao động nước ngoài (khác tỷ lệ BHTN). |
| **Số người phụ thuộc** | Số lượng người phụ thuộc đã đăng ký giảm trừ gia cảnh hợp lệ. |
| **Thông số tham chiếu năm 2026** | Mức tham chiếu đóng BHXH/BHYT, mức lương tối thiểu vùng đóng BHTN và mức giảm trừ gia cảnh bản thân/người phụ thuộc áp dụng tại kỳ tính lương. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Loại lương đầu vào và giá trị": "<Lương Gross hoặc lương Net thỏa thuận, phân tách>",
  "Vùng lương tối thiểu và đối tượng": "<Vùng I, II, III hoặc IV; lao động Việt Nam hay l>",
  "Số người phụ thuộc": "<Số lượng người phụ thuộc đã đăng ký giảm trừ gia>",
  "Thông số tham chiếu năm 2026": "<Mức tham chiếu đóng BHXH/BHYT, mức lương tối thi>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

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

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Tỷ lệ bảo hiểm bắt buộc chuẩn (NLĐ Việt Nam): NLĐ đóng 10.5% (8% BHXH + 1.5% BHYT + 1% BHTN); NSDLĐ đóng 21.5% (17.5% BHXH + 3% BHYT + 1% BHTN) + 2% KPCĐ.
- Tỷ lệ bảo hiểm NLĐ nước ngoài: NLĐ đóng 9.5% (8% BHXH + 1.5% BHYT, không đóng BHTN); NSDLĐ đóng 20.5% (17.5% BHXH + 3% BHYT).
- Lương Net = Lương Gross - Bảo hiểm NLĐ đóng - Thuế TNCN (đã trừ các khoản miễn thuế hợp lệ).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Quên áp dụng mức trần 20 lần mức tham chiếu cho BHXH/BHYT và 20 lần lương tối thiểu vùng cho BHTN đối với nhân sự lương cao.
- [!] Tính nhầm BHTN cho lao động nước ngoài hoặc đóng BHXH trên cả phụ cấp ăn trưa, xăng xe.
- [!] Quy đổi Net sang Gross sai khi mức lương Net rơi vào ranh giới giữa hai bậc thuế hoặc khi mức đóng bảo hiểm vượt trần.

### Checklist đầu ra bắt buộc
- [ ] Bảng tính chi tiết Gross -> Net hoặc Net -> Gross với đầy đủ từng cấu phần thu nhập.
- [ ] Bảng tính Tổng chi phí sử dụng lao động (Gross + 21.5% bảo hiểm NSDLĐ + 2% KPCĐ).
- [ ] Kiểm tra đối chiếu lại kết quả quy đổi ngược (Net -> Gross -> Net phải khớp chính xác).
- [ ] Ghi chú rõ giả định về mức tham chiếu, lương tối thiểu vùng và mức giảm trừ gia cảnh đang áp dụng.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/hr-gross-to-net-salary-2026.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\hr-gross-to-net-salary-2026` (Windows) hoặc `~/.gemini/config/plugins/hr-gross-to-net-salary-2026` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/hr-gross-to-net-salary-2026/` vào `.agents/skills/hr-gross-to-net-salary-2026` hoặc `.claude/skills/hr-gross-to-net-salary-2026`.

### Cấu trúc tệp trong Repository
```text
hr-gross-to-net-salary-2026/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/hr-gross-to-net-salary-2026/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
