// server.js
import express from "express";
const app = express();
app.use(express.json());

app.post("/", (req, res) => {
  const { headers, body } = req;
  console.log("Received from SmartThings:", body);

  // Handle discovery
  if (body.headers.interactionType === "discoveryRequest") {
    res.json({
      headers: {
        schema: "st-schema",
        version: "1.0",
        interactionType: "discoveryResponse"
      },
      devices: [
        {
          externalDeviceId: "carbon_tracker_001",
          friendlyName: "Smart Carbon Tracker",
          deviceHandlerType: "c2c-switch",
          manufacturerInfo: {
            manufacturerName: "SmartCarbon",
            modelName: "SCT-01",
            hwVersion: "1.0",
            swVersion: "1.0"
          }
        }
      ]
    });
  }

  // Handle other interaction types
  else {
    res.json({
      headers: {
        schema: "st-schema",
        version: "1.0",
        interactionType: "stateRefreshResponse"
      },
      devices: []
    });
  }
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log(`Listening on port ${PORT}`));
