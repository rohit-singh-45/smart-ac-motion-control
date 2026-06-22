import requests

TOKEN = "YOUR_TOKEN_HERE"
MOTION_DEVICE_ID = "YOUR_DEVICE_ID_HERE"  # Replace this with your real motion sensor ID

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

url = f"https://api.smartthings.com/v1/devices/{MOTION_DEVICE_ID}/status"
res = requests.get(url, headers=headers)
print(res.json())
