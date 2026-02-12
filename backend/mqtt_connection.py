import paho.mqtt.client as mqtt
from datetime import datetime
import json
import time


class MQTT:
    def __init__(self, broker, port, username, password):
        self.BROKER = broker
        self.PORT = int(port)
        self.USERNAME = username
        self.PASSWORD = password
 
        # empty list, will be filled by setTopicHandler
        self.TOPIC_HANDLERS = {}
 
        print(f"\nTrying to Connect to Following broker -> \n\t Brokername:{self.BROKER} - Port:{self.PORT} - Username:{self.USERNAME} - Password:{self.PASSWORD}")

        # create a client instance with the MQTT API version
        self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
 
        self.client.username_pw_set(self.USERNAME, self.PASSWORD)
 
        self.client.on_connect = self.on_connect
 
        # set the message callback function to handle incoming messages
        self.client.on_message = self.on_message
 
        self.client.connect(self.BROKER, self.PORT, 60)
        print(self.BROKER, self.PORT, self.USERNAME, self.PASSWORD)
        
    # punlishes a message to a topic with a timestamp in json format
    def publish(self, topic, msg, qos = 0, retain = True, raw=False):
        #
        if raw:
            payload = msg
        else:
            payload =  json.dumps({
                "message": msg,
                "timestamp": time.time()
            })
        result = self.client.publish(topic, payload, qos, retain)
        if result[0] != 0:
            print(f"Failed to send message to topic {topic}")
   
   # sets a handler for a specific topic
   # ChatGPT - KeyError troubleshooting. (October 6th, 2025). ChatGPT. https://chatgpt.com/share/68e3b3b6-bcb8-8003-b329-15e57a75070e
    def setTopicHandler(self, topic, callback):
        # put the handler function in the handler dictionary
        if topic not in self.TOPIC_HANDLERS:
            self.TOPIC_HANDLERS[topic] = []
        self.TOPIC_HANDLERS[topic].append(callback)
        # subscribe to the topic to start listening
        self.client.subscribe(topic)

    # MQTT message callback from the topic this client is subscribed to
    # ChatGPT - KeyError troubleshooting. (October 6th, 2025). ChatGPT. https://chatgpt.com/share/68e3b3b6-bcb8-8003-b329-15e57a75070e
    def on_message(self, client, userdata, msg):
        handlers = self.TOPIC_HANDLERS.get(msg.topic)
        if handlers:
            for handler in handlers:
                handler(client, userdata, msg)
        else:
            print(f"no handler for topic {msg.topic}")
 
    # check if the connection to the broker is succesful
    def on_connect(self, client, userdata, flags, reason_code, properties=None):
        if reason_code == 0:
            print("\n Connection to broker accomplished please proceed")
        else:
            print(f"\n !!!!Connection to broker has not been accomplished!!!! \n Reasoncode: {reason_code}")
        return reason_code

    # starts the MQTT client loop to process network traffic and get the callbacks
    def start_mqtt(self):
        self.client.loop_start()

    # stops the MQTT client loop and disconnects from the broker
    def stop_mqtt(self):
        self.client.loop_stop()
        self.client.disconnect()



