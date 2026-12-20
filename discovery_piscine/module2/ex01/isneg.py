#!/usr/bin/env python3
"""Ask the user for a number and tell them whether it is negative or positive."""

number = float(input("Enter a number: "))

if number < 0:
    print("This number is negative.")
elif number > 0:
    print("This number is positive.")
else:
    print("This number is both positive and negative.")
