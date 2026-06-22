import requests
import time

# ---- Replace with your own values ----
TOKEN = "YOUR_TOKEN_HERE"
AC_DEVICE_ID = "YOUR_DEVICE _ID_HERE"     # Your Samsung AC
MOTION_DEVICE_ID = "PUT_YOUR_MOTION_SENSOR_DEVICE_ID_HERE"
# --------------------------------------

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

def get_motion_status():
    url = f"https://api.smartthings.com/v1/devices/{MOTION_DEVICE_ID}/status"
    response = requests.get(url, headers=headers)
    data = response.json()
    motion = data["components"]["main"]["motionSensor"]["motion"]["value"]
    return motion

def control_ac(command):
    url = f"https://api.smartthings.com/v1/devices/{AC_DEVICE_ID}/commands"
    body = {
        "commands": [
            {"component": "main", "capability": "switch", "command": command}
        ]
    }
    response = requests.post(url, headers=headers, json=body)
    print(f"AC command '{command}' sent. Status: {response.status_code}")

# ---- Loop that checks every 10 seconds ----
while True:
    try:
        motion_status = get_motion_status()
        print("Motion:", motion_status)
        
        if motion_status == "active":
            control_ac("on")
        else:
            control_ac("off")

        time.sleep(5)
    except Exception as e:
        print("Error:", e)
        break
