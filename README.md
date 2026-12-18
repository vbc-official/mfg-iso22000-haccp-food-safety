# Xây dựng kế hoạch HACCP và Quản lý an toàn thực phẩm ISO 22000

> **Nhóm chuyên môn:** Sản xuất, Chất lượng, ISO & An toàn | **Kho độc lập:** `vbc-official/mfg-iso22000-haccp-food-safety` | **Giấy phép:** MIT

Thiết lập Chương trình tiên quyết (PRP/GMP/SSOP), phân tích mối nguy sinh học - hóa học - vật lý (HACCP) và xác định Điểm kiểm soát tới hạn (CCP) theo chuẩn ISO 22000:2018 để đảm bảo an toàn thực phẩm.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Xây dựng kế hoạch HACCP và Quản lý an toàn thực phẩm ISO 22000** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Nhà máy chế biến thực phẩm, đồ uống, bao bì tiếp xúc thực phẩm hoặc thức ăn chăn nuôi cần đạt chứng nhận HACCP hoặc ISO 22000:2018.
- Cần rà soát lại mối nguy an toàn thực phẩm khi thay đổi công thức, dây chuyền thiết bị hoặc bổ sung sản phẩm mới.
- Cần chuẩn bị hồ sơ đáp ứng điều kiện An toàn thực phẩm theo quy định của cơ quan quản lý và yêu cầu xuất khẩu.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `mfg-iso22000-haccp-food-safety` để thực hiện: Xây dựng kế hoạch HACCP và Quản lý an toàn thực phẩm ISO 22000."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Xây dựng kế hoạch HACCP và Quản lý an toàn thực phẩm ISO 22000."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Xây dựng kế hoạch HACCP và Quản lý an toàn thực phẩm ISO 22000."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Tiêu chuẩn quốc tế ISO 22000:2018 (Hệ thống quản lý an toàn thực phẩm) và tiêu chuẩn kỹ thuật PRP (ISO/TS 22002-1 cho sản xuất thực phẩm).
- Tiêu chuẩn TCVN 5603:2023 (CXC 1-1969, Rev. 2022) - Nguyên tắc chung về vệ sinh thực phẩm và 7 nguyên tắc HACCP của Codex Alimentarius.
- Luật An toàn thực phẩm 55/2010/QH12 và Nghị định 15/2018/NĐ-CP quy định chi tiết thi hành một số điều của Luật ATTP.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Mô tả sản phẩm và mục đích sử dụng** | Thành phần nguyên liệu, chỉ tiêu lý hóa/vi sinh, bao bì, hạn sử dụng, điều kiện bảo quản và đối tượng tiêu dùng (có nhóm nhạy cảm như trẻ em không). |
| **Sơ đồ quy trình công nghệ (Process Flow)** | Từng bước từ tiếp nhận nguyên liệu, sơ chế, gia nhiệt/làm lạnh, đóng gói đến bảo quản và vận chuyển. |
| **Mặt bằng nhà xưởng (Layout)** | Sơ đồ phân vùng sạch - bẩn (High-risk/Low-risk), luồng đi của người, nguyên liệu, bán thành phẩm, rác thải và không khí. |
| **Danh mục hóa chất và thiết bị kiểm soát** | Hóa chất tẩy rửa/khử trùng (food-grade), chất gây dị ứng (Allergens) và thiết bị đo nhiệt độ, pH, máy dò kim loại/X-ray. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Mô tả sản phẩm và mục đích sử dụng": "<Thành phần nguyên liệu, chỉ tiêu lý hóa/vi sinh,>",
  "Sơ đồ quy trình công nghệ (Process Flow)": "<Từng bước từ tiếp nhận nguyên liệu, sơ chế, gia >",
  "Mặt bằng nhà xưởng (Layout)": "<Sơ đồ phân vùng sạch - bẩn (High-risk/Low-risk),>",
  "Danh mục hóa chất và thiết bị kiểm soát": "<Hóa chất tẩy rửa/khử trùng (food-grade), chất gâ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xây dựng Chương trình tiên quyết (PRP / GMP / SSOP)
  - Thiết lập các quy định vệ sinh nền tảng (PRP): kiểm soát nguồn nước, vệ sinh nhà xưởng, vệ sinh cá nhân công nhân, kiểm soát côn trùng gây hại (Pest Control), quản lý hóa chất và chất gây dị ứng.
  - Kiểm tra sự phù hợp của mặt bằng theo nguyên tắc một chiều, tránh lây nhiễm chéo giữa khu vực nguyên liệu thô và khu vực thành phẩm.

