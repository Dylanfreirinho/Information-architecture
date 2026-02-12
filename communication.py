from backend.MQTT_Manager import MQTTManager
import time

# configuration for three MQTT brokers
# adjust the broker addresses and ports as needed
# or comment out brokers that are not in use
broker_pi1 = {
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

# you can uncomment and configure a third broker if needed
broker_pi2 = {
    "broker": "192.168.1.102",
    "port": 1883,
    "username": "",
    "password":""
    
}

# initializing the MQTT manager
manager = MQTTManager()

# adding connections for each broker
manager.add_connection("pi_client1", broker_pi1)
manager.add_connection("laptop_client", laptop_broker)

manager.add_connection("pi_client2", broker_pi2)

# defining message forwarding functions
def forward_to_pi1(client, userdata, msg):
    payload = msg.payload.decode().strip()
    manager.publish("pi_client1", msg.topic, payload, qos=0, raw=True)

def forward_to_laptop(client, userdata, msg):
    payload = msg.payload.decode().strip()
    manager.publish("laptop_client", msg.topic, payload, qos=0, raw=True)


def forward_to_pi2(client, userdata, msg):
   payload = msg.payload.decode().strip()
   manager.publish("pi_client2", msg.topic, payload, qos=0, raw=True)



# setting up handlers for message forwarding
manager.set_topic_handler("laptop_client", "moduleA/output", forward_to_pi1)

manager.set_topic_handler("pi_client1", "moduleB/echo", forward_to_pi2)

manager.set_topic_handler("pi_client2", "moduleC/ack", forward_to_laptop)



# starting all MQTT clients
manager.start_all()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("Test interrupted by user.")     
    manager.stop_all()