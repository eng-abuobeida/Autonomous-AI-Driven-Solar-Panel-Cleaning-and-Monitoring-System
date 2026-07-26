# Autonomous AI-Driven Solar Panel Cleaning and Monitoring System
*(تصميم نظام مراقبة وروبوت لنظافة الألواح الشمسية)*

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange)](https://www.tensorflow.org/)
[![Platform](https://img.shields.io/badge/Platform-Webots%20%7C%20Proteus%20%7C%20Arduino-green)](#)

---

## 📌 Project Overview
[cite_start]The **Autonomous AI-Driven Solar Panel Cleaning and Monitoring System** is an end-to-end intelligent solution engineered to address efficiency loss caused by dust and dirt accumulation on photovoltaic (PV) panels[cite: 890, 893, 936]. [cite_start]Developed as a Graduation Project at **Wadi Elneel University** (Department of Electrical and Electronic Engineering) [cite: 888][cite_start], this system combines **AI-powered computer vision**, **IoT real-time telemetry**, and a **synchronized dual-simulation architecture**[cite: 890, 895, 896, 897, 899].

---

## 🚀 Key Features

* [cite_start]**🤖 Autonomous AI Image Classification:** Utilizes a TensorFlow deep learning model with **96% accuracy** to classify solar panel cleanliness (Clean vs. Dirty) and trigger cleaning cycles autonomously[cite: 890, 897].
* [cite_start]**📡 Real-Time IoT Telemetry & Control:** Integrates with the **Blynk IoT platform** for real-time monitoring of voltage, current, and power output, while providing manual override capabilities[cite: 890, 899].
* **🔄 Synchronized Hybrid Simulation Architecture:**
  * [cite_start]**Webots 3D Simulator:** Models the physical robot structure, wheel kinematics, panel interaction, cylindrical brush mechanics, and water spray actuation[cite: 890, 895, 917, 918].
  * [cite_start]**Proteus VSM Circuit Simulation:** Simulates the microcontrolling hardware powered by an **Arduino Mega 2560**, L298N motor drivers, and sensor circuits[cite: 890, 896, 908].
  * [cite_start]**Inter-Process Synchronization:** Utilizes `com0com` (virtual serial ports) to link Python AI controller logic in Webots with hardware execution in Proteus seamlessly[cite: 921, 922].
* [cite_start]**⚡ High Performance & Yield Optimization:** Restores energy production by approximately **37%** with an execution response time under **0.5 seconds** via parallel execution[cite: 890, 891, 900].

---

## 🛠️ System Architecture

+------------------+         Virtual Serial Port         +--------------------+|  Webots 3D Sim   | <=( com0com )=> |    Proteus VSM     || (Robot & Camera) |                                     | (Arduino Mega & HW)|+--------+---------+                                     +---------+----------+|                                                         |v                                                         v+------------------+                                     +--------------------+| TensorFlow Model |                                     |     Blynk IoT      ||  (96% Accuracy)  |                                     | Real-Time Dashboard|+------------------+                                     +--------------------+
---

## ⚙️ Components & Tech Stack

### **Hardware & Simulation Components**
* **Microcontroller:** Arduino Mega 2560 [cite: 908]
* **Motor Control:** L298N Dual H-Bridge Motor Drivers [cite: 908]
* **Actuators:** DC Gear Motors (Movement & Brush Rotation), Water Pump Motor [cite: 908, 917, 918]
* **Sensors:** Voltage Sensors, ACS712 Current Sensors, Limit Switches [cite: 908, 919]
* **Vision & Feedback:** USB/Virtual Camera Module [cite: 920]

### **Software Stack**
* **Programming Languages:** Python 3.x, C/C++ (Arduino Wiring) [cite: 908]
* **AI / Computer Vision:** TensorFlow, Keras, OpenCV [cite: 890, 897]
* **IoT Platform:** Blynk IoT Framework [cite: 890, 899]
* **Simulation Environments:** Webots 3D Robotics Simulator, Proteus VSM 
* **Virtual Serial Pipeline:** `com0com` null-modem driver 

---

## 📈 Experimental Results

| Metric | Result |
|---|---|
| **AI Classification Accuracy** | 96% [cite: 890, 897] |
| **Power Output Gain Post-Cleaning** | ~37% increase [cite: 890, 891, 900] |
| **System Response Latency** | < 0.5 seconds [cite: 890, 891, 900] |
| **Control Modes** | Dual: Fully Automatic (AI) & Manual Remote (IoT) [cite: 890, 897, 899] |

---

## 📂 Repository Structure

.├── ai_model/               # TensorFlow image classification code & saved model├── webots_simulation/      # Webots 3D world, robot URDF/proto, and Python controllers├── proteus_circuit/        # Proteus schematic design (.pdsprj) and Arduino hex/code├── arduino_firmware/       # Arduino Mega C++ sketch for motor & sensor control├── docs/                   # Full thesis document, diagrams, and figures└── README.md               # Repository documentation
---

## 🚦 Getting Started

### **Prerequisites**
* [Webots Simulator](https://cyberbotics.com/)
* [Proteus Design Suite](https://www.labcenter.com/)
* [com0com Null-Modem Driver](https://sourceforge.net/projects/com0com/)
* Python 3.8+ with TensorFlow, OpenCV, and PySerial installed:
  ```bash
  pip install tensorflow opencv-python pyserial
Running the SimulationSetup virtual serial ports using com0com (e.g., pair COM1 $\leftrightarrow$ COM2).  Open the circuit schematic in Proteus and assign COM1 to the serial communication block. Load the compiled Arduino .hex file into the virtual Arduino Mega.  Open the Webots environment scene and configure the controller script to communicate via COM2.  Launch both Proteus and Webots simulation runs concurrently.  👥 Authors & CreditsPrepared by: * Abdelhadi Abdelwahab Mohamed Abdelrahim   Abu Obaida Osama Hassan Saleh   Amoun Kamal Eldin Hussein Ahmed   Supervised by: Dr. Hussein Abdel Latif   Institution: Wadi Elneel University — Faculty of Engineering and Technology, Department of Electrical and Electronic Engineering   
