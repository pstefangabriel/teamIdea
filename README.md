# IoT Morse Code Transceiver with Transistor Logic

## Project Description
This Internet of Things (IoT) project utilizes a Raspberry Pi 5 to serve as a remote Morse code transmitter. Users interact with a companion mobile web application hosted directly on the Pi to input text strings. The system processes this wireless input and translates it into standard international Morse code. Instead of driving the LED directly from the delicate GPIO pins, this project implements a low-side switching circuit using an NPN S8050 transistor to safely and efficiently power the optical transmission.

## Schematics

<!-- Insert your Fritzing or TinkerCAD image here. E.g., ![Schematic Diagram](link-to-image.png) -->

**Wiring Summary:**
*   **Yellow Wire (Control):** Raspberry Pi GPIO 17 -> 1kΩ Resistor -> Base (middle pin) of the NPN S8050 Transistor.
*   **Black Wire (Ground):** Emitter (right pin) of the S8050 Transistor -> Raspberry Pi GND.
*   **Red Wire (Power):** Raspberry Pi 3.3V (or 5V) Pin -> Anode (long leg) of the 5mm Red LED.
*   **Green Wire (Load):** Cathode (short leg) of the LED -> 330Ω Resistor -> Collector (left pin) of the S8050 Transistor.

## Pre-requisites

### Hardware Components
*   **SBC:** Raspberry Pi 5 (8GB RAM) - [Specification Link](https://www.raspberrypi.com/products/raspberry-pi-5/)
*   **Actuator:** 1x Red LED (Standard 5mm) - [Specification Link](https://components101.com/diodes/light-emitting-diode-led)
*   **Transistor:** NPN S8050 (Low-side switch) - [Specification Link](https://components101.com/transistors/s8050-npn-transistor)
*   **Base Resistor:** 1kΩ Carbon Film Resistor - [Specification Link](https://components101.com/resistors/carbon-composition-resistor)
*   **Current Limiting Resistor:** 330Ω Carbon Film Resistor - [Specification Link](https://components101.com/resistors/carbon-composition-resistor)
*   **Prototyping:** MB-102 Standard Breadboard - [Specification Link](https://potentiallabs.com/cart/mb-102-breadboard-830-points)

### Software Components
*   **Operating System:** Raspberry Pi OS (Debian-based) - [Link](https://www.raspberrypi.com/software/)
*   **Language & Web Framework:** Python 3.x and Flask - [Link](https://flask.palletsprojects.com/)
*   **Hardware Control Library:** `lgpio` - [Link](https://abyz.me.uk/lg/py_lgpio.html)

## Setup and Build
1.  **Hardware Assembly:** With the Pi powered off, place the S8050 transistor on the breadboard. Connect the GPIO 17 pin through the 1kΩ resistor to the transistor's Base. Connect the Emitter to Ground. Connect the Pi's power output to the Anodes of the 5 parallel LEDs. Route the Cathodes of the LEDs through the 330Ω resistor into the transistor's Collector.
2.  **Software Environment:** Boot the Raspberry Pi and open a terminal.
3.  **Install Dependencies:** Run the following commands to ensure the GPIO controller and mobile app framework are installed:
    ```bash
    sudo apt update
    sudo apt install python3-lgpio python3-flask
    ```
4.  **Application Setup:** Save the provided Python Flask script as `morse_server.py` in your home directory.

## Running
1.  Open a terminal on the Raspberry Pi and navigate to the project folder.
2.  Find your Pi's IP address by typing `hostname -I` (e.g., 192.168.1.15).
3.  Start the IoT server by executing: 
    ```bash
    python3 app.py
    ```
4.  The terminal will display a confirmation that the server is running on port 5000.
5.  Open your smartphone, ensure it is on the same Wi-Fi network, and navigate to the IP address and port (e.g., `http://192.168.1.15:5000`).
6.  Use the mobile app interface to type a message and press transmit. The physical LED on the breadboard will output the Morse code.

## Demo - Video capture

**[Link to Video Demo]** <!-- Replace with your actual video link, e.g., YouTube or Google Drive -->

> *In this video, I detail the project from initial breadboard assembly to the live running phase. First, I explain the transistor logic, showing how the 1kΩ resistor protects the Pi's GPIO while the S8050 acts as a switch for the LED and its 330Ω resistor. Then, I demonstrate the software configuration. Finally, I show a live demonstration of the Companion Mobile App: I type a message into my smartphone, and you can see the data wirelessly triggering the Pi to actuate the LED in perfect Morse code.*

## Companion Mobile App

<!-- Insert a screenshot of your phone's browser running the Flask app here. E.g., ![Mobile App Interface](link-to-screenshot.png) -->

To fulfill the requirement for a mobile application that interacts with the IoT device, this project utilizes a mobile-responsive web application served directly from the Raspberry Pi via Python's Flask library. The application acts as a remote dashboard, accessible from any smartphone connected to the local network. It collects string data inputted by the user and POSTs it to the Pi's backend, bridging the gap between a mobile user interface and physical hardware actuation.