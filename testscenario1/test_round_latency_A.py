import paho.mqtt.client as mqtt
from datetime import datetime
import json
from matplotlib import pyplot as plt

#initializing broker and topic configuration
broker = "localhost"
port = 1883
topic_pub = "moduleA/output"
topic_sub = "moduleB/echo"

# global variables
# pending keeps track of sent messages awaiting a response
pending = {}
msg_id = 1
max_msgs = 1000
# latencies will store the round trip times for analysis
latencies = []
qos = 2

# function to get the current timestamp with the required fromat
def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]

# function to send a message with a unique ID and timestamp
def send_message(client):
    global msg_id
    now = datetime.now()
    message = {"id": msg_id, "tstmp": get_timestamp(), "msg": "lorem ipsum hfbdfvb kmd kdx bm,d zdmbdjh xdfhdvfhbfvhdbv,fdvbhfjv,dbdf, vhfnd v,hdfvb,df vd,bv dfj d m"}
    pending[msg_id] = now
    client.publish(topic_pub, json.dumps(message), qos)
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
            print(f"-----Latency statistics over {max_msgs} messages within 1 device-----")
            print(f"Minimum latency: {min(latencies):.2f} ms")
            print(f"Maximum latency: {max(latencies):.2f} ms")
            print(f"Average latency: {sum(latencies)/len(latencies):.2f} ms")

            # plotting the latencies
            # ChatGPT - Matplotlib gebruiken in script. (16-09-2025). ChatGPT. https://chatgpt.com/share/68c92caf-3864-8003-9072-14787f90b499
            plt.plot(latencies, color='green')
            plt.title(f"MQTT Round Trip Latency ({max_msgs} messages) within 1 device QoS {qos}")
            plt.xlabel("Message index")
            plt.ylabel("Latency (ms)")
            plt.grid(True)
            avg_latency = sum(latencies) / len(latencies)
            plt.axhline(avg_latency, color='purple', linestyle='--', label=f'Average Latency: {avg_latency:.2f} ms')
            plt.legend()
            plt.show()



#mqtt client setup
client = mqtt.Client()
client.on_message = on_message
client.connect(broker, port, 60)
client.subscribe(topic_sub, qos)

send_message(client)

# starts the MQTT client loop to listen for incoming messages
try:
    client.loop_forever()
except KeyboardInterrupt:
    print("something happened!")