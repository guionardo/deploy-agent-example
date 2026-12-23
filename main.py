import logging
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
    port = int(os.getenv("PORT", "8000"))
    logging.basicConfig(
        filename="service.log",
        format="%(asctime)s %(levelname)s %(message)s",
        level=logging.INFO,
    )
    logging.getLogger(__name__).info("starting FastAPI service on port %d", port)
    uvicorn.run(app, host="127.0.0.1", port=port)
