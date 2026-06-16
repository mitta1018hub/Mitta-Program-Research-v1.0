# Output Schema

The workflow has two staged workbook outputs. Do not force both sheets into one deliverable unless the user explicitly asks for a combined workbook.

The visual source of truth is `style-guide-v1.md`, based on the user's V1.0 templates.

## Stage 1 Workbook: 学校调研

Purpose: create a school and program candidate pool, then help the user decide which school-program pairs deserve deep research.

Recommended sheet name: `学校调研`

Two-row header structure:

- `院校信息`
- `专业`
- `专业选择分析`
  - `难度分析`
  - `学校资源判断`
  - `专业路径建议`
- `学校环境与生活环境`
- `申请要求`
  - `申请轮次`
  - `申请文书要求`
- `备注信息`

Content fields:

1. `院校信息`
2. `专业`
3. `难度分析`
4. `学校资源判断`
5. `专业路径建议`
6. `学校环境与生活环境`
7. `申请轮次`
8. `申请文书要求`
9. `备注信息`

Field interpretation by degree level:

- Undergraduate: `专业` means undergraduate major/path.
- Master's: `专业` means master's program/track/path.
- PhD: `专业` means doctoral program/research area/advisor-fit path.

Stage 1 screening must live in `备注信息` unless the user requests extra columns:

- `是否建议进入专业调研`
- `深挖优先级`
- `深挖理由`
- `待核实项`

Rendering rules:

- Use one school block with as many relevant program rows as needed.
- Do not split programs horizontally into `专业1/专业2/专业3`; each program/path gets its own row.
- Merge school-level cells vertically across program rows:
  - `院校信息`
  - `难度分析`
  - `学校资源判断`
  - `专业路径建议`
  - `学校环境与生活环境`
  - `申请轮次`
  - `申请文书要求`
- Keep `专业` unmerged.
- `备注信息` may be per-program or merged if identical.
- Do not write `同上`; merge cells instead.

## Stage 2 Workbook: 专业调研

Purpose: deeply research selected school-program pairs from Stage 1 and provide evidence for application strategy, Why School, Why Program, SOP, PS, research statement, or interview preparation.

Recommended sheet name: `专业调研`

Two-row header structure:

- `院校信息`
- `专业信息`
- `知识库`
  - `专业概述`
  - `项目课程设置`
  - `核心课程`
- `资源库`
  - `专业资源`
  - `相关学术资源`
  - `其他学术资源`

Content fields:

1. `院校信息`
2. `专业信息`
3. `专业概述`
4. `项目课程设置`
5. `核心课程`
6. `专业资源`
7. `相关学术资源`
8. `其他学术资源`

Rendering rules:

- Research only selected school-program pairs from Stage 1 or explicit user selection.
- Use one row per selected school-program pair.
- Merge `院校信息`, `相关学术资源`, and `其他学术资源` vertically across selected programs for the same school when shared.
- Keep program-specific columns unmerged:
  - `专业信息`
  - `专业概述`
  - `项目课程设置`
  - `核心课程`
  - `专业资源`
- Put uncertainty, inaccessible sources, and link warnings inside the relevant cell in red text or with red font for the full cell when rich text is unavailable.
- Do not add a separate `待核实项` column unless the user asks for a QA/audit version.

## Intermediate Data Shape

Use structured JSON between research and rendering. Recommended top-level shape:

```json
{
  "request": {},
  "stage": "program_discovery",
  "school_discovery": []
}
```

For Stage 2, use:

```json
{
  "request": {},
  "stage": "program_deep_dive",
  "program_deep_dive": []
}
```

Rows should use the Chinese field names listed above so the workbook builder can render them directly.

See `handoff-schema.md` for the Stage 1 to Stage 2 bridge.
