import requests
from config.settings import settings

url = f"{settings.API_BASE_URL}/films/{settings.TEST_FILM_ID}"
headers = {"X-API-KEY": settings.API_KEY}

response = requests.get(url, headers=headers)

print("=" * 60)
print(f"URL: {url}")
print(f"Status: {response.status_code}")
print(f"Response JSON:")
import json
print(json.dumps(response.json(), indent=2, ensure_ascii=False)[:1000])
print("=" * 60)