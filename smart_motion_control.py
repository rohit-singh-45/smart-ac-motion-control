import cv2
import time
import requests

TOKEN = "YOUR_TOKEN_HERE"
DEVICE_ID = "YOUR_DEVICE_ID_HERE"

BASE_URL = f"https://api.smartthings.com/v1/devices/{DEVICE_ID}/commands"

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

def ac_command(state):
    data = {
        "commands": [{
            "component": "main",
            "capability": "switch",
            "command": state
        }]
    }

    response = requests.post(BASE_URL, headers=HEADERS, json=data)

    if response.status_code in [200, 202]:
        print(f"AC {state.upper()}")
    else:
        print(f"Failed: {response.status_code}")

camera = cv2.VideoCapture(0)
time.sleep(2)

first_frame = None
last_motion_time = time.time()
AC_ON = False

while True:
    ret, frame = camera.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (21, 21), 0)

    if first_frame is None:
        first_frame = gray
        continue

    delta = cv2.absdiff(first_frame, gray)
    thresh = cv2.threshold(delta, 25, 255, cv2.THRESH_BINARY)[1]
    thresh = cv2.dilate(thresh, None, iterations=2)

    motion = cv2.countNonZero(thresh)

    if motion > 15000:
        last_motion_time = time.time()

        if not AC_ON:
            ac_command("on")
            AC_ON = True

    elif AC_ON and time.time() - last_motion_time > 3:
        ac_command("off")
        AC_ON = False

    cv2.imshow("Motion Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()