from fastapi import FastAPI
from router import router as tarefas
from database import engine, Base
import uvicorn

# Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(tarefas, prefix="/tarefas")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=5000, reload=True)
