#!/usr/bin/env python3

n = int(input("enter a number less than 25: "))
if n >  25:
   print ("opss error!")
else:
   while n <= 25:
         print (f"inside the loop, my variable is  {n} ")
         n += 1

