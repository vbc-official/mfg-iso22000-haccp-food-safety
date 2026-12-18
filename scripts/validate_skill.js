#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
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
