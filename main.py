from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from agent import generate_infrastructure_code
import uvicorn
import os

# Pydantic V2 Model
class InfraRequest(BaseModel):
    prompt: str

app = FastAPI(title="InfraMind API", version="2026.1.0")

# Serve the Frontend (we will create this folder next)
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def read_root():
    return FileResponse('static/index.html')

@app.post("/api/generate")
async def generate_code(request: InfraRequest):
    """
    Endpoint to receive a prompt and return Terraform code.
    """
    print(f"Received Prompt: {request.prompt}")
    
    generated_code = generate_infrastructure_code(request.prompt)
    
    if "# Error" in generated_code:
        raise HTTPException(status_code=500, detail=generated_code)
        
    return {"code": generated_code, "status": "success"}

if __name__ == "__main__":
    print("🚀 InfraMind 2026 Server Starting...")
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)