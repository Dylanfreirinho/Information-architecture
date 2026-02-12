import paho.mqtt.client as mqtt
from datetime import datetime
import json

broker = "localhost"
port = 1883
topic_pub = "moduleB/echo"
topic_sub = "moduleA/output"

def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]

def on_message(client, userdata, msg):
    payload = json.loads(msg.payload.decode())
    print(f"received payload: {payload} from {msg.topic}")
    
    res = {
        "id": payload.get("id"),
        "timestamp": payload.get("timestamp"),
        "timestamp_B": get_timestamp()
    }
    print(f"Publishing to {topic_pub}: {res}")
    client.publish(topic_pub, json.dumps(res), qos=1)
    print("_________________________________________________________________")

# MQTT client setup
client = mqtt.Client()
client.on_message = on_message
client.connect(broker, port, 60)
client.subscribe(topic_sub)
try:
    client.loop_forever()
except KeyboardInterrupt:
    print("something happened!")