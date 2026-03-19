#!/usr/bin/env python3
from gpiozero import PWMLED, Button
from time import sleep, time

# Set up LED and buttons
led = PWMLED(17)
onButton = Button(2)
offButton = Button(3)
blinkButton = Button(4)
fadeButton = Button(5)

# State variables
blinking = False
fading = False
last_blink_time = 0
blink_interval = 0.5
fade_direction = 1

# Fade tuning (faster but smooth)
fade_step = 0.02
fade_delay = 0.05

# --- Button Actions ---
def led_off():
    global blinking, fading
    led.off()
    blinking = False
    fading = False
    print("LED is OFF")

def led_on():
    global blinking, fading
    led.on()
    blinking = False
    fading = False
    print("LED is ON")

def led_blink():
    global blinking, last_blink_time, fading
    if not blinking:
        blinking = True
        fading = False
        last_blink_time = time()
        print("Blinking started")

def led_fade_start():
    global fading, blinking
    if not fading:
        fading = True
        blinking = False
        print("Fading started")

# --- Button events ---
onButton.when_pressed = led_on
offButton.when_pressed = led_off
blinkButton.when_pressed = led_blink
fadeButton.when_pressed = led_fade_start

# --- Main loop ---
try:
    while True:
        # Blinking
        if blinking:
            current_time = time()
            if current_time - last_blink_time >= blink_interval:
                led.toggle()
                last_blink_time = current_time

        # Fading (clamped)
        if fading:
            if fade_direction == 1:
                led.value = min(1.0, led.value + fade_step)
                if led.value >= 1.0:
                    fade_direction = -1
            else:
                led.value = max(0.0, led.value - fade_step)
                if led.value <= 0.0:
                    fade_direction = 1
            sleep(fade_delay)
        else:
            sleep(0.1)

except KeyboardInterrupt:
    pass