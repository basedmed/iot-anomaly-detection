import paho.mqtt.client as mqtt
import json
import time
import random
from datetime import datetime
import certifi

BROKER = "5aacb0075b5f470bbe677e5ac45863e8.s1.eu.hivemq.cloud"
PORT = 8883
USERNAME = "basedmed"
PASSWORD = "Test123456"
TOPIC = "iotsystem/capteurs/temperature"

client = mqtt.Client()
client.username_pw_set(USERNAME, PASSWORD)
client.tls_set(ca_certs=certifi.where())

client.connect(BROKER, PORT, 60)

capteurs = ["C001", "C002", "C003"]

while True:
    sensor_id = random.choice(capteurs)
    temperature = 25 + random.gauss(0, 0.8)
    humidity = 40 + random.gauss(0, 2)

    if random.random() < 0.05:
        temperature += random.choice([-10, 12])

    payload = {
        "sensor_id": sensor_id,
        "timestamp": datetime.utcnow().isoformat(),
        "temperature": round(temperature, 2),
        "humidity": round(humidity, 1)
    }

    client.publish(TOPIC, json.dumps(payload))
    print("Données envoyées :", payload)

    time.sleep(3)