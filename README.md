# Mitta Program Research v1.0

中文 | [English](#english)

## 中文

**Mitta Program Research v1.0** 是一个用于 Codex 的学术项目调研 Skill，适用于本科、硕士和博士项目调研。

它的核心目标是帮助用户从一个模糊的学术方向出发，先建立学校/项目候选池，再对筛选后的项目进行细颗粒度深挖，并生成结构化、可验证、适合顾问工作流使用的 Excel 表格。

## 适用场景

- 本科选校与专业方向调研
- 硕士项目筛选与对比
- 博士项目、导师、实验室和研究方向初筛
- 跨学科方向的项目路径探索
- Why School / Why Program / SOP / Research Statement 前期素材整理
- 留学顾问、教育咨询、申请规划中的项目调研工作

## 核心工作流

这个 Skill 采用两阶段流程。

### Stage 1: Program Discovery / 学校调研

第一阶段用于建立候选池，回答：

- 哪些学校有相关项目？
- 每个学校有哪些可选专业、项目或研究路径？
- 哪些项目适合学生背景？
- 哪些项目值得进入第二阶段深挖？

输出为 Excel 中的 `学校调研` Sheet。

### Stage 2: Program Deep Dive / 专业调研

第二阶段基于第一阶段筛选出的学校-项目组合进行深挖，回答：

- 项目具体学什么？
- 课程结构、track、concentration、specialization 是什么？
- 申请要求、先修课、文书材料是什么？
- 有哪些 faculty、lab、research center、student organization、career resources？
- 哪些信息可以作为 Why School / Why Program 的证据？

输出为 Excel 中的 `专业调研` Sheet。

## 支持的项目类型

- Undergraduate: BA / BS / BEng / major / minor / additional major / double major path
- Master: MA / MS / MEng / MBA / professional master / academic master
- PhD: doctoral program / research area / faculty fit / lab fit / funding fit

## 输出特点

- 使用结构化 Excel 表格
- 保留学校调研和专业调研的前后顺序
- 所有重要事实都要求有官方来源链接
- 项目链接、课程链接、申请链接必须尽量直达对应页面
- 不确定或待核查内容使用红色字体标记
- 重复资源会合并或去重，避免表格冗余
- 表格样式基于 Mitta 的 V1.0 咨询工作流模板

## 使用示例

```text
用 mitta-program-research-v1，帮我调研美国加州的大学。我本科是艺术史专业，想了解研究生可以继续修哪些专业。请先做第一阶段学校调研，生成 Excel 表格。
```

```text
继续用 mitta-program-research-v1，调研表格里 Berkeley 和 UCLA 的两个项目，在这个 Excel 里生成 Sheet2。
```

```text
用 mitta-program-research-v1，帮我调研美国东北部机器人方向的硕士项目，先做第一阶段学校调研。
```

## 操作关键词

- `用 mitta-program-research-v1`
- `先做第一阶段学校调研`
- `继续深挖表格里的这些项目`
- `生成专业调研 Sheet`
- `只看本科 / 硕士 / 博士项目`
- `限制地区：加州 / 东北部 / 英国 / 新加坡`
- `学生背景是……，可以申请哪些方向`
- `把结果生成 Excel 表格`

## 文件结构

```text
mitta-program-research-v1/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── assets/
│   ├── school-research-template-v1.xlsx
│   └── program-research-template-v1.xlsx
├── references/
│   ├── workflow-program-discovery.md
│   ├── workflow-program-deep-dive.md
│   ├── program-type-undergraduate.md
│   ├── program-type-master.md
│   ├── program-type-phd.md
│   ├── output-schema.md
│   ├── source-policy.md
│   ├── dedupe-policy.md
│   ├── research-checklist.md
│   └── style-guide-v1.md
└── scripts/
    └── build_styled_workbook.py
```

## 安装

将整个文件夹放入 Codex 的 skills 目录：

```text
~/.codex/skills/mitta-program-research-v1
```

安装后重启 Codex，新会话中即可使用。

## 注意事项

- 该 Skill 依赖联网调研，因此结果质量取决于学校官网、项目页面和申请页面的可访问性。
- 对于招生截止日期、课程要求、funding、faculty availability 等会变化的信息，使用前应重新核查。
- 如果官网页面无法访问或信息不完整，Skill 会将相关内容标记为 `待核实`。

---

## English

**Mitta Program Research v1.0** is a Codex skill for source-backed academic program research across undergraduate, master's, and PhD programs.

It helps users move from a broad academic interest to a structured school/program shortlist, then conduct deeper research on selected programs. The final output is an Excel workbook designed for advising, program comparison, and application planning.

## Use Cases

- Undergraduate school and major research
- Master's program discovery and comparison
- PhD program, faculty, lab, and research-area screening
- Interdisciplinary academic pathway exploration
- Early evidence collection for Why School, Why Program, SOP, PS, and research statements
- Program research workflows for education consultants and admissions advisors

## Core Workflow

This skill follows a two-stage workflow.

### Stage 1: Program Discovery

Stage 1 builds a candidate pool and answers:

- Which schools offer relevant programs?
- What program, major, or research paths are available?
- Which options fit the student's background and goals?
- Which school-program pairs should be researched more deeply?

The output is the `学校调研` sheet in Excel.

### Stage 2: Program Deep Dive

Stage 2 researches selected school-program pairs in greater detail and answers:

- What does the program actually cover?
- What are the curriculum structure, tracks, concentrations, or specializations?
- What are the application requirements and prerequisites?
- What faculty, labs, research centers, student organizations, career resources, or funding resources are available?
- What evidence can support Why School / Why Program writing?

The output is the `专业调研` sheet in Excel.

## Supported Program Types

- Undergraduate: BA / BS / BEng / major / minor / additional major / double major path
- Master: MA / MS / MEng / MBA / professional master / academic master
- PhD: doctoral program / research area / faculty fit / lab fit / funding fit

## Output Features

- Structured Excel workbooks
- Two-stage research logic: discovery first, deep dive second
- Official source links for important factual claims
- Direct links to program, curriculum, application, faculty, lab, and resource pages whenever possible
- Red text for uncertain or unverified information
- Deduplicated and merged repeated resources
- Workbook styling based on Mitta's V1.0 advising templates

## Example Prompts

```text
Use mitta-program-research-v1 to research graduate program options in California for a student with an undergraduate background in Art History. Please start with Stage 1 Program Discovery and generate an Excel workbook.
```

```text
Continue with mitta-program-research-v1 and deep dive into the Berkeley and UCLA programs from the current spreadsheet. Add Sheet 2 to the same Excel file.
```

```text
Use mitta-program-research-v1 to research master's programs in robotics in the U.S. Northeast. Start with Stage 1 Program Discovery.
```

## Useful Keywords

- `use mitta-program-research-v1`
- `start with Stage 1 Program Discovery`
- `deep dive into these selected programs`
- `generate the Program Deep Dive sheet`
- `undergraduate / master's / PhD only`
- `limit the region to California / Northeast U.S. / UK / Singapore`
- `the student background is ...`
- `generate an Excel workbook`

## Installation

Place the folder under your Codex skills directory:

```text
~/.codex/skills/mitta-program-research-v1
```

Restart Codex after installation.

## Notes

- This skill depends on live web research, so output quality depends on the accessibility and accuracy of official school and program pages.
- Time-sensitive information such as application deadlines, curriculum requirements, funding, and faculty availability should be rechecked before use.
- If a source is inaccessible or incomplete, the skill marks the relevant information as `待核实`.
