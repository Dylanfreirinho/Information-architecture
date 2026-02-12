import paho.mqtt.client as mqtt
from datetime import datetime
import json
from matplotlib import pyplot

#initializing broker and topic configuration
broker = "localhost"
port = 1883
topic_pub = "moduleA/output"
topic_sub = "moduleB/echo"

pending = {}
msg_id = 1
max_msgs = 1000
latencies = []

# function to get the current timestamp with the required fromat
def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]

# function to send a message with a unique ID and timestamp
def send_message(client):
    global msg_id
    now = datetime.now()
    message = {"id": msg_id, "timestamp": get_timestamp(), "lorem": "lorem ipsum dolor sit amet mf;mdflm;dlm;ldm'lmdsfvlflllllllllllllllllllllllllllllllllllllll'vd'dsfkvn'fdknbks'dfknf;onh'sdojvs/dfjvbvl.iasdn/xjdbdvjfdskuxhi/;bndbf. kwehvsd.fnkvdfcv b,vdsjkfnvdc vm,fdvbln ,vxðçhvds.xcv"}
    pending[msg_id] = now
    client.publish(topic_pub, json.dumps(message), qos=1)
    print(f"Sent ID {msg_id}: {message}")
    # time.sleep(0.5)



# MQTT message handler
def on_message(client, userdata, msg):
    global msg_id
    received_time = datetime.now()
    payload = json.loads(msg.payload.decode())

    # calculates and logs the round trip latency if the message ID is recognized
    if "id" in payload and payload["id"] in pending:
        sent_time = pending.pop(payload["id"])
        latency = (received_time - sent_time).total_seconds() * 1000
        print(f"Round trip latency for (ID {payload['id']}): {latency:.2f} ms")
        print("______________________________________________________________")
        latencies.append(latency)


        msg_id += 1
        if msg_id <= max_msgs:
            send_message(client)
        else:
            print("Cycle is over")
            print(f"-----Latency statistics over {max_msgs} messages-----")
            print(f"Minimum latency: {min(latencies):.2f} ms")
            print(f"Maximum latency: {max(latencies):.2f} ms")
            print(f"Average latency: {sum(latencies)/len(latencies):.2f} ms")

    

    



#mqtt client setup
client = mqtt.Client()
client.on_message = on_message
client.connect(broker, port, 60)
client.subscribe(topic_sub)

send_message(client)

# starts the MQTT client loop to listen for incoming messages
try:
    client.loop_forever()
except KeyboardInterrupt:
    print("something happened!")



