from fastapi import FastAPI

app = FastAPI(
    title="Deploy Agent Sample Application Example",
)


@app.get("/")
async def root():
    return {"message": "Hello World"}