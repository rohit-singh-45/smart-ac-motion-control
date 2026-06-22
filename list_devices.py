import requests

TOKEN = "YOUR_TOKEN_HERE"

headers = {
    "Authorization": f"Bearer {TOKEN}"
}

response = requests.get(
    "https://api.smartthings.com/v1/devices",
    headers=headers
)

print(response.status_code)
print(response.text)