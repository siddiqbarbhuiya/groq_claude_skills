import os
from pathlib import Path
from dotenv import load_dotenv
from pathlib import Path

# Best-effort client usage for Anthropic/Claude.
# Please install `anthropic` package and set ANTHROPIC_API_KEY in .env or environment.
# You may need to adjust the client call depending on the version of the SDK you have.
try:
    import anthropic
    _HAS_ANTHROPIC = True
except Exception:
    _HAS_ANTHROPIC = False

dotenv_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path)

print(os.getenv("ANTHROPIC_API_KEY")) 

API_KEY = os.getenv("ANTHROPIC_API_KEY")
DEFAULT_MODEL = os.getenv("CLAUDE_MODEL", "claude-haiku-4-5")

def load_skill(skill_name: str) -> str:
    skill_path = Path(__file__).parent / "skills" / skill_name / "SKILL.md"
    if not skill_path.exists():
        raise FileNotFoundError(f"Skill '{skill_name}' not found at {skill_path}")
    return skill_path.read_text(encoding="utf-8")

def call_claude_with_skill(user_input: str, skill_name: str) -> str:
    """
    Loads the skill text and calls Anthropic/Claude with a composed prompt.
    Returns the assistant's text response.
    NOTE: SDK usage may vary by version; adjust the `client` call if needed.
    """
    skill_text = load_skill(skill_name)
    prompt = f"""You are Claude with a Skill loaded. Follow the SKILL instructions strictly.

SKILL:
{skill_text}

USER INPUT:
{user_input}

Output strictly in JSON if the SKILL requests JSON. If the SKILL asks for a specific format, follow it.
"""

    if not _HAS_ANTHROPIC:
        raise RuntimeError("`anthropic` package is not installed. Install it with `pip install anthropic`")

    if not API_KEY:
        raise RuntimeError("ANTHROPIC_API_KEY environment variable not set. Put it in a .env file or export it.")

    client = anthropic.Client(api_key=API_KEY)

    # The exact call below may need minor changes depending on the `anthropic` SDK version.
    # If your SDK uses `client.completions.create(...)` or `client.create(...)` adapt accordingly.
    try:
        response = client.completions.create(
            model=DEFAULT_MODEL,
            prompt=prompt,
            max_tokens_to_sample=1000,
        )
        # response shape differs across SDK versions. Try multiple fallbacks:
        text = None
        if isinstance(response, dict) and "completion" in response:
            text = response["completion"]
        elif hasattr(response, "get") and response.get("completion"):
            text = response.get("completion")
        elif hasattr(response, "completion"):
            text = response.completion
        elif hasattr(response, "text"):
            text = response.text
        else:
            # Last resort: stringify
            text = str(response)
        return text.strip()
    except Exception as e:
        print('error', e)
        raise RuntimeError(f"Error calling Anthropic/Claude: {e}")
