import paho.mqtt.client as mqtt
from datetime import datetime
import json

# initializing broker and topic configuration
broker_b = "192.168.1.101"
port_b = 1883
topic_pub = "moduleB/echo"
topic_sub = "moduleA/output"
qos = 2

# function to get the current timestamp with the required format
def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]

# MQTT message handler
def on_message(client, userdata, msg):
    payload = msg.payload.decode()
    try:
        msg_id, ts = payload.split("|")
    except ValueError:
        print("Invalid payload", payload)
        return 

    message = f"{msg_id} | {get_timestamp()}"   
    print(f"received payload: {payload} | echo: {message}")
    client.publish(topic_pub, message, qos)

# MQTT client setup
client = mqtt.Client()
client.on_message = on_message
client.connect(broker_b, port_b, 60)
client.subscribe(topic_sub, qos)



try:
    client.loop_forever()
except KeyboardInterrupt:
    print("something happened!")