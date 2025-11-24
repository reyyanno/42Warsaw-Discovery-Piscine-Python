#!/usr/bin/env python3

number1 = int(input("enter the first number: "))
number2 = int(input("enter the second number: "))

result= number1 * number2
print(f"{number1} x {number2} = {result}")

if result > 0:
   print ("the result is positive.")
elif result < 0:
   print ("the result is negative.")
else:
   print ("the result is zero.")
