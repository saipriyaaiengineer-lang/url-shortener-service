import secrets

class InMemoryStore:
    def __init__(self):
        self.data = {}

    def create(self, url: str) -> str:
        while True:
            code = secrets.token_urlsafe(5)
            if code not in self.data:
                self.data[code] = url
                return code

    def get(self, code: str):
        return self.data.get(code)
