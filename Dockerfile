ARG UV_VERSION=0.13.12
ARG RUNTIME_IMAGE=debian:trixie-slim

FROM ghcr.io/astral-sh/uv:${UV_VERSION}-debian AS builder

# https://docs.astral.sh/uv/reference/environment/
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_PREFERENCE=only-managed \
    UV_NO_DEV=1 UV_NO_EDITABLE=1 UV_FROZEN=1

# Configure the Python install directory for use when copying between stages
ENV UV_PYTHON_INSTALL_DIR=/python

WORKDIR /app
# Install dependencies first for better caching
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --no-install-project

# Copy the rest of the app in
COPY . /app
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync

FROM ${RUNTIME_IMAGE} AS runtime

# Grab python and the app from the builder
COPY --from=builder --chown=65532:65532 /python /python
COPY --from=builder --chown=65532:65532 /app /app

WORKDIR /app

# non-root user
USER 65532:65532

# default settings
ENV NAME="world"

# activate venv
ENV PATH="/app/.venv/bin:$PATH"

ENTRYPOINT ["python", "src/main.py"]
