FROM python:3.15-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /backend

COPY . .

ENV PATH="/app/.venv/bin:$PATH"

CMD ["uv", "run", "fastapi", "run", "src/order_processing/main.py", "--host", "0.0.0.0", "--port", "8000", "--reload"]
