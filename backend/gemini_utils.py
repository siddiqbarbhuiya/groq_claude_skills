import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")

API_KEY = os.getenv("OPENAI_API_KEY")
DEFAULT_MODEL = os.getenv("GEMINI_MODEL", "gpt-4o-mini")

def load_skill(skill_name: str) -> str:
    skill_path = Path(__file__).parent / "skills" / skill_name / "SKILL.md"
    if not skill_path.exists():
        raise FileNotFoundError(f"Skill '{skill_name}' not found at {skill_path}")
    return skill_path.read_text(encoding="utf-8")

def call_gemini_with_skill(user_input: str, skill_name: str) -> str:
    skill_text = load_skill(skill_name)
    prompt = f"""You are a Gemini assistant with a Skill loaded. Follow the SKILL instructions strictly.

SKILL:
{skill_text}

USER INPUT:
{user_input}

Output strictly in JSON if the SKILL requests JSON. If the SKILL asks for a specific format, follow it.
"""

    if not API_KEY:
        # Mock fallback for testing
        return f"[MOCK RESPONSE]\nSkill: {skill_name}\nUser Input: {user_input}"

    try:
        from openai import OpenAI
        client = OpenAI(api_key=API_KEY)

        response = client.chat.completions.create(
            model=DEFAULT_MODEL,
            messages=[
                {"role": "system", "content": f"Skill:\n{skill_text}"},
                {"role": "user", "content": user_input},
            ],
            max_tokens=1000,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        raise RuntimeError(f"Error calling Gemini: {e}")
