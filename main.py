from typing import Literal
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from ascii_engine import generate_ascii

# I initialize the FastAPI app with metadata that automatically populates /docs.
app = FastAPI(
    title="ASCII Art Generator API",
    description="A REST API and web interface for rendering ASCII banner art.",
    version="1.0.0",
)


# I define a Pydantic input model so FastAPI validates incoming JSON automatically
# before my endpoint function ever runs.
class AsciiRequest(BaseModel):
    # I enforce min_length=1 and max_length=100 to prevent empty requests or huge payloads
    # from consuming server memory.
    text: str = Field(..., min_length=1, max_length=100, examples=["Hello"])

    # I use Literal to whitelist only the three banner files I actually support.
    # Anything else is automatically rejected with HTTP 422 Unprocessable Entity.
    banner: Literal["standard", "shadow", "thinkertoy"] = "standard"


# I define a response model to guarantee a strict, predictable JSON contract
# for any frontend or external client consuming this API.
class AsciiResponse(BaseModel):
    banner: str
    art: str


# I serve the static HTML frontend at the root URL so users can interact with the app
# in a browser without needing to know how to use curl or /docs.
@app.get("/", include_in_schema=False)
def serve_frontend():
    return FileResponse("static/index.html")


# I use POST instead of GET because the client is sending a JSON payload in the
# request body to generate a new ASCII representation.
@app.post("/ascii-art", response_model=AsciiResponse)
def create_ascii_art(payload: AsciiRequest):
    try:
        rendered_art = generate_ascii(text=payload.text, banner=payload.banner)
        return AsciiResponse(banner=payload.banner, art=rendered_art)
    except FileNotFoundError:
        # If a banner file is accidentally deleted from the server, I catch the crash
        # and return a clean HTTP 500 error instead of exposing an internal traceback.
        raise HTTPException(
            status_code=500,
            detail=f"Banner template '{payload.banner}' is missing on the server.",
        )