import paho.mqtt.client as mqtt
import json
from database import db
from variable import *

def on_connect(client, userdata, flags, reason_code, properties):
    print("Connesso al broker con codice di stato: " + str(reason_code))
    client.subscribe(MQTT_TOPIC)

def on_message(client, userdata, msg):
    print("ci entro")
    print(msg.topic + ": " + str(msg.payload))
    try:
        temperature = msg.payload.decode("utf-8") 
        sensorID = 1
        timestamp = 3

        tupleArray = []
        tupleArray.append((sensorID, temperature, timestamp))
        db(user='root', pwd='', url=DB_URL, db=DB_NAME).insert(
            table=DB_TABLE,
            columns=['sensorID', 'temperature', 'timestamp'],
            elements=tupleArray,
        )
        print("Dato inserito nel DB!")


    except json.JSONDecodeError:
        print("Error decoding JSON payload.")
    except Exception as e:
        print(f"Errore: {type(e).__name__} -> {e}")



def run():
    """Avvia il client MQTT"""
    print("sono qua")
    mqtt_client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    mqtt_client.on_connect = on_connect
    mqtt_client.on_message = on_message
    print("non sono ancora connesso")
    mqtt_client.connect("broker.hivemq.com", 1883, 60)
    mqtt_client.loop_forever()

if __name__ == '__main__':
    run()
