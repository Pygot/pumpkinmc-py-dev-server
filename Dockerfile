FROM python:3.13-slim
LABEL authors="Pygot"

WORKDIR /app

COPY entrypoint.sh .
COPY main.py .
COPY .config .
COPY pumpkin.toml .
COPY pumpkin-X64-Linux .
COPY scripts/ ./scripts
COPY plugins/*.wasm ./plugins

RUN pip install pumpkin-api-py
RUN chmod +x entrypoint.sh

ENTRYPOINT ["/app/entrypoint.sh"]
CMD ["sleep", "infinity"]