# Basis-Image: schlankes Python 3.12 ohne unnötige System-Pakete
FROM python:3.12-slim

# uv direkt aus dem offiziellen Image kopieren – kein pip install nötig
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Arbeitsverzeichnis im Container
WORKDIR /app

# Abhängigkeiten zuerst kopieren – Docker cached diesen Layer solange sich
# pyproject.toml und uv.lock nicht ändern (schnellere Rebuilds)
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

# Restlichen Code kopieren
COPY . .

# Port auf dem der Container lauscht
EXPOSE 8000

# App starten – 0.0.0.0 damit der Port aus dem Container erreichbar ist
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
