import RPi.GPIO as GPIO
import time
import sys

# GPIO Setup
PIR_PIN = 17        # PIR sensor on GPIO 17
BUZZER_PIN = 27     # Buzzer on GPIO 27
LED_PIN = 22        # LED on GPIO 22

# Setup GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR_PIN, GPIO.IN)
GPIO.setup(BUZZER_PIN, GPIO.OUT)
GPIO.setup(LED_PIN, GPIO.OUT)

# Initialize
GPIO.output(BUZZER_PIN, GPIO.LOW)
GPIO.output(LED_PIN, GPIO.LOW)
BUZZER_DURATION = 1  # seconds

try:
    print("PIR Motion Detector Started")
    print("Waiting for sensor to warm up...")
    time.sleep(2)
    
    while True:
        if GPIO.input(PIR_PIN) == GPIO.HIGH:
            print("Motion Detected!")
                        # Turn on buzzer and LED
            GPIO.output(BUZZER_PIN, GPIO.HIGH)
            GPIO.output(LED_PIN, GPIO.HIGH)
                        time.sleep(BUZZER_DURATION)
                        # Turn off buzzer and LED
            GPIO.output(BUZZER_PIN, GPIO.LOW)
            GPIO.output(LED_PIN, GPIO.LOW)
                        # Delay to prevent multiple detections
            time.sleep(2)
                time.sleep(0.1)
except KeyboardInterrupt:
    print("\nExiting...")
finally:
    GPIO.cleanup()
    sys.exit(0)