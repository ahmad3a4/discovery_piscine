#!/usr/bin/env python3
import sys

result = ""

if len(sys.argv) == 2:
    for char in sys.argv[1]:
        if char == "z":
            result += "z"

if result == "":
    print("none")
else:
    print(result)
