from pydantic import BaseModel, HttpUrl

class ShortenRequest(BaseModel):
    url: HttpUrl  # validates it's a real URL

class ShortenResponse(BaseModel):
    code: str
    short_url: str
