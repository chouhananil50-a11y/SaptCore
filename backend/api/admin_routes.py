from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel
import os
from backend.brahmos_advanced import BrahMosAdvanced

router = APIRouter()
brah = BrahMosAdvanced()

class Cmd(BaseModel):
    command: str

def check_admin(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="missing auth")
    token = authorization.split()[-1]
    if token != os.getenv("ADMIN_KEY"):
        raise HTTPException(status_code=403, detail="forbidden")
    return True

@router.post("/execute")
def execute(cmd: Cmd, ok: bool = check_admin):
    return brah.execute_admin_command(cmd.command, admin_user=os.getenv("ADMIN_EMAIL"))
@router.get("/status")
def status(ok: bool = check_admin):
    return brah.analyze()
