#include <ArduinoJson.h> // 請在程式庫管理員安裝 ArduinoJson
#include <HTTPClient.h>
#include <SimpleDHT.h> // [cite: 35, 46, 575]
#include <WiFi.h>

// --- WiFi 與伺服器設定 ---
const char *ssid = "TP-Link_A798"; // [cite: 185, 206]
const char *password = "43257294"; // [cite: 187]
const char *serverName =
    "http://192.168.0.100:5000/sensor"; // 你的電腦 IP [cite: 190, 247, 590]

// --- 硬體設定 ---
int pinDHT11 = 13; // 改為你目前的接線 [cite: 28, 54, 601]
SimpleDHT11 dht11;

void setup() {
  Serial.begin(115200); // [cite: 113, 202, 605]

  WiFi.begin(ssid, password); // [cite: 207, 608]
  Serial.print("Connecting to WiFi");
  while (WiFi.status() != WL_CONNECTED) { // [cite: 208, 609]
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nConnected! IP: " +
                 WiFi.localIP().toString()); // [cite: 213, 614]
}

void loop() {
  byte temperature = 0;
  byte humidity = 0;
  int err = SimpleDHTErrSuccess;

  // 1. 讀取溫溼度 [cite: 624, 628]
  if ((err = dht11.read(pinDHT11, &temperature, &humidity, NULL)) !=
      SimpleDHTErrSuccess) {
    Serial.print("Read DHT11 failed, err=");
    Serial.println(err); // [cite: 629]
    delay(2000);
    return;
  }

  // 2. 顯示於序列埠 [cite: 635, 636]
  Serial.printf("Temp: %d C, Humid: %d %%\n", (int)temperature, (int)humidity);

  // 3. 透過 HTTP POST 發送 JSON [cite: 90, 104, 160]
  if (WiFi.status() == WL_CONNECTED) {
    WiFiClient client;
    HTTPClient http;
    http.begin(client, serverName);
    http.addHeader("Content-Type", "application/json");

    // 建立 JSON 文件
    StaticJsonDocument<200> doc;
    doc["device_id"] = "ESP32-REAL-HARDWARE";
    doc["ssid"] = WiFi.SSID();
    doc["ip_address"] = WiFi.localIP().toString();
    doc["temperature"] = (int)temperature;
    doc["humidity"] = (int)humidity;

    String requestBody;
    serializeJson(doc, requestBody);

    int httpResponseCode = http.POST(requestBody); // 發送資料 [cite: 226, 641]
    Serial.println("HTTP Response code: " + String(httpResponseCode));

    http.end();
  }

  delay(5000); // 每 5 秒上傳一次 [cite: 140, 645]
}