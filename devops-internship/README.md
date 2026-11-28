# DevOps Internship Project

A tiny Flask app used to practise the core DevOps workflow: Git branching, Docker, CI/CD with GitHub Actions, and a multi-service Docker Compose stack.

## The app

| Endpoint | Description |
|----------|-------------|
| `GET /` | App info |
| `GET /health` | Health check, returns `{"status": "ok"}` |
| `GET /visits` | Visit counter. Uses Postgres when `DATABASE_URL` is set, otherwise memory |

## Run locally (no Docker)

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt pytest
pytest -v
python app.py
curl localhost:5000/health
```

## Week 2: Docker

```bash
docker build -t devops-internship .
docker run --rm -p 5000:5000 devops-internship
curl localhost:5000/health        # {"status":"ok"}
docker images devops-internship   # check image size
```

Image notes: `python:3.12-slim` base, dependencies installed before code for layer caching, `.dockerignore` keeps the build context small, app runs as a non-root user under gunicorn.

## Week 3: CI/CD

`.github/workflows/ci.yml` runs on every push and pull request:

1. **test**: installs dependencies and runs `pytest`
2. **build** (only if tests pass): builds the Docker image and smoke-tests `/health` inside the container

## Week 4: Docker Compose

Three services on a shared network (`appnet`):

- `db`: Postgres 16 with a healthcheck
- `web`: this Flask app, starts only once the database is healthy (`depends_on` + `service_healthy`)
- `proxy`: nginx reverse proxy exposed on port 8080

```bash
docker compose up --build -d
docker compose ps
curl localhost:8080/health
curl localhost:8080/visits   # run several times, the counter goes up and is stored in Postgres
docker compose down          # add -v to also delete the database volume
```

## Repo layout

```
app.py                  Flask app
test_app.py             pytest tests
requirements.txt
Dockerfile
.dockerignore
docker-compose.yml
nginx.conf
.github/workflows/ci.yml
docs/                   write-ups and LinkedIn post drafts
scripts/                Week 1 git practice helper
```
