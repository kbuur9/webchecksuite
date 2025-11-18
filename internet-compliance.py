# https://internet.nl/faqs/batch-and-dashboard/
# https://redocly.github.io/redoc/?url=https://batch.internet.nl/api/batch/openapi.yaml#section/Introduction/Dashboard-or-API
import requests

username = "kick"
password = "kick"

url = "https://batch.internet.nl/batch/v2/requests"

response = requests.get(url, auth=(username, password))
print(response.status_code)
print(response.json())