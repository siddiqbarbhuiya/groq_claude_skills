# FastAPI + Claude Skills Starter

## What this contains
- A FastAPI backend with a POST `/analyze/` endpoint that loads a SKILL and sends a composed prompt to the Anthropic/Claude API.
- Two sample skills under `backend/skills/`:
  - `idea_to_roadmap`
  - `requirement_expander`
- `.env.example` showing where to put your Anthropic API key.

## Quick start (Windows / Git Bash)
1. Create & activate venv:
   ```bash
   python -m venv venv
   source venv/Scripts/activate    # Git Bash
   # or venv\\Scripts\\activate    # CMD
   # or venv\\Scripts\\Activate.ps1 # PowerShell
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Copy .env:
   ```bash
   cp backend/.env.example backend/.env
   # then edit backend/.env and add your ANTHROPIC_API_KEY
   ```

4. Run the app (from project root):
   ```bash
   uvicorn backend.main:app --reload
   # or python -m uvicorn backend.main:app --reload
   ```

5. Test the `/analyze/` endpoint with curl:
   ```bash
   curl -X POST "http://127.0.0.1:8000/analyze/" -H "Content-Type: application/json" -d '{"idea":"AI-driven personal fitness app","skill":"idea_to_roadmap"}'
   ```

## Notes
- The `claude_utils` code uses the `anthropic` package. If your installed SDK exposes a different API surface (e.g., `client.completions.create` vs `client.create`), adjust the call in `claude_utils.py`.
- Always keep your API key secure. Do not commit real keys to source control.

