#!/usr/bin/env python3
from gpiozero import PWMLED, Button
from time import sleep, time

# Set up the PWMLED and buttons
led = PWMLED(17)  # Use PWMLED for smooth brightness control
onButton = Button(2)  # Pin for on Button
offButton = Button(3)  # Pin for off Button 
blinkButton = Button(4)  # Pin for blink Button
fadeButton = Button(5)  # Pin for fade Button

# Define button actions
blinking = False  # Track whether the LED is blinking
last_blink_time = 0  # To track the timing of blinking
blink_interval = 0.5  # How fast the LED blinks (0.5 seconds)
fading = False  # Track whether the LED is fading
fade_direction = 1  # 1 for fading in, -1 for fading out

# off button turns the LED off and stops blinking/fading
def led_off():
    global blinking, fading
    led.off()  # Turn off the LED
    blinking = False  # Stop blinking
    fading = False  # Stop fading
    print("LED is OFF")

# on button turns the LED on
def led_on():
    global blinking, fading
    led.on()  # Turn on the LED
    blinking = False  # Stop blinking
    fading = False  # Stop fading
    print("LED is ON")

# blink button starts blinking when pressed once
def led_blink():
    global blinking, last_blink_time
    if blinkButton.is_pressed and not blinking:
        blinking = True
        print("Blinking started")
        last_blink_time = time()  # Start blinking at this moment

# fade button makes the LED fade in and out
def led_fade():
    global fading, fade_direction
    # Check if the fadeButton is pressed and start fading
    if fadeButton.is_pressed and not fading:
        fading = True
        print("LED is fading in and out...")

    # Perform continuous fade
    if fading:
        # Fade in (brighten) or fade out (dim)
        if fade_direction == 1:
            led.value += 0.05  # Increase brightness faster (larger step)
            if led.value >= 1.0:  # If the LED is fully bright, start fading out
                fade_direction = -1
        elif fade_direction == -1:
            led.value -= 0.05  # Decrease brightness faster (larger step)
            if led.value <= 0.0:  # If the LED is completely off, start fading in
                fade_direction = 1

        sleep(0.05)  # Short delay for smoother transition

# Monitor button presses in a loop
try:
    while True:
        # Handle the onButton press
        if onButton.is_pressed and not led_on.last_state:
            led_on.last_state = True
            led_on()  # Turn on the LED
        elif not onButton.is_pressed:
            led_on.last_state = False
        
        # Handle the offButton press (immediately turn off the LED)
        if offButton.is_pressed:
            led_off()  # Turn off the LED immediately if offButton is pressed
        
        # Check if the blinkButton is pressed and start blinking
        led_blink()

        # Keep blinking if needed
        if blinking:
            current_time = time()  # Get the current time
            if current_time - last_blink_time >= blink_interval:
                led.toggle()  # Toggle LED (turn on if off, and off if on)
                last_blink_time = current_time  # Update the last blink time

        # Trigger the fade functionality if the fade button is pressed
        led_fade()

        sleep(0.1)  # Small delay to prevent excessive CPU usage

except KeyboardInterrupt:
    pass  # Gracefully exit on Ctrl+C