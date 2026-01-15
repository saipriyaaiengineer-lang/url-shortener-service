from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse

from app.models import ShortenRequest, ShortenResponse
from app.storage import InMemoryStore

app = FastAPI(title="URL Shortener Service")
store = InMemoryStore()

@app.get("/health")
def health():
    return {"status": "running"}

@app.post("/shorten", response_model=ShortenResponse)
def shorten(req: ShortenRequest, request: Request):
    # 1) create short code
    code = store.create(str(req.url))
    # 2) build full short URL like http://127.0.0.1:8001/u/abc123
    base = str(request.base_url).rstrip("/")
    return {"code": code, "short_url": f"{base}/u/{code}"}

@app.get("/u/{code}")
def redirect(code: str):
    url = store.get(code)
    if not url:
        raise HTTPException(status_code=404, detail="Code not found")
    return RedirectResponse(url=url)
