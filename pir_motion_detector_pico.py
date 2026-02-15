# PIR Motion Detector Code for Raspberry Pi Pico with MicroPython

from machine import Pin, PWM
import time

# Define GPIO pins
pir = Pin(15, Pin.IN)  # PIR sensor
buzzer = PWM(Pin(14))  # Buzzer

# Function to alert when motion is detected
def alert():
    buzzer.freq(1000)  # Set frequency to 1kHz
    buzzer.duty_u16(32768)  # Set duty cycle to 50%
    time.sleep(1)  # Buzzer alerts for 1 second
    buzzer.duty_u16(0)  # Turn off buzzer

# Main loop
while True:
    if pir.value() == 1:  # If motion is detected
        print('Motion detected!')
        alert()
    else:
        print('No motion.')
    time.sleep(2)  # Check every 2 seconds
