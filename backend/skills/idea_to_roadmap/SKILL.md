# Idea to Roadmap Skill

Purpose:
Turn a raw product or startup idea into a detailed, actionable roadmap.

Input:
- A short description of the idea provided by the user.

Output (JSON):
{
  "title": "<short title>",
  "summary": "<2-3 sentence summary>",
  "branches": [
    {
      "name": "<branch name>",
      "description": "<what this branch does>",
      "roles": ["role1", "role2"],
      "milestones": [
        {"name": "Milestone 1", "deliverables": ["x","y"], "timeline_weeks": 4}
      ],
      "functional_requirements": ["req A", "req B"],
      "non_functional_requirements": ["NFR 1", "NFR 2"]
    }
  ],
  "timeline_weeks": 24,
  "assumptions": ["assumption1", "assumption2"],
  "risks": ["risk1", "risk2"]
}

Instructions for Claude:
- Always output valid JSON matching the schema above.
- Create 3-5 branches (if appropriate): e.g., Product, Engineering, Data, Growth, Design.
- For each branch include 2-4 roles and 2-4 milestones with approximate timelines in weeks.
- Provide 4-8 functional requirements and 2-4 non-functional requirements for the most important branches.
- Keep summaries concise (max 2 sentences each).
- If the user's idea is missing key details, make reasonable, conservative assumptions and note them in "assumptions".
