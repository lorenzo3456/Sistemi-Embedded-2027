#include <Arduino.h>
#include <WiFi.h>
#include <PubSubClient.h>
#include <DHT.h>
#include "config.h"
// asd
// Sensore DHT22 (temperatura + umidita') simulato in Wokwi
#define DHT_PIN  15
#define DHT_TYPE DHT22
// LED che lampeggia a ogni messaggio inviato
#define LED_PIN  2

DHT dht(DHT_PIN, DHT_TYPE);

const char *WIFI_SSID = "Pixel_2352asd";
const char *WIFI_PASSWORD = "aaaaaaaa"; 

WiFiClient espClient;

PubSubClient client(espClient);

void connectWiFi() {
  Serial.print("Connecting to WiFi...");
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println(" connected!");
  Serial.print("IP: ");
  Serial.println(WiFi.localIP());
}

// Function to reconnect to the MQTT broker
void reconnect() {
  while (!client.connected()) {
    // Sul broker pubblico il clientID deve essere univoco:
    // se due client usano lo stesso ID si disconnettono a vicenda
    String clientId = "esp32-" + String((uint32_t)ESP.getEfuseMac(), HEX);

    Serial.print("Attempting MQTT connection as ");
    Serial.print(clientId);
    Serial.print("...");

    if (client.connect(clientId.c_str())) {
      Serial.println(" connected to MQTT!");
    } else {
      Serial.print(" failed, error code: ");
      int errorCode = client.state();
      Serial.print(errorCode);

      // Display more detailed error message based on error code
      switch (errorCode) {
        case -4: Serial.println(" (MQTT_CONNECTION_TIMEOUT)"); break;
        case -3: Serial.println(" (MQTT_CONNECTION_LOST)"); break;
        case -2: Serial.println(" (MQTT_CONNECT_FAILED)"); break;
        case -1: Serial.println(" (MQTT_DISCONNECTED)"); break;
        case 1:  Serial.println(" (MQTT_CONNECT_BAD_PROTOCOL)"); break;
        case 2:  Serial.println(" (MQTT_CONNECT_BAD_CLIENT_ID)"); break;
        case 3:  Serial.println(" (MQTT_CONNECT_UNAVAILABLE)"); break;
        case 4:  Serial.println(" (MQTT_CONNECT_BAD_CREDENTIALS)"); break;
        case 5:  Serial.println(" (MQTT_CONNECT_UNAUTHORIZED)"); break;
        default: Serial.println(" (Unknown Error)"); break;
      }

      Serial.println("Retrying in 5 seconds...");
      delay(5000);
    }
  }
}

// Legge il sensore e pubblica un messaggio JSON, ad esempio:
// {"sensorID": 1, "temperature": 24.5, "humidity": 55.0}
void publishReading() {
  float temperature = dht.readTemperature();
  float humidity = dht.readHumidity();

  if (isnan(temperature) || isnan(humidity)) {
    Serial.println("Errore di lettura dal DHT22");
    return;
  }

  char payload[96];
  snprintf(payload, sizeof(payload),
           "{\"sensorID\": %d, \"temperature\": %.1f, \"humidity\": %.1f}",
           SENSOR_ID, temperature, humidity);

  if (client.publish(MQTT_TOPIC, payload)) {
    Serial.print("Published on ");
    Serial.print(MQTT_TOPIC);
    Serial.print(": ");
    Serial.println(payload);

    digitalWrite(LED_PIN, HIGH);
    delay(100);
    digitalWrite(LED_PIN, LOW);
  } else {
    Serial.println("Publish failed");
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  dht.begin();

  connectWiFi();

  client.setServer(MQTT_SERVER, MQTT_PORT);
}

void loop() {
  // Ensure MQTT connection
  if (!client.connected()) {
    reconnect();
  }
  client.loop();

  static unsigned long lastMsg = 0;
  if (millis() - lastMsg > PUBLISH_INTERVAL_MS) {
    lastMsg = millis();
    publishReading();
  }
}