### Bước 2: Thành lập đội HACCP, mô tả sản phẩm và xác nhận sơ đồ công nghệ
  - Thành lập đội An toàn thực phẩm đa lĩnh vực (Sản xuất, QC, R&D, Cơ điện) có chứng chỉ đào tạo HACCP/ISO 22000.
  - Mô tả chi tiết sản phẩm, vẽ sơ đồ quy trình công nghệ và đi kiểm tra thực tế tại hiện trường (On-site Verification) để xác nhận sơ đồ đúng 100%.

### Bước 3: Phân tích mối nguy và xác định CCP / OPRP (Nguyên tắc 1 & 2)
  - Tại mỗi bước công nghệ, liệt kê đủ 3 nhóm mối nguy: Sinh học (vi khuẩn, nấm mốc), Hóa học (dư lượng thuốc BVTV, kháng sinh, chất tẩy rửa, dị ứng) và Vật lý (kim loại, thủy tinh, nhựa cứng).
  - Đánh giá mức độ nghiêm trọng và xác suất xảy ra để chọn ra mối nguy đáng kể, sau đó dùng Cây quyết định (Decision Tree) phân loại biện pháp kiểm soát là OPRP hay CCP.

### Bước 4: Thiết lập giới hạn tới hạn, giám sát và hành động khắc phục (Nguyên tắc 3, 4, 5)
  - Xác định Giới hạn tới hạn (Critical Limit) đo lường được cho từng CCP (ví dụ: nhiệt độ tâm thanh trùng >= 75 độ C trong 15 phút, mẫu test Fe 1.5mm / SUS 2.0mm cho máy dò kim loại).
  - Quy định rõ tần suất giám sát, người chịu trách nhiệm, phương pháp xử lý ngay khi vượt giới hạn (Correction & Corrective Action) và cô lập lô hàng nghi ngờ.

### Bước 5: Xác nhận giá trị sử dụng (Validation), thẩm tra (Verification) và lưu hồ sơ
  - Thực hiện xác nhận giá trị sử dụng (Validation) trước khi áp dụng để chứng minh giới hạn CCP tiêu diệt được mối nguy đạt chuẩn.
  - Lập kế hoạch thẩm tra định kỳ (kiểm nghiệm mẫu thành phẩm bên thứ 3, hiệu chuẩn thiết bị đo, đánh giá nội bộ) và lưu trữ đầy đủ biểu mẫu giám sát CCP.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Phân biệt CCP và OPRP: CCP có Giới hạn tới hạn tuyệt đối (vượt là mất an toàn ngay, phải loại/xử lý lại sản phẩm); OPRP là biện pháp kiểm soát điều hành có Tiêu chí hành động (Action Criteria).
- Mọi CCP bắt buộc phải có bằng chứng khoa học/thực nghiệm chứng minh hiệu quả (Validation) trước khi vận hành chính thức.
- Nhật ký giám sát CCP phải ghi theo thời gian thực ngay tại thời điểm đo, không được điền bù cuối ngày.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Đưa quá nhiều bước vào làm CCP (ví dụ 8-10 CCP) trong khi thực chất chúng thuộc chương trình tiên quyết PRP hoặc OPRP, gây quá tải giám sát.
- [!] Không phân tách luồng di chuyển hoặc không kiểm soát lây nhiễm chéo chất gây dị ứng (Allergen Cross-contact) trên cùng dây chuyền.
- [!] Máy dò kim loại đặt ở đầu chuyền nhưng không có mẫu test chuẩn hoặc không kiểm tra độ nhạy định kỳ mỗi 1-2 giờ.

### Checklist đầu ra bắt buộc
- [ ] Tài liệu Chương trình tiên quyết PRP (GMP/SSOP) và Sơ đồ phân vùng vệ sinh nhà xưởng.
- [ ] Bảng Mô tả sản phẩm và Sơ đồ quy trình công nghệ đã được ký xác nhận kiểm chứng hiện trường.
- [ ] Bảng Phân tích mối nguy (Hazard Analysis) và Kế hoạch HACCP (Bảng kiểm soát CCP & OPRP).
- [ ] Biểu mẫu giám sát CCP hàng ngày, hồ sơ kiểm tra máy dò kim loại/nhiệt độ và kế hoạch thẩm tra định kỳ.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/mfg-iso22000-haccp-food-safety.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\mfg-iso22000-haccp-food-safety` (Windows) hoặc `~/.gemini/config/plugins/mfg-iso22000-haccp-food-safety` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/mfg-iso22000-haccp-food-safety/` vào `.agents/skills/mfg-iso22000-haccp-food-safety` hoặc `.claude/skills/mfg-iso22000-haccp-food-safety`.

### Cấu trúc tệp trong Repository
```text
mfg-iso22000-haccp-food-safety/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/mfg-iso22000-haccp-food-safety/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
