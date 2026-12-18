#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="054"
SKILL_SLUG="hr-gross-to-net-salary-2026"
REPO_URL="https://github.com/vbc-official/hr-gross-to-net-salary-2026.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Loại lương đầu vào và giá trị" "Lương Gross hoặc lương Net thỏa thuận, phân tách phần lương đóng BHXH và các khoản phụ cấp miễn thuế (ăn trưa, điện thoại, trang phục)."
  printf '  - %s: %s\n' "Vùng lương tối thiểu và đối tượng" "Vùng I, II, III hoặc IV; lao động Việt Nam hay lao động nước ngoài (khác tỷ lệ BHTN)."
  printf '  - %s: %s\n' "Số người phụ thuộc" "Số lượng người phụ thuộc đã đăng ký giảm trừ gia cảnh hợp lệ."
  printf '  - %s: %s\n' "Thông số tham chiếu năm 2026" "Mức tham chiếu đóng BHXH/BHYT, mức lương tối thiểu vùng đóng BHTN và mức giảm trừ gia cảnh bản thân/người phụ thuộc áp dụng tại kỳ tính lương."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng tính chi tiết Gross -> Net hoặc Net -> Gross với đầy đủ từng cấu phần thu nhập."
  printf '%s\n' "2. [ ] Bảng tính Tổng chi phí sử dụng lao động (Gross + 21.5% bảo hiểm NSDLĐ + 2% KPCĐ)."
  printf '%s\n' "3. [ ] Kiểm tra đối chiếu lại kết quả quy đổi ngược (Net -> Gross -> Net phải khớp chính xác)."
  printf '%s\n' "4. [ ] Ghi chú rõ giả định về mức tham chiếu, lương tối thiểu vùng và mức giảm trừ gia cảnh đang áp dụng."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --playbook)
    printf 'Workflow Playbook for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. Xác định các khoản thu nhập chịu thuế và miễn thuế"
  printf '   - %s\n' "Tách riêng các khoản được miễn thuế TNCN theo đúng hạn mức quy chế công ty (tiền ăn giữa ca/trưa, phụ cấp điện thoại, công tác phí, trang phục)."
  printf '   - %s\n' "Xác định tổng thu nhập làm căn cứ tính đóng BHXH bắt buộc (lương chính + phụ cấp lương)."
  printf '%s\n' "2. Tính các khoản bảo hiểm bắt buộc phần NLĐ đóng"
  printf '   - %s\n' "Áp dụng tỷ lệ NLĐ Việt Nam: 8% BHXH + 1.5% BHYT + 1% BHTN = 10.5% trên quỹ lương đóng BHXH."
  printf '   - %s\n' "Áp dụng trần đóng: BHXH và BHYT tối đa bằng 20 lần mức tham chiếu (lương cơ sở); BHTN tối đa bằng 20 lần mức lương tối thiểu vùng."
  printf '%s\n' "3. Tính thu nhập tính thuế và thuế TNCN (Gross -> Net)"
  printf '   - %s\n' "Tính Thu nhập chịu thuế = Tổng thu nhập - Các khoản miễn thuế."
  printf '   - %s\n' "Tính Thu nhập tính thuế = Thu nhập chịu thuế - Bảo hiểm NLĐ đóng - Giảm trừ bản thân - (Số người phụ thuộc x Giảm trừ người phụ thuộc) - Từ thiện hợp lệ."
  printf '   - %s\n' "Áp dụng biểu thuế lũy tiến từng phần để ra Thuế TNCN, từ đó suy ra Lương Net = Tổng thu nhập - Bảo hiểm NLĐ - Thuế TNCN."
  printf '%s\n' "4. Thực hiện quy đổi ngược (Net -> Gross)"
  printf '   - %s\n' "Tính Thu nhập làm căn cứ quy đổi = Lương Net - Các khoản miễn thuế - Giảm trừ gia cảnh (nếu lương Net chưa trừ bảo hiểm thì xử lý đồng thời biến bảo hiểm theo trần)."
  printf '   - %s\n' "Tra bảng quy đổi thu nhập tính thuế (hoặc giải phương trình lặp theo từng bậc lũy tiến) để ra Thu nhập tính thuế, cộng lại Bảo hiểm NLĐ và Giảm trừ để ra Lương Gross."
  printf '%s\n' "5. Tính tổng chi phí công ty (Total Cost to Company)"
  printf '   - %s\n' "Cộng phần đóng góp của NSDLĐ: 17.5% BHXH (14% hưu trí tử tuất, 3% ốm đau thai sản, 0.5% TNLĐ-BNN) + 3% BHYT + 1% BHTN = 21.5% (cộng thêm 2% Kinh phí công đoàn nếu thuộc diện đóng)."
  printf '   - %s\n' "Xuất bảng giải trình chi tiết từng dòng để NLĐ và bộ phận tài chính đối chiếu."
    printf '\nRules & Guardrails:\n'
  printf '  * %s\n' "Tỷ lệ bảo hiểm bắt buộc chuẩn (NLĐ Việt Nam): NLĐ đóng 10.5% (8% BHXH + 1.5% BHYT + 1% BHTN); NSDLĐ đóng 21.5% (17.5% BHXH + 3% BHYT + 1% BHTN) + 2% KPCĐ."
  printf '  * %s\n' "Tỷ lệ bảo hiểm NLĐ nước ngoài: NLĐ đóng 9.5% (8% BHXH + 1.5% BHYT, không đóng BHTN); NSDLĐ đóng 20.5% (17.5% BHXH + 3% BHYT)."
  printf '  * %s\n' "Lương Net = Lương Gross - Bảo hiểm NLĐ đóng - Thuế TNCN (đã trừ các khoản miễn thuế hợp lệ)."
    ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
