---
name: mitta-program-research-v1
description: v1.0 of Mitta's two-stage, source-backed academic program research workflow for undergraduate, master's, and PhD programs. Use for school/program discovery, program comparison, application strategy, or deep research into curriculum, faculty, labs, outcomes, and Why School/Why Program evidence.
---

# Mitta Program Research v1.0

## Core Idea

This skill is a staged academic advising workflow for researching programs, not a one-shot table filler.

Stage 1, `program_discovery`, answers: which schools and programs match the user's academic direction, degree level, geography, and application constraints, and which options deserve deeper research?

Stage 2, `program_deep_dive`, answers: for the selected school-program pairs, what detailed curriculum, policy, faculty, lab, research, outcome, and activity evidence supports application strategy and Why School / Why Program writing?

Do not run Stage 2 automatically unless the user asks for a deep dive or provides selected school-program pairs from Stage 1.

## Program Types

Identify the program type first:

- `undergraduate`: bachelor's, BA/BS/BEng, undergraduate major, minor, additional major, double major path
- `master`: MA/MS/MEng/MBA or other professional/academic master's program
- `phd`: PhD or doctoral research program

If the user does not specify degree level, ask only if the ambiguity changes the research scope. Otherwise infer from the request and state the assumption.

## Required References

Read only the references needed for the current task:

- For every task: `references/source-policy.md`
- Before creating a workbook: `references/style-guide-v1.md`
- For Stage 1: `references/workflow-program-discovery.md`, `references/program-selection-rules.md`, `references/output-schema.md`
- For Stage 2: `references/workflow-program-deep-dive.md`, `references/dedupe-policy.md`, `references/output-schema.md`
- For degree-level rules:
  - undergraduate: `references/program-type-undergraduate.md`
  - master's: `references/program-type-master.md`
  - PhD: `references/program-type-phd.md`
- When converting a user's direction into possible program families: `references/major-taxonomy.md`
- When passing Stage 1 results into Stage 2: `references/handoff-schema.md`
- Before final export: `references/research-checklist.md`

Use `scripts/build_styled_workbook.py` when a local `.xlsx` deliverable is needed and the user has not requested a different format.

## Workflow Selection

Choose the stage from the user request:

- If the user asks what schools/programs fit a broad direction, create Stage 1 only.
- If the user asks to compare schools/programs and identify options, create Stage 1 only.
- If the user asks to deepen, expand, continue, or research selected schools/programs, create Stage 2.
- If the user asks for both stages at once, explain that Stage 1 should be produced first, then Stage 2 should use the user's selected school-program pairs. Offer to start with Stage 1.

## Inputs

Use provided inputs first. If information is missing, proceed with explicit assumptions.

Common inputs:

- academic direction, intended field, or target program area
- degree level: undergraduate, master's, PhD, or mixed
- country/region, ranking scope, or preferred schools
- target application cycle, if any
- student profile, if provided
- constraints such as geography, selectivity, funding, visa/STEM/OPT, campus setting, research interests, faculty fit, portfolio, prerequisite background, or curriculum preferences
- desired list size

Stage 2 also needs selected school-program pairs. If the user has not selected them, use Stage 1 to generate candidates first or ask the user to identify the pairs to deepen.

## Research Standards

Every non-obvious factual claim must have a direct source URL. Important cells should include visible source URLs; do not rely only on hidden hyperlinks.

Prefer official school and program sources. Use third-party sources only as discovery aids unless the user explicitly allows them.

Because admissions deadlines, rankings, degree requirements, curriculum, funding, and faculty availability change, verify the latest available source each time. Include the access date, application cycle, or catalog year for time-sensitive data when practical.

Mark missing, conflicting, inaccessible, or uncertain information as `待核实`; do not invent facts.

## Output Defaults

Default output language:

- Chinese headers and advisor-facing notes
- official English names for schools, programs, degrees, departments, courses, faculty, labs, centers, and organizations

Default workbook names:

- Stage 1: `Program Discovery - <方向>-<degree level>.xlsx`
- Stage 2: `Program Deep Dive - <方向>-<degree level>.xlsx`

The workbook visual style follows the user's V1.0 templates. Sheet names remain `学校调研` for Stage 1 and `专业调研` for Stage 2 unless the user requests different names.
