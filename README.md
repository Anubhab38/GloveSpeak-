# 🤟 Smart Glove: Sign Language Translator

An intelligent wearable system that translates hand gestures into text using Machine Learning, flex sensors, and an MPU6050 IMU. The system recognizes sign language gestures in real time and displays the translated text on an OLED display.

---

## 📌 Overview

Communication through sign language can be difficult when interacting with people unfamiliar with it. This project presents a wearable smart glove capable of recognizing hand gestures and translating them into readable text in real time.

The glove uses flex sensors to capture finger bending and an MPU6050 IMU to capture hand orientation and motion. Sensor data is transmitted wirelessly to a Raspberry Pi via Bluetooth, where a Machine Learning model predicts the performed gesture and displays the corresponding text on an OLED display.

---

## 🚀 Features

* Real-time sign language translation
* Wireless communication using Bluetooth
* Machine Learning based gesture recognition
* OLED display output
* Automatic Raspberry Pi boot-time execution using systemd services
* Fault recovery and auto-reconnection support

---

## 🏗️ System Architecture

```text
Flex Sensors + MPU6050
           ↓
         ESP32
           ↓ Bluetooth
      Raspberry Pi
           ↓
 Machine Learning Model
 (Random Forest)
           ↓
      OLED Display
```
---

## ⚙️ Working Principle

1. Five flex sensors measure finger bending.
2. The MPU6050 IMU captures hand orientation and motion.
3. The ESP32 continuously reads sensor values.
4. Sensor data is transmitted to the Raspberry Pi via Bluetooth.
5. The Raspberry Pi preprocesses the incoming data.
6. A trained Random Forest model predicts the corresponding hand sign.
7. The recognized gesture is displayed as text on the OLED screen.

---

## 🧠 Machine Learning Pipeline

### Dataset Collection

The dataset used for training was entirely collected by the author using the smart glove itself.

During the training phase:

1. Sensor data was collected from the ESP32.
2. Data was transmitted to the Raspberry Pi via Bluetooth.
3. The Raspberry Pi stored the received sensor values in a CSV file.
4. Data cleaning and preprocessing were performed.
5. The cleaned dataset was used to train the Machine Learning model.

---

## 📊 Model Performance

* **Algorithm:** Random Forest Classifier
* **Feature Count:** 11

  * 5 Flex Sensor values
  * 3 Accelerometer values
  * 3 Gyroscope values
* **Number of Gestures:** 16
* **Dataset:** Self-collected and labeled
* **Model Accuracy:** **98.99%**

Recognized gestures include:

```text
BAD, BYE, COME, FOOD, HEADACHE, HELLO,
HELP, NICE, NO, PEACE, SORRY, STOP,
THANK YOU, WAIT, WATER, YES
```

## 📁 Project Structure

```text
SMART_GLOVE/
│
├── main.py                         # Real-time gesture recognition and OLED display
├── data_collect.py                 # Dataset collection from ESP32 via Bluetooth
├── clean_dataset.py                # Dataset preprocessing and cleaning
├── train_model.py                  # Random Forest model training
│
├── gesture_dataset1.csv            # Raw collected dataset
├── gesture_dataset_cleaned.csv     # Cleaned dataset used for training
│
├── readme.md
│
├── models/
│   ├── gesture_model.pkl           # Trained Random Forest model
│   └── scaler.pkl                  # Feature scaler
│
├── hardware/
│   ├── esp_glove.ino               # ESP32 firmware
│   ├── block_diagram.png           # System block diagram
│   └── circuit_diagram.png         # Circuit schematic
│
├── images/
│   ├── glove.jpg
│   ├── glove_unit_1.jpg
│   ├── glove_unit_2.jpg
│   ├── complete_unit.png
│   ├── complete_unit_2.png
│   ├── ontable.jpg
│   ├── test_result_1.jpg
│   ├── test_result_2.jpg
│   ├── test_result_3.png
│   └── test_result_4.png
│
├── test_results/
│   ├── cleaned_dataset.png         # Dataset visualization
│   └── model_training.png          # Model accuracy and metrics
│
└── systemd/
    ├── gesture-glove.service       # Auto-start gesture recognition service
    ├── rfcomm-glove.service        # Bluetooth RFCOMM binding service
    └── setup.md                    # Raspberry Pi setup instructions
```

## 🔧 Hardware Components

* ESP32
* Raspberry Pi
* 5 Flex Sensors
* MPU6050 IMU Sensor
* SSD1306 OLED Display
* Bluetooth Communication Module (ESP32 Built-in)
* Glove Assembly

---

## 📚 Libraries Used

### Raspberry Pi (Python)

* time
* os
* subprocess
* serial
* joblib
* numpy
* pandas
* collections.deque
* traceback
* board
* busio
* PIL (Image, ImageDraw, ImageFont)
* adafruit_ssd1306
* scikit-learn

Machine Learning modules used:

* RandomForestClassifier
* StandardScaler
* train_test_split
* accuracy_score
* classification_report

---

### ESP32 (Arduino)

* Wire
* MPU6050
* BluetoothSerial

---

## 🔄 Automation

The Raspberry Pi uses systemd services to:

* Automatically bind Bluetooth RFCOMM devices
* Launch the gesture recognition system at boot
* Recover automatically from failures

---

## 🎯 Future Improvements

* Speech synthesis using Text-to-Speech (TTS)
* Support for dynamic gestures and sentences
* Mobile application integration
* Cloud connectivity and IoT dashboard
* Deep Learning based gesture recognition

---

## 👨‍💻 Author

Developed as an IoT and Embedded Machine Learning project demonstrating:

* Embedded Systems
* Sensor Fusion
* Bluetooth Communication
* Machine Learning
* Raspberry Pi Deployment
* Linux System Automation
