# Workflow: Program Deep Dive

Use this workflow when the user has selected school-program pairs from a Stage 1 discovery table.

## Goal

Create detailed, source-backed program research for selected programs. The output should support application strategy and writing for Why School, Why Program, SOP, PS, research statement, interview preparation, or advisor fit.

## Required Input

Use one of these:

- selected school-program pairs from the user
- a Stage 1 handoff JSON
- a Stage 1 workbook plus explicit user selection

If none is available, run Program Discovery first or ask the user to select programs.

## Steps

1. Confirm the selected school-program pairs and degree level.
2. Load the matching program-type reference.
3. Reuse Stage 1 identity data where available:
   - school name
   - program names
   - degree type
   - college, school, department, division, or institute
   - direct program URLs
4. For each selected program, research degree-level details:
   - official program page
   - degree requirements, curriculum, handbook, or catalog page
   - focus areas, tracks, concentrations, specializations, research areas, or equivalent structure
   - core courses or required course categories
   - elective flexibility, cross-registration, thesis/capstone/practicum/research options when relevant
   - application prerequisites and material requirements when relevant
5. For each school-direction group, research shared resources once:
   - labs
   - research centers and institutes
   - faculty research areas
   - undergraduate/graduate research programs
   - makerspaces, design studios, capstone, practicum, fieldwork, competitions
   - student organizations, professional clubs, seminars, colloquia, and relevant activities
   - career outcomes, placement, internship/co-op, and employer ecosystem when relevant
6. Deduplicate shared resources using `dedupe-policy.md`.
7. Export the Stage 2 workbook using the `专业调研` schema in `output-schema.md`.

## Depth Boundary

Stage 2 should be granular. If a program page only gives a short overview, continue into the catalog, handbook, department pages, course listings, research pages, faculty pages, and official student organization or career pages.

## Stage 2 Quality Bar

Every resource should be specific enough that a student can use it as application evidence. Avoid generic claims such as "strong research opportunities" without naming the actual lab, center, course, faculty area, organization, outcome, or policy.
