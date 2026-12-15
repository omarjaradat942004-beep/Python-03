#!/usr/bin/python3


index = 0
while (index <= 10):
    print(f"Table of {index}: ", end="")
    index2 = 0
    while (index2 <= 10):
        print(index * index2, end=" ")
        index2 += 1
    print()
    index += 1

