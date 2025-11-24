#!/usr/bin/env python3
import sys

if len(sys.argv) != 2:
    print("none")
    exit()

param = sys.argv[1]

user_input = input("what was the parameter")

if user_input == param:
    print("good jobb")
else:
    print("nope, sorry..")
