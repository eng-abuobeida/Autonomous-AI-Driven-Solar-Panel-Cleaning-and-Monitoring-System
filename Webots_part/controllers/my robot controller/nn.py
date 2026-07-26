import serial
import time

# Adjust this to your Arduino port (e.g. 'COM3' on Windows or '/dev/ttyUSB0' on Linux)
PORT = 'COM16'
BAUD_RATE = 9600

try:
    # Open serial connection
    arduino = serial.Serial(PORT, BAUD_RATE, timeout=1)
    time.sleep(2)  # wait for Arduino to reset
    print("Connected to Arduino on", PORT)

    while True:
        if arduino.in_waiting > 0:
            line = arduino.readline().decode('utf-8').strip()
            if line:
                print("Received:", str(line))

except serial.SerialException:
    print("Error: Could not open serial port. Check the port name and connection.")
except KeyboardInterrupt:
    print("\nProgram stopped by user.")
finally:
    try:
        arduino.close()
        print("Serial connection closed.")
    except:
        pass
