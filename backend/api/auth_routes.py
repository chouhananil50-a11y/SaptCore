from fastapi import APIRouter
from pydantic import BaseModel
from backend.auth.email_otp import send_otp, verify_otp

router = APIRouter()

class EmailReq(BaseModel):
    email: str

class VerifyReq(BaseModel):
    email: str
    otp: str

@router.post("/send")
def send(req: EmailReq):
    otp = send_otp(req.email)
    return {"status":"sent","otp":otp}

@router.post("/verify")
def verify(r: VerifyReq):
    ok = verify_otp(r.email, r.otp)
    return {"status":"ok" if ok else "failed"}
