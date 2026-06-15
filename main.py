#!/usr/bin/env python3

import os
import time
import traceback
import subprocess
from collections import deque

import serial
import joblib
import numpy as np
import pandas as pd

import board
import busio
from PIL import Image, ImageDraw, ImageFont
import adafruit_ssd1306

# Configuration
PORT = "/dev/rfcomm0"
BAUD = 115200

#BOTH PKL FILES ARE STORED IN THE raspberry pi(the ml model works on the pi)
MODEL_FILE = "models/gesture_model25.pkl" 
SCALER_FILE = "models/scaler25.pkl"

WINDOW_SIZE = 5
CONFIDENCE_THRESHOLD = 0.55

#6-axis gyroscope mpu6050 to detect the orientatation of our hand
FEATURES = [
    "flex1", "flex2", "flex3", "flex4", "flex5",
    "ax", "ay", "az",
    "gx", "gy", "gz"
]


# OLED setup
i2c = busio.I2C(board.SCL, board.SDA)
oled = adafruit_ssd1306.SSD1306_I2C(128, 64, i2c, addr=0x3C)

image = Image.new("1", (oled.width, oled.height))
draw = ImageDraw.Draw(image)

try:
    font = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        20
    )
except IOError:
    font = ImageFont.load_default()


def oled_text(msg):
    draw.rectangle((0, 0, oled.width, oled.height), fill=0)

    bbox = draw.textbbox((0, 0), msg, font=font)
    width = bbox[2] - bbox[0]
    height = bbox[3] - bbox[1]

    draw.text(
        ((oled.width - width) // 2, (oled.height - height) // 2),
        msg,
        font=font,
        fill=255
    )

    oled.image(image)
    oled.show()


def ok(msg, delay=0.8):
    oled_text(msg)
    time.sleep(delay)


def fatal(msg):
    oled_text(msg)
    time.sleep(4)
    raise SystemExit(msg)


def wait_bluetooth():
    oled_text("BT SERVICE")

    for _ in range(20):
        try:
            status = subprocess.check_output(
                ["systemctl", "is-active", "bluetooth"],
                stderr=subprocess.DEVNULL
            ).decode().strip()

            if status == "active":
                ok("BT ACTIVE")
                return

        except Exception:
            pass

        time.sleep(0.5)

    fatal("BT DEAD")


def wait_rfcomm():
    oled_text("WAIT RFCOMM")

    for _ in range(30):
        if os.path.exists(PORT):
            ok("RFCOMM OK")
            return

        time.sleep(0.5)

    fatal("NO RFCOMM")


def connect_serial():
    oled_text("SERIAL OPEN")

    while True:
        try:
            ser = serial.Serial(PORT, BAUD, timeout=0.5)
            time.sleep(1)

            if ser.readline():
                ok("DATA FLOW")
                return ser

            ser.close()
            oled_text("NO DATA")
            time.sleep(1)

        except serial.SerialException:
            oled_text("SER ERR")
            time.sleep(1)

# Boot sequence
oled_text("BOOTING")
time.sleep(1)
ok("OLED OK")

# Load model and scaler
oled_text("LOAD MODEL")

try:
    model = joblib.load(MODEL_FILE)
    scaler = joblib.load(SCALER_FILE)
    ok("MODEL OK")

except Exception:
    oled_text("MODEL FAIL")
    traceback.print_exc()
    time.sleep(5)
    raise

wait_bluetooth()
wait_rfcomm()

ser = connect_serial()

buffer = deque(maxlen=WINDOW_SIZE)
last_prediction = None

oled_text("RUNNING")


while True:
    try:
        line = ser.readline().decode(errors="ignore").strip()

        if not line:
            continue

        values = line.split(",")

        if len(values) != 11:
            continue

        frame = pd.DataFrame(
            [values],
            columns=FEATURES,
            dtype=float
        )

        frame_scaled = scaler.transform(frame)

        probabilities = model.predict_proba(frame_scaled)[0]
        confidence = float(np.max(probabilities))

        if confidence < CONFIDENCE_THRESHOLD:
            continue

        prediction = model.classes_[
            int(np.argmax(probabilities))
        ]

        buffer.append(prediction)

        final_prediction = max(
            set(buffer),
            key=buffer.count
        )

        if final_prediction != last_prediction:
            oled_text(final_prediction)
            last_prediction = final_prediction

    except serial.SerialException:
        oled_text("SER LOST")

        buffer.clear()
        last_prediction = None

        time.sleep(1)
        ser = connect_serial()

    except KeyboardInterrupt:
        oled.fill(0)
        oled.show()
        ser.close()
        break