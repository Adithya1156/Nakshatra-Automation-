import paho.mqtt.client as mqtt
import time
import json

student_name = "Vobilisetti Adithya"
unique_id = "42111469"
topic = "home/adithya-2025/sensor"

client = mqtt.Client()
client.connect("localhost", 1883, 60)

print("Publishing sensor data to MQTT...")

while True:
    data = {
        "temperature": 25,
        "humidity": 60,
        "gas_level": 300
    }
    client.publish(topic, json.dumps(data))
    print("Published:", data)
    time.sleep(2)
