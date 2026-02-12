from backend.MQTT_Manager import MQTTManager
import time



# config voor de brug
bridge_config = {
    "broker": "localhost",
    "port": 1883,
    "username": "",
    "password": ""
}

# config voor een boot
boat_config = {
    "broker": "localhost",
    "port": 1883,
    "username": "",
    "password": ""
}

manager = MQTTManager()

manager.add_connection("bridge_client", bridge_config)
manager.add_connection("boat_client", boat_config)

def command_received(client, userdata, msg):
    print(f"Boot: receives: {msg.payload.decode()}")

def status_received(client, userdata, msg):
    print(f"Brug receives: {msg.payload.decode()}")

manager.set_topic_handler("bridge_client", "test/boat/status", status_received)
manager.set_topic_handler("boat_client", "test/bridge/command", command_received)

manager.start_all()
time.sleep(1)
manager.publish("bridge_client", "test/bridge/command", "start motor")
time.sleep(4)
manager.publish("boat_client", "test/boat/status", "motor is on")

manager.stop_all()