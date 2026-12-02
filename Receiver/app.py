import multiprocessing
from flask import Flask
from views import views
import os

def start_mqtt_worker():
    import mqttWorker
    mqttWorker.run()

app = Flask(__name__)
app.register_blueprint(views, url_prefix="/")

# create table: "CREATE TABLE Temperatures 
#               (
#                   id INT NOT NULL AUTO_INCREMENT, 
#                   sensorID INT NOT NULL, 
#                   temperature DOUBLE NOT NULL, 
#                   `timestamp` DOUBLE NOT NULL, 
#                   PRIMARY KEY (id)
#               )"

if __name__ == '__main__':
    if os.environ.get("WERKZEUG_RUN_MAIN") == "true":
        mqtt_process = multiprocessing.Process(target=start_mqtt_worker)
        mqtt_process.start()
        print(f"MQTT process started with PID: {mqtt_process.pid}")

    try:
        app.run(debug=True, port=8000)
    finally:
        if os.environ.get("WERKZEUG_RUN_MAIN") == "true":
            mqtt_process.terminate()
            print("MQTT process terminated.")
