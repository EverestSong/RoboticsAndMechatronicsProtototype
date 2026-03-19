import serial
import time

# /dev/ttyACM0 is commonly used by microcontrollers like Arduino Uno.
arduino = serial.Serial('/dev/ttyACM0', 9600, timeout=1)
time.sleep(3)
arduino.reset_input_buffer()
print("Serial OK")

try:
    while True:
        time.sleep(1)
        print("Sending message to Arduino")
        arduino.write("Hello from Raspberry Pi\n".encode('utf-8'))

        while arduino.in_waiting <= 0:
            time.sleep(0.01)
        response = arduino.readline().decode('utf-8').rstrip()
        print(response)

except KeyboardInterrupt:
    print("Close Serial communication")
    arduino.close() 
