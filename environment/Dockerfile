# Base image pinned by digest for reproducibility (python:3.13-slim).
FROM python@sha256:bffeb7bd6a85767587059c6ba23e1e9122078e3aa3fa836099171b9bb5a9bb00

# Test runner baked in so verification is fully offline and reproducible.
# (This is the grader, not the solution — nothing here helps the agent cheat.)
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Only the task input is shipped in the agent image. No reference solution.
COPY access.log /app/access.log
