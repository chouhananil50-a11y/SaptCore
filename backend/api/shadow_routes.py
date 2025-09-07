from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from backend.shadow_core import ShadowCore

router = APIRouter()
sc = ShadowCore()

class Prompt(BaseModel):
    prompt: str
    task_type: str = "general"
    offline: bool = False

@router.post("/ask")
def ask(p: Prompt):
    if not p.prompt:
        raise HTTPException(status_code=400, detail="prompt required")
    return {"answer": sc.respond(p.prompt, task_type=p.task_type, offline=p.offline)}
