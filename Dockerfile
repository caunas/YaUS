FROM python:3.13-slim

WORKDIR /app

# Install Poetry
RUN pip install --no-cache-dir poetry

# Copy dependency files
COPY pyproject.toml poetry.lock ./

# Configure Poetry to install packages into the container environment
RUN poetry config virtualenvs.create false \
    && poetry install --no-interaction --no-ansi --no-root

# Copy application
COPY . .

EXPOSE 5000

CMD ["poetry", "run", "flask", "--app", "main.py", "run", "--host=0.0.0.0", "--port=5000"]