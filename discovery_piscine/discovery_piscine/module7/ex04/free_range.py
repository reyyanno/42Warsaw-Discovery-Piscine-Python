#!/usr/bin/env python3
import sys

if len(sys.argv) != 3:
    print("none")
else:
    try:
        a = int(sys.argv[1])
        b = int(sys.argv[2])

        if a >= b:
            print("none")
        else:
            arr = list(range(a, b + 1))
            print(*arr, sep=" ")
    except:
        print("none")
