import logging
import os

import uvicorn
from fastapi import FastAPI, HTTPException
from opentelemetry import trace

tracer = trace.get_tracer(__name__)

app = FastAPI(
    title="Deploy Agent Sample Application Example",
)

get_counter = 0 # This is a global variable to keep track of the number of GET requests made to the root endpoint.


@app.get("/")
async def root():
    global get_counter
    get_counter += 1
    with tracer.start_as_current_span("counter.increment") as span:
        span.set_attribute("counter.value", get_counter)

        # Nested child span for a specific sub-operation
        with tracer.start_as_current_span("Some.nested.operation") as child_span:
            # Inventory check logic...
            child_span.add_event("inventory.verified")

        return {"message": "Hello World"}


@app.get("/health")
async def health(status_code=200):
    return


@app.get("/error")
async def error():
    raise HTTPException(status_code=500, detail="Internal Server Error")


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    logging.basicConfig(
        filename="service.log",
        format="%(asctime)s %(levelname)s %(message)s",
        level=logging.INFO,
    )
    logging.getLogger(__name__).info("starting FastAPI service on port %d", port)
    uvicorn.run(app, host="127.0.0.1", port=port)
