# Handoff Schema

Use this JSON shape to pass Stage 1 school discovery results into Stage 2 program deep dive.

## Stage 1 Handoff

```json
{
  "request": {
    "direction": "Robotics",
    "degree_level": "undergraduate | master | phd",
    "regions": ["California", "Northeast"],
    "school_scope": "US News National Universities Top 100",
    "created_at": "YYYY-MM-DD"
  },
  "candidate_schools": [
    {
      "school_name": "Carnegie Mellon University",
      "location": "Pittsburgh, PA",
      "rank": {
        "value": "TBD",
        "source_url": "https://..."
      },
      "school_level_sources": [],
      "programs": [
        {
          "program_name": "Computer Science, BS",
          "degree_type": "BS | MS | MEng | PhD | other",
          "college_or_department": "School of Computer Science",
          "program_url": "https://...",
          "fit_reason": "Short evidence-backed reason",
          "recommended_for_deep_dive": true,
          "deep_dive_priority": "高"
        }
      ],
      "application": {
        "rounds": [],
        "deadline_source_url": "https://...",
        "writing_requirement_url": "https://..."
      },
      "screening": {
        "difficulty": "冲刺",
        "priority": "高",
        "deep_dive_reason": "Why this school/program set should be researched deeply",
        "unverified_items": []
      }
    }
  ]
}
```

## Selection for Stage 2

When the user selects programs, create:

```json
{
  "selected_pairs": [
    {
      "school_name": "Carnegie Mellon University",
      "program_name": "Computer Science, BS",
      "program_url": "https://..."
    }
  ]
}
```

The Stage 2 workflow should research only these selected pairs unless the user asks to add more.
