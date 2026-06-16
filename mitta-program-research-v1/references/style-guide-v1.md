# Style Guide V1.0

This style guide is based on the user's final visual references:

- `学校调研 SOP+Sample V1.0.xlsx`
- `专业调研 SOP+Sample V1.0.xlsx`

## Global Workbook Style

- Font: 10 pt for most cells; 11 pt bold may be used for merged school identity cells.
- Long text: wrap text on.
- Alignment:
  - headers: horizontal center, vertical center
  - merged school-level cells: horizontal center, vertical center
  - long content cells: left aligned, vertical center or top depending on density
- Use thin borders on all populated cells.
- Avoid extra blank sheets.
- Do not use `同上`; merge repeated cells.
- Formal output may use red font for uncertain or unverified content.

## Color System

- Top-level header fill: dark blue `#1F4E79`, white bold text.
- Subheader fill: light blue `#D9EAF7`, dark bold text.
- Alternating content fill:
  - pale blue `#EAF4FB`
  - white `#FFFFFF`
- Merged school identity cells may use pale green `#E2F0D9`.
- Warning / unverified content: red font `#C00000`.

## Rules Sheet Style

If creating a rules/reference sheet:

- Columns: `模块`, `表格位置/合并规则`, `内容要求`, `格式要求`, `证据/来源要求`, `示例写法`
- School Rules widths: A 22, B 40, C 52, D 38, E 44, F 56
- Program Rules widths: A 22, B 42, C 56, D 40, E 52, F 58
- Header row height: 28
- Body row height:
  - School Rules: 112
  - Program Rules: 122

## 学校调研 Sheet Style

Headers use two rows:

- A1:A2 `院校信息`
- B1:B2 `专业`
- C1:E1 `专业选择分析`
- C2 `难度分析`
- D2 `学校资源判断`
- E2 `专业路径建议`
- F1:F2 `学校环境与生活环境`
- G1:H1 `申请要求`
- G2 `申请轮次`
- H2 `申请文书要求`
- I1:I2 `备注信息`

Column widths:

- A: 27
- B: 50
- C: 58
- D: 58
- E: 58
- F: 52
- G: 46
- H: 54
- I: 42

Row heights:

- Row 1: 26
- Row 2: 28
- Content rows: about 196 for dense sample-style rows; increase when needed.

Merge rules:

- For each school block, merge A, C, D, E, F, G, H across all program rows when content is school-level/shared.
- Keep B unmerged.
- I may stay unmerged for program-specific notes or merge when the notes are identical.

## 专业调研 Sheet Style

Headers use two rows:

- A1:A2 `院校信息`
- B1:B2 `专业信息`
- C1:E1 `知识库`
- C2 `专业概述`
- D2 `项目课程设置`
- E2 `核心课程`
- F1:H1 `资源库`
- F2 `专业资源`
- G2 `相关学术资源`
- H2 `其他学术资源`

Column widths:

- A: 27
- B: 52
- C: 58
- D: 58
- E: 58
- F: 56
- G: 68
- H: 62

Row heights:

- Content rows: about 285 for dense sample-style rows; increase when needed.

Merge rules:

- For each school block, merge A, G, H across selected program rows when shared.
- Keep B, C, D, E, F unmerged.
- Shared G/H resource cells must be deduplicated and numbered.

## Red Font Rule

Use red font for:

- `待核实`
- `链接待核实`
- `课程页待核实`
- inaccessible or login-restricted source notes
- admissions or curriculum information whose application year/catalog year is not confirmed

When rich text support is unavailable, it is acceptable to turn the entire cell red if the cell primarily contains unverified content. If only one line is uncertain inside an otherwise verified cell, prefer prefixing that line with `待核实：`.
