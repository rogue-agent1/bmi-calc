#!/usr/bin/env python3
"""bmi_calc - Calculate Body Mass Index."""
import sys
def bmi(weight_kg, height_m):
    b = weight_kg / (height_m ** 2)
    if b < 18.5: cat = "Underweight"
    elif b < 25: cat = "Normal"
    elif b < 30: cat = "Overweight"
    else: cat = "Obese"
    return b, cat
if __name__ == "__main__":
    if len(sys.argv) < 3: print("Usage: bmi_calc <weight_kg> <height_m>"); sys.exit(1)
    b, c = bmi(float(sys.argv[1]), float(sys.argv[2]))
    print(f"BMI: {b:.1f} ({c})")
