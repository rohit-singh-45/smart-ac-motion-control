from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/', methods=['POST'])
def smartthings():
    data = request.get_json()
    print(data)

    if data['headers']['interactionType'] == 'discoveryRequest':
        return jsonify({
            "headers": {"schema": "st-schema", "version": "1.0", "interactionType": "discoveryResponse"},
            "devices": [{
                "externalDeviceId": "carbon_tracker_01",
                "friendlyName": "Smart Carbon Tracker",
                "deviceHandlerType": "c2c-device",
                "manufacturerInfo": {"manufacturerName": "SmartCarbon", "modelName": "SCv1"}
            }]
        })

    elif data['headers']['interactionType'] == 'stateRefreshRequest':
        return jsonify({
            "headers": {"schema": "st-schema", "version": "1.0", "interactionType": "stateRefreshResponse"},
            "deviceState": [{
                "externalDeviceId": "carbon_tracker_01",
                "states": [{"component": "main", "capability": "carbonMonoxideDetector", "attribute": "carbonMonoxide", "value": "clear"}]
            }]
        })

    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run(port=8080)
