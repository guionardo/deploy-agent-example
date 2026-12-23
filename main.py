import os

from fastapi import FastAPI
import uvicorn

app = FastAPI(
    title="Deploy Agent Sample Application Example",
)


@app.get("/")
async def root():
    return {"message": "Hello World"}


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=int(os.getenv("PORT", "8000")))
