#!/usr/bin/env python3
"""Python runner and input validator for mfg-iso22000-haccp-food-safety."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "283",
  "slug": "mfg-iso22000-haccp-food-safety",
  "title": "Xây dựng kế hoạch HACCP và Quản lý an toàn thực phẩm ISO 22000",
  "description": "Thiết lập Chương trình tiên quyết (PRP/GMP/SSOP), phân tích mối nguy sinh học - hóa học - vật lý (HACCP) và xác định Điểm kiểm soát tới hạn (CCP) theo chuẩn ISO 22000:2018 để đảm bảo an toàn thực phẩm.",
  "category": "Sản xuất, Chất lượng, ISO & An toàn",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Mô tả sản phẩm và mục đích sử dụng",
      "detail": "Thành phần nguyên liệu, chỉ tiêu lý hóa/vi sinh, bao bì, hạn sử dụng, điều kiện bảo quản và đối tượng tiêu dùng (có nhóm nhạy cảm như trẻ em không)."
    },
    {
      "field": "Sơ đồ quy trình công nghệ (Process Flow)",
      "detail": "Từng bước từ tiếp nhận nguyên liệu, sơ chế, gia nhiệt/làm lạnh, đóng gói đến bảo quản và vận chuyển."
    },
    {
      "field": "Mặt bằng nhà xưởng (Layout)",
      "detail": "Sơ đồ phân vùng sạch - bẩn (High-risk/Low-risk), luồng đi của người, nguyên liệu, bán thành phẩm, rác thải và không khí."
    },
    {
      "field": "Danh mục hóa chất và thiết bị kiểm soát",
      "detail": "Hóa chất tẩy rửa/khử trùng (food-grade), chất gây dị ứng (Allergens) và thiết bị đo nhiệt độ, pH, máy dò kim loại/X-ray."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xây dựng Chương trình tiên quyết (PRP / GMP / SSOP)",
      "actions": [
        "Thiết lập các quy định vệ sinh nền tảng (PRP): kiểm soát nguồn nước, vệ sinh nhà xưởng, vệ sinh cá nhân công nhân, kiểm soát côn trùng gây hại (Pest Control), quản lý hóa chất và chất gây dị ứng.",
        "Kiểm tra sự phù hợp của mặt bằng theo nguyên tắc một chiều, tránh lây nhiễm chéo giữa khu vực nguyên liệu thô và khu vực thành phẩm."
      ]
    },
    {
      "stepTitle": "Thành lập đội HACCP, mô tả sản phẩm và xác nhận sơ đồ công nghệ",
      "actions": [
        "Thành lập đội An toàn thực phẩm đa lĩnh vực (Sản xuất, QC, R&D, Cơ điện) có chứng chỉ đào tạo HACCP/ISO 22000.",
        "Mô tả chi tiết sản phẩm, vẽ sơ đồ quy trình công nghệ và đi kiểm tra thực tế tại hiện trường (On-site Verification) để xác nhận sơ đồ đúng 100%."
      ]
    },
    {
      "stepTitle": "Phân tích mối nguy và xác định CCP / OPRP (Nguyên tắc 1 & 2)",
      "actions": [
        "Tại mỗi bước công nghệ, liệt kê đủ 3 nhóm mối nguy: Sinh học (vi khuẩn, nấm mốc), Hóa học (dư lượng thuốc BVTV, kháng sinh, chất tẩy rửa, dị ứng) và Vật lý (kim loại, thủy tinh, nhựa cứng).",
        "Đánh giá mức độ nghiêm trọng và xác suất xảy ra để chọn ra mối nguy đáng kể, sau đó dùng Cây quyết định (Decision Tree) phân loại biện pháp kiểm soát là OPRP hay CCP."
      ]
    },
    {
      "stepTitle": "Thiết lập giới hạn tới hạn, giám sát và hành động khắc phục (Nguyên tắc 3, 4, 5)",
      "actions": [
        "Xác định Giới hạn tới hạn (Critical Limit) đo lường được cho từng CCP (ví dụ: nhiệt độ tâm thanh trùng >= 75 độ C trong 15 phút, mẫu test Fe 1.5mm / SUS 2.0mm cho máy dò kim loại).",
        "Quy định rõ tần suất giám sát, người chịu trách nhiệm, phương pháp xử lý ngay khi vượt giới hạn (Correction & Corrective Action) và cô lập lô hàng nghi ngờ."
      ]
    },
    {
      "stepTitle": "Xác nhận giá trị sử dụng (Validation), thẩm tra (Verification) và lưu hồ sơ",
      "actions": [
        "Thực hiện xác nhận giá trị sử dụng (Validation) trước khi áp dụng để chứng minh giới hạn CCP tiêu diệt được mối nguy đạt chuẩn.",
        "Lập kế hoạch thẩm tra định kỳ (kiểm nghiệm mẫu thành phẩm bên thứ 3, hiệu chuẩn thiết bị đo, đánh giá nội bộ) và lưu trữ đầy đủ biểu mẫu giám sát CCP."
      ]
    }
  ],
  "rules": [
    "Phân biệt CCP và OPRP: CCP có Giới hạn tới hạn tuyệt đối (vượt là mất an toàn ngay, phải loại/xử lý lại sản phẩm); OPRP là biện pháp kiểm soát điều hành có Tiêu chí hành động (Action Criteria).",
    "Mọi CCP bắt buộc phải có bằng chứng khoa học/thực nghiệm chứng minh hiệu quả (Validation) trước khi vận hành chính thức.",
    "Nhật ký giám sát CCP phải ghi theo thời gian thực ngay tại thời điểm đo, không được điền bù cuối ngày."
  ],
  "pitfalls": [
    "Đưa quá nhiều bước vào làm CCP (ví dụ 8-10 CCP) trong khi thực chất chúng thuộc chương trình tiên quyết PRP hoặc OPRP, gây quá tải giám sát.",
    "Không phân tách luồng di chuyển hoặc không kiểm soát lây nhiễm chéo chất gây dị ứng (Allergen Cross-contact) trên cùng dây chuyền.",
    "Máy dò kim loại đặt ở đầu chuyền nhưng không có mẫu test chuẩn hoặc không kiểm tra độ nhạy định kỳ mỗi 1-2 giờ."
  ],
  "checklist": [
    "Tài liệu Chương trình tiên quyết PRP (GMP/SSOP) và Sơ đồ phân vùng vệ sinh nhà xưởng.",
    "Bảng Mô tả sản phẩm và Sơ đồ quy trình công nghệ đã được ký xác nhận kiểm chứng hiện trường.",
    "Bảng Phân tích mối nguy (Hazard Analysis) và Kế hoạch HACCP (Bảng kiểm soát CCP & OPRP).",
    "Biểu mẫu giám sát CCP hàng ngày, hồ sơ kiểm tra máy dò kim loại/nhiệt độ và kế hoạch thẩm tra định kỳ."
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
