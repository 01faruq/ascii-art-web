# ASCII Art Web (FastAPI)

A lightweight REST API and web interface that converts plain text into multi-line ASCII banner art (`standard`, `shadow`, and `thinkertoy`).

Originally built as a CLI tool in Go, this project re-architects the core banner-rendering algorithm into a modular Python service powered by **FastAPI**, **Pydantic**, and **uv**.

## Architecture & Design Decisions

* **Separation of Concerns:** The ASCII rendering logic (`ascii_engine.py`) is decoupled from the HTTP routing layer (`main.py`), keeping business logic testable and framework-independent.
* **Schema-First Validation:** Uses Pydantic `BaseModel` with `Literal` type constraints and `Field` length limits to validate incoming JSON before execution—automatically returning `422 Unprocessable Entity` on invalid banner names or empty strings.
* **RESTful Semantics:** Uses `POST /ascii-art` for JSON payload submission and `GET /` to serve a zero-dependency vanilla HTML/JS client via `FileResponse`.
* **Reproducible Environment:** Managed with `uv` (`pyproject.toml` and `uv.lock`) for deterministic dependency resolution.

## Project Structure

```text
ascii-art-web/
├── pyproject.toml       # Project dependencies (managed by uv)
├── uv.lock              # Locked dependency versions
├── main.py              # FastAPI routes & Pydantic schemas
├── ascii_engine.py      # Core ASCII banner parser and renderer
└── static/
    ├── index.html       # Minimal frontend UI
    └── banner/          # 8-line ASCII font templates
        ├── standard.txt
        ├── shadow.txt
        └── thinkertoy.txt
```

## Getting Started

### Prerequisites

* **Python 3.12+** (`requires-python = ">=3.12"`)
* **[uv](https://docs.astral.sh/uv/)** for dependency and environment management

### Installation & Running Locally

Run these commands from the project root (the app resolves `static/` paths relative to the working directory):

```bash
# Clone the repository (if you haven't already)
git clone https://github.com/01faruq/ascii-art-web.git
cd ascii-art-web

# Install dependencies into a local virtual environment
uv sync

# Start the development server
uv run uvicorn main:app --reload
```

Once running, the service is available at:

* **Web UI:** [http://127.0.0.1:8000](http://127.0.0.1:8000)
* **Interactive API Docs (Swagger UI):** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### API Example

Send a `POST` request to `/ascii-art` with `text` (1–100 characters; use `\\n` in JSON for multiple lines) and `banner` (`"standard"`, `"shadow"`, or `"thinkertoy"`):

```bash
curl -X POST http://127.0.0.1:8000/ascii-art \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello", "banner": "standard"}'
```
