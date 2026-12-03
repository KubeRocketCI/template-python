FROM public.ecr.aws/docker/library/python:3.12-slim AS builder

# Use an internal mirror or `pip install uv` if ghcr.io is blocked
COPY --from=ghcr.io/astral-sh/uv:0.8 /uv /usr/local/bin/uv
ENV UV_PYTHON_DOWNLOADS=never

WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

FROM public.ecr.aws/docker/library/python:3.12-slim

ENV PYTHONUNBUFFERED=1 PATH="/app/.venv/bin:$PATH"

RUN useradd --system --uid 10001 --no-create-home appuser
WORKDIR /app
COPY --from=builder /app/.venv ./.venv
COPY app ./app

USER 10001
EXPOSE 8080
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
