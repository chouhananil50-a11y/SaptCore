from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api import auth_routes, shadow_routes, admin_routes

app = FastAPI(title="SaptCore")

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

app.include_router(auth_routes.router, prefix="/auth")
app.include_router(shadow_routes.router, prefix="/shadow")
app.include_router(admin_routes.router, prefix="/admin")

@app.get("/api/ping")
def ping():
    return {"status":"ok","name":"SaptCore"}
