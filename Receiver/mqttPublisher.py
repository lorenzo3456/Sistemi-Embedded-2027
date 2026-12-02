import paho.mqtt.client as mqtt
import time
import random
from datetime import datetime, timezone
from variable import *

def on_connect(client, userdata, flags, reason_code, properties):
    print(f"Connected with result code {reason_code}")
    
def on_publish(client, userdata, mid, reason_codes, properties):
    print("mid: " + str(mid))

mqttc = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
mqttc.on_connect = on_connect
mqttc.on_publish = on_publish

mqttc.connect("broker.hivemq.com", 1883)

while True:
    temperature = round(random.uniform(20.0, 30.0), 1)  
    timestamp = int(datetime.now(tz=timezone.utc).timestamp())
    
    payload = f'{{"sensorID": 1, "temperature": {temperature}, "timestamp": {timestamp}}}'
    
    (rc, mid) = mqttc.publish(MQTT_TOPIC, payload)
    print(f"Published: {payload}")
    time.sleep(10)
