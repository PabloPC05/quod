# Precompilar el backend Python con el flake de este checkout (docs/SELF_HOSTED.md).
ARG PYTHON_IMAGE=python:3.13-slim-bookworm@sha256:e7eb637a371cde6969075753238611dfda78dc9eeea4b5790708ebf4f1addee7
FROM ${PYTHON_IMAGE} AS build
RUN python -m venv /opt/venv && /opt/venv/bin/pip install --no-cache-dir --only-binary=:all: \
    httpx==0.28.1 httpcore==1.0.9 certifi==2025.11.12 \
    fastapi==0.141.1 uvicorn==0.51.0 pydantic==2.13.4 xmlschema==4.3.1 pymupdf==1.28.2 \
    annotated-doc==0.0.4 annotated-types==0.7.0 anyio==4.15.1 click==8.5.1 \
    elementpath==5.1.4 h11==0.16.0 idna==3.20 pydantic-core==2.46.4 \
    starlette==1.7.0 typing-inspection==0.4.5 typing-extensions==4.16.0
WORKDIR /opt/quod
COPY clerk.toml ./
COPY _target/python/ _target/python/
# Rechazar artefactos parciales antes de publicar la imagen.
RUN /opt/venv/bin/python - <<'PY'
import tomllib
from pathlib import Path
root = Path("_target/python")
assert (root / "libcatala/catala_runtime.py").is_file()
for target in tomllib.loads(Path("clerk.toml").read_text())["target"]:
    for module in target["modules"]:
        path = root / target["name"] / (module + ".py")
        if not path.is_file():
            raise SystemExit(f"Falta {path}. Ejecuta clerk build.")
PY

FROM ${PYTHON_IMAGE} AS runtime
ENV PATH="/opt/venv/bin:$PATH" PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /opt/quod
COPY --from=build /opt/venv /opt/venv
COPY --from=build /opt/quod ./
COPY src/ src/
COPY docs/COVERAGE.md docs/
COPY scripts/generate_symbol_index.py scripts/
COPY tests/fuzzing/_bridge.py tests/fuzzing/
COPY tests/golden_aeat/ tests/golden_aeat/
COPY engine/ engine/
RUN install -d -m 0700 -o 10001 -g 10001 /data
USER 10001:10001
VOLUME ["/data"]
EXPOSE 8765 8766
HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD ["python", "-c", "import http.client; c=http.client.HTTPConnection('127.0.0.1',8765,timeout=3); c.request('GET','/health'); raise SystemExit(c.getresponse().status != 200)"]
# La fábrica exige QUOD_API_TOKEN. Compose cambia solo la escucha interna del contenedor.
ENTRYPOINT ["python", "-m", "uvicorn", "engine.api.routes_ui:create_self_hosted_app", "--factory", "--no-access-log", "--no-proxy-headers", "--port", "8765"]
CMD ["--host", "127.0.0.1"]
