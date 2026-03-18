#!/usr/bin/env python3
from gpiozero import PWMLED
from time import sleep

# Use PWMLED instead of LED for smooth brightness control
led = PWMLED(17)

try:
    while True:
        print("LED is getting brighter...")
        # Fade in
        for i in range(0, 101):
            led.value = i / 100  # Brightness from 0.0 to 1.0
            sleep(0.05)          # Shorter delay for smoother transition

        print("LED is getting dimmer...")
        # Fade out
        for i in range(100, -1, -1):
            led.value = i / 100
            sleep(0.05)

except KeyboardInterrupt:
    pass  # Clean exit