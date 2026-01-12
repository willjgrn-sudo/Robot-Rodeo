from PicoRobotics import KitronikPicoRobotics
from machine import Pin
import time

# Initialize hardware
board = KitronikPicoRobotics()

# Button setup - Bumper switches
front_button = Pin(17, Pin.IN, Pin.PULL_UP)  # Button 2 - Front bumper
rear_button = Pin(16, Pin.IN, Pin.PULL_UP)   # Button 1 - Rear bumper

# Encoder setup (requires 5V power)
LEFT_ENCODER = Pin(22, Pin.IN, Pin.PULL_UP)
RIGHT_ENCODER = Pin(10, Pin.IN, Pin.PULL_UP)

# Counter variables
left_ticks = 0
right_ticks = 0

# Interrupt handler functions
def left_tick_handler(pin):
    global left_ticks
    left_ticks += 1

def right_tick_handler(pin):
    global right_ticks
    right_ticks += 1

# Set up interrupts
LEFT_ENCODER.irq(trigger=Pin.IRQ_FALLING, handler=left_tick_handler)
RIGHT_ENCODER.irq(trigger=Pin.IRQ_FALLING, handler=right_tick_handler)

# Function to reset counters
def reset_ticks():
    global left_ticks, right_ticks
    left_ticks = 0
    right_ticks = 0

# Motor control parameters
SPEED = 35  # Motor speed (0-100%)

print("Autonomous Bumper Robot Starting...")
print("Front bumper: GP17 | Rear bumper: GP16")
print()
time.sleep(2)

# Main autonomous loop
while True:
    # Drive forward until front bumper is hit
    print("Driving FORWARD...")
    reset_ticks()
    
    board.motorOn(1, "f", SPEED)
    board.motorOn(2, "f", SPEED)
    
    # Wait until front button is pressed (goes LOW when pressed)
    while front_button.value() == 1:
        time.sleep(0.01)
    
    # Stop motors
    board.motorOff(1)
    board.motorOff(2)
    
    print(f"Front bumper hit! Ticks - L:{left_ticks} R:{right_ticks}")
    time.sleep(0.5)  # Brief pause
    
    # Drive backward until rear bumper is hit
    print("Driving BACKWARD...")
    reset_ticks()
    
    board.motorOn(1, "r", SPEED)
    board.motorOn(2, "r", SPEED)
    
    # Wait until rear button is pressed (goes LOW when pressed)
    while rear_button.value() == 1:
        time.sleep(0.01)
    
    # Stop motors
    board.motorOff(1)
    board.motorOff(2)
    
    print(f"Rear bumper hit! Ticks - L:{left_ticks} R:{right_ticks}")
    time.sleep(0.5)  # Brief pause
    
    # Loop continues - robot will drive forward again