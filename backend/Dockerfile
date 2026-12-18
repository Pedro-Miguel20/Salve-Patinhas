FROM ghcr.io/astral-sh/uv:0.13.13-trixie-slim AS base

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_PREFERENCE=only-managed \
    UV_PYTHON_INSTALL_DIR=/python

RUN apt-get update \
  && apt-get install -y --no-install-recommends build-essential \
  && apt-get clean \
  && rm -rf /var/lib/apt/lists/*

WORKDIR /backend

################################################################################

FROM base AS build-dev

ENV UV_NO_DEV=0

RUN --mount=type=cache,target=/root/.cache/uv \
  --mount=type=bind,source=uv.lock,target=uv.lock \
  --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
  uv sync --locked --no-install-project

COPY . /backend

RUN --mount=type=cache,target=/root/.cache/uv \
  uv sync --locked

################################################################################

FROM base AS build-prod

ENV UV_NO_DEV=1

RUN --mount=type=cache,target=/root/.cache/uv \
  --mount=type=bind,source=uv.lock,target=uv.lock \
  --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
  uv sync --locked --no-install-project

COPY . /backend

RUN --mount=type=cache,target=/root/.cache/uv \
  uv sync --locked

################################################################################

FROM debian:trixie-slim AS development

ENV PYTHONUNBUFFERED=1 \
    PATH="/backend/.venv/bin:${PATH}"

RUN apt-get update \
  && apt-get install -y --no-install-recommends build-essential \
  && apt-get clean \
  && rm -rf /var/lib/apt/lists/*

RUN groupadd --gid 1000 userapi \
  && useradd --uid 1000 --gid userapi --shell /bin/bash --create-home python

COPY --from=build-dev --chown=python:userapi /python /python
COPY --from=build-dev --chown=python:userapi /backend /backend

USER python
WORKDIR /backend

CMD ["uvicorn", "--host", "0.0.0.0", "--port", "8000", "--reload", "app.main:app"]

################################################################################

FROM debian:trixie-slim AS production

ENV PYTHONUNBUFFERED=1 \
    PATH="/backend/.venv/bin:${PATH}"

RUN groupadd --gid 1000 userapi \
  && useradd --uid 1000 --gid userapi --shell /bin/bash --create-home python

COPY --from=build-prod --chown=python:userapi /python /python
COPY --from=build-prod --chown=python:userapi /backend /backend

USER python
WORKDIR /backend

CMD ["uvicorn", "--host", "0.0.0.0", "--port", "8000", "app.main:app"]