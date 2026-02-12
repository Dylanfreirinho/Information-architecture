import sys
import os
sys.path.append(os.path.abspath(os.path.dirname(__file__)))
from mqtt_connection import MQTT


# a class for managing the connections between clients.
class MQTTManager:
    def __init__(self):
        self.connections = {}
        
    # adding a client with the broker configuration
    def add_connection(self, name, broker_config):
        if name in self.connections:
            raise ValueError(f"Connection '{name}' already exists.")
        conn = MQTT(**broker_config)
        self.connections[name] = conn
        return conn

    # removing a client from the connection
    def remove_connection(self, name):
        if name in self.connections:
            del self.connections[name]

    # sends a message to a topic 
    def publish(self, name, topic, message, qos=0, raw=False):
        if name in self.connections:
            self.connections[name].publish(topic, message, qos=qos, raw=raw)
        else:
            raise ValueError(f"No connection with name '{name}'.")

    # sets a callback to a topic for incoming messages   
    def set_topic_handler(self, name, topic, callback):
        if name in self.connections:
            self.connections[name].setTopicHandler(topic, callback)
            print(f"Handler set for {name} on topic {topic}")
        else:
            raise ValueError(f"No connection with name '{name}'.")
    

    # starts the event loop for all clients
    def start_all(self):
        for conn in self.connections.values():
            conn.start_mqtt()
    
    # stops the event loop for all clients
    def stop_all(self):
        for conn in self.connections.values():
            conn.stop_mqtt()

    
    

    