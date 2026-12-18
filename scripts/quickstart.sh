#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="283"
SKILL_SLUG="mfg-iso22000-haccp-food-safety"
REPO_URL="https://github.com/vbc-official/mfg-iso22000-haccp-food-safety.git"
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
  printf '  - %s: %s\n' "Mô tả sản phẩm và mục đích sử dụng" "Thành phần nguyên liệu, chỉ tiêu lý hóa/vi sinh, bao bì, hạn sử dụng, điều kiện bảo quản và đối tượng tiêu dùng (có nhóm nhạy cảm như trẻ em không)."
  printf '  - %s: %s\n' "Sơ đồ quy trình công nghệ (Process Flow)" "Từng bước từ tiếp nhận nguyên liệu, sơ chế, gia nhiệt/làm lạnh, đóng gói đến bảo quản và vận chuyển."
  printf '  - %s: %s\n' "Mặt bằng nhà xưởng (Layout)" "Sơ đồ phân vùng sạch - bẩn (High-risk/Low-risk), luồng đi của người, nguyên liệu, bán thành phẩm, rác thải và không khí."
  printf '  - %s: %s\n' "Danh mục hóa chất và thiết bị kiểm soát" "Hóa chất tẩy rửa/khử trùng (food-grade), chất gây dị ứng (Allergens) và thiết bị đo nhiệt độ, pH, máy dò kim loại/X-ray."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Tài liệu Chương trình tiên quyết PRP (GMP/SSOP) và Sơ đồ phân vùng vệ sinh nhà xưởng."
  printf '%s\n' "2. [ ] Bảng Mô tả sản phẩm và Sơ đồ quy trình công nghệ đã được ký xác nhận kiểm chứng hiện trường."
  printf '%s\n' "3. [ ] Bảng Phân tích mối nguy (Hazard Analysis) và Kế hoạch HACCP (Bảng kiểm soát CCP & OPRP)."
  printf '%s\n' "4. [ ] Biểu mẫu giám sát CCP hàng ngày, hồ sơ kiểm tra máy dò kim loại/nhiệt độ và kế hoạch thẩm tra định kỳ."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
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
