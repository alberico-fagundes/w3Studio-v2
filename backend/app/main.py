from fastapi import FastAPI

app = FastAPI()

@app.get("/time")
def horario() -> dict[str,str]:
    return {"hora": "12:00"}

@app.get("/api/health")
def health() -> dict[str,str]:
    return {"status": "ok"}