FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/upstream_jevbench

COPY LICENSE README.md prepare_translation_pack.py rebuild_barnbench_cy.py ./
COPY upstream_jevbench/jevbench ./upstream_jevbench/jevbench
COPY upstream_jevbench/datasets/public ./upstream_jevbench/datasets/public
COPY translation_pack ./translation_pack

CMD ["python", "-m", "jevbench.cli", "--help"]
