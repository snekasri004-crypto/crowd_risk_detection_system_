# Embedded Crowd Risk Detection System

## Overview
The Embedded Crowd Risk Detection System is an IoT and 
AI-based monitoring solution designed to detect crowd 
density in real time and generate alerts when predefined 
risk conditions are met.

The system combines computer vision using YOLO object 
detection with sensor data from PIR, Ultrasonic, and 
DHT11 sensors. An ESP8266 NodeMCU processes the collected 
data and communicates with the Blynk IoT platform for 
remote monitoring and notifications.

## Features
- Real-time crowd detection using YOLOv8
- Person counting using webcam feed
- Motion detection using PIR sensor
- Distance measurement using HC-SR04 Ultrasonic sensor
- Temperature and humidity monitoring using DHT11
- Automatic risk detection based on multiple conditions
- LED and buzzer alerts for safety indication
- Remote monitoring using Blynk IoT dashboard

## System Architecture
Webcam → YOLO Detection → Person Count → ESP8266
PIR + Ultrasonic + DHT11 → ESP8266
ESP8266 → Risk Analysis → LED + Buzzer + Blynk Alerts

## Hardware Components
- ESP8266 NodeMCU
- PIR Sensor
- HC-SR04 Ultrasonic Sensor
- DHT11 Sensor
- LEDs (Red & Green)
- Buzzer
- Webcam

## Software Requirements
- Python 3.x
- Arduino IDE
- OpenCV
- Ultralytics YOLOv8
- Requests library
- Blynk IoT platform

## Project Structure
crowd-risk-detection-system/
├── README.md
├── crowd_ai_yolo.py
├── crowd_ai_blynk.ino
├── requirements.txt
├── Project_Report.pdf
└── images/

## Installation
pip install -r requirements.txt

## How to Run
1. Upload Arduino code to ESP8266 using Arduino IDE
2. Run Python script:
   python crowd_ai_yolo.py

## Results
The system detects crowd density in real time and triggers 
alerts when risk conditions are met. Safe and danger states 
are displayed using LEDs, buzzer, and Blynk dashboard.

## Developer
Sneka M
B.E. Electronics and Communication Engineering
Anna University | 2026 Batch
GitHub: snekasri004-crypto
