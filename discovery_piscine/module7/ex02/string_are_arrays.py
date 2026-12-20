#!/usr/bin/env python3
import sys 
if len(sys.argv) < 2:
    print("none")
else:
    found = False
    for arg in sys.argv[1:]:
        for ch in arg :
            if ch=="z":
              print("z")
              found = True
    if not found:
        print("none")          