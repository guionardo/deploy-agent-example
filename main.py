import os

import uvicorn
from fastapi import FastAPI

app = FastAPI(
    title="Deploy Agent Sample Application Example",
)


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/health")
async def health(status_code=200):
    return


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=int(os.getenv("PORT", "8000")))
