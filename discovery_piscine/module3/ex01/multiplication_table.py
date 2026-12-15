#!/usr/bin/python3

num = int(input("Enter a number\n"))

index = 0
while (index < 10):
    result = index * num
    print(f"{index} x {num} = {result}")
    index += 1