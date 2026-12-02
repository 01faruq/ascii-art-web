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
├── static/
│   └── index.html       # Minimal frontend UI
└── banner/              # 8-line ASCII font templates
    ├── standard.txt
    ├── shadow.txt
    └── thinkertoy.txt