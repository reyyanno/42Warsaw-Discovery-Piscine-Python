#!/usr/bin/env python3

arr = [2, 8, 9, 48, 8, 22, -12, 2]

new_arr = []
for n in arr:
    if n > 5:
        new_arr.append(n + 2)

unique= set(new_arr)

print(arr)
print(unique)
