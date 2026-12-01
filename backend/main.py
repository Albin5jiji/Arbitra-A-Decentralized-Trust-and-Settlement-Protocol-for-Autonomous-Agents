from fastapi import FastAPI

app = FastAPI(
    title="Arbitra API",
    description="Trust and Settlement protocol for autonomous agents",
    version="0.1.0"
)

@app.get("/")
def root():
    return {"message": "Welcome to Arbitra API"}

@app.get("/health")
def health():
    return {"status": "healthy"}