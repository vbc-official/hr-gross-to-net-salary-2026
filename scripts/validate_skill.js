#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "054",
  "slug": "hr-gross-to-net-salary-2026",
  "title": "Quy đổi lương Gross sang Net và Net sang Gross chuẩn 2026",
  "description": "Tính toán chính xác bảng lương, quy đổi lương Gross sang Net và Net sang Gross theo quy định BHXH, BHYT, BHTN, mức lương tối thiểu vùng và quy định thuế TNCN áp dụng năm 2026.",
  "category": "Nhân sự, Lao động, Lương & BHXH 2026",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Loại lương đầu vào và giá trị",
      "detail": "Lương Gross hoặc lương Net thỏa thuận, phân tách phần lương đóng BHXH và các khoản phụ cấp miễn thuế (ăn trưa, điện thoại, trang phục)."
    },
    {
      "field": "Vùng lương tối thiểu và đối tượng",
      "detail": "Vùng I, II, III hoặc IV; lao động Việt Nam hay lao động nước ngoài (khác tỷ lệ BHTN)."
    },
    {
      "field": "Số người phụ thuộc",
      "detail": "Số lượng người phụ thuộc đã đăng ký giảm trừ gia cảnh hợp lệ."
    },
    {
      "field": "Thông số tham chiếu năm 2026",
      "detail": "Mức tham chiếu đóng BHXH/BHYT, mức lương tối thiểu vùng đóng BHTN và mức giảm trừ gia cảnh bản thân/người phụ thuộc áp dụng tại kỳ tính lương."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định các khoản thu nhập chịu thuế và miễn thuế",
      "actions": [
        "Tách riêng các khoản được miễn thuế TNCN theo đúng hạn mức quy chế công ty (tiền ăn giữa ca/trưa, phụ cấp điện thoại, công tác phí, trang phục).",
        "Xác định tổng thu nhập làm căn cứ tính đóng BHXH bắt buộc (lương chính + phụ cấp lương)."
      ]
    },
    {
      "stepTitle": "Tính các khoản bảo hiểm bắt buộc phần NLĐ đóng",
      "actions": [
        "Áp dụng tỷ lệ NLĐ Việt Nam: 8% BHXH + 1.5% BHYT + 1% BHTN = 10.5% trên quỹ lương đóng BHXH.",
        "Áp dụng trần đóng: BHXH và BHYT tối đa bằng 20 lần mức tham chiếu (lương cơ sở); BHTN tối đa bằng 20 lần mức lương tối thiểu vùng."
      ]
    },
    {
      "stepTitle": "Tính thu nhập tính thuế và thuế TNCN (Gross -> Net)",
      "actions": [
        "Tính Thu nhập chịu thuế = Tổng thu nhập - Các khoản miễn thuế.",
        "Tính Thu nhập tính thuế = Thu nhập chịu thuế - Bảo hiểm NLĐ đóng - Giảm trừ bản thân - (Số người phụ thuộc x Giảm trừ người phụ thuộc) - Từ thiện hợp lệ.",
        "Áp dụng biểu thuế lũy tiến từng phần để ra Thuế TNCN, từ đó suy ra Lương Net = Tổng thu nhập - Bảo hiểm NLĐ - Thuế TNCN."
      ]
    },
    {
      "stepTitle": "Thực hiện quy đổi ngược (Net -> Gross)",
      "actions": [
        "Tính Thu nhập làm căn cứ quy đổi = Lương Net - Các khoản miễn thuế - Giảm trừ gia cảnh (nếu lương Net chưa trừ bảo hiểm thì xử lý đồng thời biến bảo hiểm theo trần).",
        "Tra bảng quy đổi thu nhập tính thuế (hoặc giải phương trình lặp theo từng bậc lũy tiến) để ra Thu nhập tính thuế, cộng lại Bảo hiểm NLĐ và Giảm trừ để ra Lương Gross."
      ]
    },
    {
      "stepTitle": "Tính tổng chi phí công ty (Total Cost to Company)",
      "actions": [
        "Cộng phần đóng góp của NSDLĐ: 17.5% BHXH (14% hưu trí tử tuất, 3% ốm đau thai sản, 0.5% TNLĐ-BNN) + 3% BHYT + 1% BHTN = 21.5% (cộng thêm 2% Kinh phí công đoàn nếu thuộc diện đóng).",
        "Xuất bảng giải trình chi tiết từng dòng để NLĐ và bộ phận tài chính đối chiếu."
      ]
    }
  ],
  "rules": [
    "Tỷ lệ bảo hiểm bắt buộc chuẩn (NLĐ Việt Nam): NLĐ đóng 10.5% (8% BHXH + 1.5% BHYT + 1% BHTN); NSDLĐ đóng 21.5% (17.5% BHXH + 3% BHYT + 1% BHTN) + 2% KPCĐ.",
    "Tỷ lệ bảo hiểm NLĐ nước ngoài: NLĐ đóng 9.5% (8% BHXH + 1.5% BHYT, không đóng BHTN); NSDLĐ đóng 20.5% (17.5% BHXH + 3% BHYT).",
    "Lương Net = Lương Gross - Bảo hiểm NLĐ đóng - Thuế TNCN (đã trừ các khoản miễn thuế hợp lệ)."
  ],
  "pitfalls": [
    "Quên áp dụng mức trần 20 lần mức tham chiếu cho BHXH/BHYT và 20 lần lương tối thiểu vùng cho BHTN đối với nhân sự lương cao.",
    "Tính nhầm BHTN cho lao động nước ngoài hoặc đóng BHXH trên cả phụ cấp ăn trưa, xăng xe.",
    "Quy đổi Net sang Gross sai khi mức lương Net rơi vào ranh giới giữa hai bậc thuế hoặc khi mức đóng bảo hiểm vượt trần."
  ],
  "checklist": [
    "Bảng tính chi tiết Gross -> Net hoặc Net -> Gross với đầy đủ từng cấu phần thu nhập.",
    "Bảng tính Tổng chi phí sử dụng lao động (Gross + 21.5% bảo hiểm NSDLĐ + 2% KPCĐ).",
    "Kiểm tra đối chiếu lại kết quả quy đổi ngược (Net -> Gross -> Net phải khớp chính xác).",
    "Ghi chú rõ giả định về mức tham chiếu, lương tối thiểu vùng và mức giảm trừ gia cảnh đang áp dụng."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
