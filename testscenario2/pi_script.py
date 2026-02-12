from backend.MQTT_Manager import MQTTManager
import time

# configuration for three MQTT brokers
# adjust the broker addresses and ports as needed
broker_pi = {
    "broker": "192.168.1.101",
    "port": 1883,
    "username": "",
    "password": ""
}

laptop_broker = {
    "broker": "localhost",
    "port": 1883,
    "username": "",
    "password": ""
}



# initializing the MQTT manager
manager = MQTTManager()

# adding connections for each broker
manager.add_connection("pi_client", broker_pi)
manager.add_connection("laptop_client", laptop_broker)


# defining message forwarding functions
def forward_to_pi(client, userdata, msg):
    payload = msg.payload.decode().strip()
    manager.publish("pi_client", msg.topic, payload, qos=2, raw=True)

def forward_to_laptop(client, userdata, msg):
    payload = msg.payload.decode().strip()
    manager.publish("laptop_client", msg.topic, payload, qos=2, raw=True)



# setting up handlers for message forwarding
manager.set_topic_handler("laptop_client", "moduleA/output", forward_to_pi)
manager.set_topic_handler("pi_client", "moduleB/echo", forward_to_laptop)



# starting all MQTT clients
manager.start_all()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("Test interrupted by user.")     
    manager.stop_all()