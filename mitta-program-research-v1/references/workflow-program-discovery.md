# Workflow: Program Discovery

Use this workflow when the user wants to identify schools and possible programs for an academic direction.

## Goal

Create a source-backed candidate list that lets the user screen school-program options before paying the research cost of a full deep dive.

## Steps

1. Identify the degree level: undergraduate, master's, PhD, or mixed.
2. Load the matching program-type reference:
   - `program-type-undergraduate.md`
   - `program-type-master.md`
   - `program-type-phd.md`
3. Parse the user's direction into program families using `major-taxonomy.md` when relevant.
4. Determine the school/program scope:
   - preferred schools/programs only, if the user gave a list
   - otherwise use the user's geography, ranking scope, degree level, and field constraints
5. Build a balanced candidate set using `program-selection-rules.md`.
6. For each school, identify relevant programs or academic paths.
7. For each program/path, capture:
   - official program name
   - degree type
   - owning college, school, department, division, or institute
   - direct program URL
   - short fit reason for the user's direction
8. Capture school/program-level screening data:
   - ranking or reputation source if used
   - geography and campus context
   - likely difficulty tier
   - program-fit judgment
   - application rounds/deadlines or priority deadlines
   - application material requirements
9. Assign and write inside `备注信息`:
   - `是否建议进入专业调研`
   - `深挖优先级`
   - `深挖理由`
   - `待核实项`
10. Export the Stage 1 workbook and, when possible, a handoff JSON following `handoff-schema.md`.

## Depth Boundary

Do not exhaustively collect curriculum, faculty, labs, clubs, and outcomes in Stage 1. Mention only the strongest signals needed to justify screening and deep-dive priority.

## Stage 1 Quality Bar

The workbook should let the user choose schools and programs for Stage 2 without needing to reopen every source themselves.
