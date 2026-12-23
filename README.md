# deploy-agent-example

Minimal FastAPI application for usage of deploy-agent. This app is used for test on the [deploy-agent](https://github.com/guionardo/deploy-agent)

`GET /` returns:

```json
{"message": "Hello World"}
```

`GET /health` returns:

```
200 with no body
```

The application reads `PORT` and binds to `127.0.0.1`, as expected by the
deploy-agent `python-uv` runtime. The included `deploy-agent.toml` is the
portable application manifest used by the E2E qualification.

FastAPI's OpenTelemetry auto-configuration can be enabled by the deployment
environment with `FASTAPI_OTEL_AUTO_CONFIGURE=true` and
`OTEL_SERVICE_NAME=deploy-agent-example`. The OTLP endpoint is supplied by the
deploy-agent setup, so the application does not contain an endpoint or
credentials.
