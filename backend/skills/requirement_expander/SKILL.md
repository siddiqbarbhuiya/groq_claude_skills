# Requirement Expander Skill

Purpose:
Take a short requirement or feature statement and expand it into:
- Detailed functional sub-requirements
- Acceptance criteria
- Suggested API endpoints or UI components (if applicable)

Input:
- A short requirement or feature line.

Output (JSON):
{
  "original": "<original requirement>",
  "expanded": [
    {
      "sub_requirement": "<detailed requirement>",
      "acceptance_criteria": ["criteria 1", "criteria 2"],
      "related_endpoints": ["/api/example", "GET /api/..."],
      "ui_components": ["ComponentName - description"]
    }
  ]
}

Instructions for Claude:
- Always return valid JSON.
- Produce 3-6 expanded sub-requirements for any input.
- Each acceptance criteria should be testable (start with "Given", "When", "Then" style OR short bullet points that are verifiable).
- For UI suggestions, give component names and a one-line description.
