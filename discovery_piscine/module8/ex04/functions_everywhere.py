#!/usr/bin/env python3

import sys


def shrink(text):
    print(text[:8])


def enlarge(text):
    while len(text) < 8:
        text += "Z"
    print(text)


params = sys.argv[1:]

if not params:
    print("none")
else:
    for param in params:
        if len(param) > 8:
            shrink(param)
        elif len(param) < 8:
            enlarge(param)
        else:
            print(param)
