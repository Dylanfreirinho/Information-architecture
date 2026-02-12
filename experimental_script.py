# import paho.mqtt.client as mqtt
# from datetime import datetime
# import json
# import random
# import time

# #initializing broker configs
# broker_name = "localhost"
# broker_port = 1883
# topic_pub = "sensors/laptop/data"

# msg_id = 1


# def get_timestamp():
#     return datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:3]

# client = mqtt.Client("publisher_laptop")
# client.connect(broker_name, broker_port, 60)


# msg_id = 0

# while True:
#     msg_id += 1

#     sensor_data = {
#         "id": msg_id,
#         "timestamp": get_timestamp(),
#         "rudder": random.uniform(-1.0, 1.0),
#         "throttle": random.uniform(0.0, 1.0)

#     }