# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
# from backend.claude_utils import call_claude_with_skill
# from dotenv import load_dotenv
# from pathlib import Path
# import os

# dotenv_path = Path(__file__).parent / ".env"
# load_dotenv(dotenv_path)

# print(os.getenv("ANTHROPIC_API_KEY")) 

# app = FastAPI(title="FastAPI + Claude Skills Starter")

# class IdeaRequest(BaseModel):
#     idea: str
#     skill: str

# @app.get("/")
# def root():
#     return {"message": "FastAPI + Claude app is running!"}

# @app.post("/analyze/")
# async def analyze_idea(req: IdeaRequest):
#     try:
#         result = call_claude_with_skill(req.idea, req.skill)
#         return {"result": result}
#     except FileNotFoundError as e:
#         raise HTTPException(status_code=404, detail=str(e))
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))


# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
# from backend.gemini_utils import call_gemini_with_skill
# from dotenv import load_dotenv
# from pathlib import Path
# import os

# # Load .env
# dotenv_path = Path(__file__).parent / ".env"
# load_dotenv(dotenv_path)

# app = FastAPI(title="FastAPI + Gemini Skills Starter")

# class IdeaRequest(BaseModel):
#     idea: str
#     skill: str

# @app.get("/")
# def root():
#     return {"message": "FastAPI + Gemini app is running!"}

# @app.post("/analyze/")
# async def analyze_idea(req: IdeaRequest):
#     try:
#         result = call_gemini_with_skill(req.idea, req.skill)
#         return {"result": result}
#     except FileNotFoundError as e:
#         raise HTTPException(status_code=404, detail=str(e))
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from backend.groq_utils import call_groq_with_skill
from dotenv import load_dotenv
from pathlib import Path
import os

# Load environment variables
dotenv_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path)

print("Groq API Key:", os.getenv("OPENAI_API_KEY"))  # prints None if not set

app = FastAPI(title="FastAPI + Groq Skills Starter")

# Request model
class IdeaRequest(BaseModel):
    idea: str
    skill: str

# Health check endpoint
@app.get("/")
def root():
    return {"message": "FastAPI + Groq app is running!"}

# Analyze endpoint
@app.post("/analyze/")
async def analyze_idea(req: IdeaRequest):
    try:
        # Call Groq AI or mock fallback
        result = call_groq_with_skill(req.idea, req.skill)
        print('result:', result)
        return {"result": result}

    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
