from machine import Pin, I2C
from color_sensor import ColorSensor
import time

# Initialize I2C and sensor
i2c = I2C(1, sda=Pin(2), scl=Pin(3), freq=100000)
sensor = ColorSensor(i2c)

print("Color Sensor Example Script")
print("=" * 30)

# Optional: Calibrate white detection
# Uncomment the following lines and place sensor over white surface when prompted
# print("\nCalibrating white detection...")
# sensor.calibrate_white()

print("\nTaking color readings...")

# Single color reading (updated to handle new return format)
color, confidence, (r, g, b, c) = sensor.get_color()
print(f"\nDetected color: {color}")
print(f"Confidence: {confidence:.2f}")
print(f"Raw values - R: {r}, G: {g}, B: {b}, C: {c}")

# Get normalized values
r_norm, g_norm, b_norm, clear = sensor.get_normalized_values()
print(f"Normalized ratios - R: {r_norm:.1f}, G: {g_norm:.1f}, B: {b_norm:.1f}")

# Continuous reading loop
print("\nContinuous color detection (Ctrl+C to stop):")
print("Color       Conf  R     G     B     Clear")
print("-" * 42)

try:
    while True:
        color, confidence, (r, g, b, c) = sensor.get_color()
        
        # Format output for easy reading (MicroPython compatible)
        color_str = (color + "           ")[:11]  # Pad to 11 chars, truncate if longer
        conf_str = ("{:.2f}".format(confidence) + "     ")[:5]  # Pad to 5 chars
        r_str = (str(r) + "     ")[:5]  # Pad to 5 chars
        g_str = (str(g) + "     ")[:5]  # Pad to 5 chars
        b_str = (str(b) + "     ")[:5]  # Pad to 5 chars
        c_str = str(c)
        
        print("{} {} {} {} {} {}".format(color_str, conf_str, r_str, g_str, b_str, c_str))
        
        time.sleep(0.5)
        
except KeyboardInterrupt:
    print("\nStopped by user")

# Optional: Detailed analysis for debugging
print("\nDetailed analysis of last reading:")
analysis = sensor.get_detailed_analysis()
for key, value in analysis.items():
    if isinstance(value, dict):
        print("{}:".format(key))
        for sub_key, sub_value in value.items():
            print("  {}: {}".format(sub_key, sub_value))
    else:
        print("{}: {}".format(key, value))

print("\nExample complete!")