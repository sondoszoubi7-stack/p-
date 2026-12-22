#!/usr/bin/env python3
import  sys

def shrink(text):
    print(text[:8])

def enlarge(text):
    print(text + "z" * (8 - len(text)))

args = sys.argv[1:]

if not args:
    print("none")
else:
    for word in args:
        if len(word) > 8:
            shrink(word)
        elif len(word)< 8:
            enlarge(word)
        else:
            print(word)
