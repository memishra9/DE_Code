FROM python:3.13.10-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/

WORKDIR /app

ENV PATH="/app/.venv/bin:$PATH"

COPY pyproject.toml uv.lock .python-version ./

RUN pip install pandas pyarrow sqlalchemy click uv psycopg2-binary

COPY pipeline.py pipeline.py

ENTRYPOINT ["python", "pipeline.py"]

