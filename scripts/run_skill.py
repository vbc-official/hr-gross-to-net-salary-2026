#!/usr/bin/env python3
"""Python runner and input validator for hr-gross-to-net-salary-2026."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
