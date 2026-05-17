import os
from httpx import Client, Response
from dotenv import load_dotenv

load_dotenv()

class ApiClient(Client):
    def __init__(self):
        super().__init__(base_url=os.getenv('BASE_URL'), timeout=10.0)

    def request(self, method, url, **kwargs) -> Response:
        if os.getenv('USE_LOGS') == 'True':
            print(f"\n➡️  {method} {url}")
        return super().request(method, url, **kwargs)