import paho.mqtt.client as mqtt
from datetime import datetime
from matplotlib import pyplot as plt
import time


#initializing broker and topic configuration
broker_a = "localhost"
port_a = 1883
topic_pub = "moduleA/output"
topic_sub = "moduleB/echo"

pending = {}
msg_id = 1
max_msgs = 1000
latencies = []
qos = 2

# function to get the current timestamp with the required fromat
def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]

# function to send a message with a unique ID and timestamp
def send_message(client):
    global msg_id
    now = datetime.now()
    message = f"{msg_id} | {get_timestamp()}"
    pending[msg_id] = now
    client.publish(topic_pub, message, qos)
    print(f"Sent ID {msg_id}: {message}")
    
def plot_latencies(latencies, max_msgs, qos):
    # plotting the latencies
            # ChatGPT - Matplotlib gebruiken in script. (16-09-2025). ChatGPT. https://chatgpt.com/share/68c92caf-3864-8003-9072-14787f90b499
            plt.plot(latencies, color='green')
            plt.title(f"MQTT Round Trip Latency ({max_msgs} messages, QoS {qos}) 2 devs")
            plt.xlabel("Message index")
            plt.ylabel("Latency (ms)")
            plt.grid(True)
            avg_latency = sum(latencies) / len(latencies)
            plt.axhline(avg_latency, color='purple', linestyle='--', label=f'Average Latency: {avg_latency:.2f} ms (QoS {qos})')
            plt.ylim(0, max(latencies) + 10)
            plt.legend()
            plt.show()



# MQTT message handler
def on_message(client, userdata, msg):
    global msg_id
    received_time = datetime.now()
    payload = msg.payload.decode() 
    try:
        id_str, ts = payload.split("|")
        msg_num = int(id_str)
    except ValueError:
        print("invalid payload")
        return

    # calculates and logs the round trip latency if the message ID is recognized
    if msg_num in pending:
        sent_time = pending.pop(msg_num)
        latency = (received_time - sent_time).total_seconds() * 1000
        print(f"Round trip {msg_num} | {ts} | {latency:.2f} ms")
        print("______________________________________________________________")
        latencies.append(latency)


        msg_id += 1
        if msg_id <= max_msgs:
            send_message(client)
            # time.sleep(0.01)
        else:
            print("Cycle is over")
            print(f"-----Latency statistics over {max_msgs} messages between 2 devices-----")
            print(f"Minimum latency: {min(latencies):.2f} ms")
            print(f"Maximum latency: {max(latencies):.2f} ms")
            print(f"Average latency: {sum(latencies)/len(latencies):.2f} ms")
            plot_latencies(latencies, max_msgs, qos)


#mqtt client setup
client = mqtt.Client()
client.on_message = on_message
client.connect(broker_a, port_a, 60)
client.subscribe(topic_sub, qos)

send_message(client)

# starts the MQTT client loop to listen for incoming messages
try:
    client.loop_forever()
except KeyboardInterrupt:
    print("something happened!")