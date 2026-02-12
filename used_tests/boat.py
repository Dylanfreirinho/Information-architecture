from backend.mqtt_connection import MQTT
from tests.commands import COMMANDS, STATUS
import time
import json

boat_module_client = MQTT('localhost', 1883, '', '')


def topic_handler(client, userdata, msg):

    payload = json.loads(msg.payload.decode())
    print(f"Boat received: {msg.topic} <- {payload}")

    # checks if the command is in the list of commands
    message = payload.get("message", "")
    command = message.get("command")
    value = message.get("value", 0)

    if command in COMMANDS:
        text_status = STATUS.get(command, "ok")
    else:
        print(f"unknown command: {command}")
        text_status = "error"
        
        # create a status message to send to the bridge
    status_msg = {
                "status": text_status,
                "value": value,
        }
    
    boat_module_client.publish('test/boat/status', status_msg, qos=1, retain=False)
    print(f"Boat published:  {status_msg}")

boat_module_client.setTopicHandler('test/bridge/commands', topic_handler)

try:
    boat_module_client.client.loop_start()
    while True:
        time.sleep(0.1)
except KeyboardInterrupt:
    print('closing boat....')    
    boat_module_client.client.disconnect()
    boat_module_client.client.loop_stop()    


# Open AI ChatGPT prompt that I have used: MQTT Client uitleg
# ChatGPT - MQTT Client uitleg. (June 3rd 2025.). ChatGPT. https://chatgpt.com/share/683eeddc-8fc8-8003-9bb9-a3e70ee33cbc