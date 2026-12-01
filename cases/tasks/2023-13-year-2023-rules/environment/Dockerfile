FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends poppler-utils qpdf curl nodejs npm procps && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir pypdf cryptography openpyxl
WORKDIR /app
COPY docs /app/docs
RUN mkdir -p /app/output
