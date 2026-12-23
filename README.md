# deploy-agent-example

Minimal FastAPI application for usage of deploy-agent.

`GET /` returns:

```json
{"message": "Hello World"}
```

The application reads `PORT` and binds to `127.0.0.1`, as expected by the
deploy-agent `python-uv` runtime. The included `deploy-agent.toml` is the
portable application manifest used by the E2E qualification.
