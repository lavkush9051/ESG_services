# app/main.py
from fastapi import FastAPI
from app.domains.frameworks import routes as frameworks_routes
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="ESGD No-Code Platform",
    version="1.0.0",
    description="Enterprise ESG Reporting API"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or specify frontend IP: ["http://192.168.1.200:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers (Modules)
app.include_router(frameworks_routes.router, prefix="/api/v1", tags=["Frameworks"])

# TODO: Add IAM and Tasks routers when they are implemented

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "ESGD-API"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "ESGD-API"}