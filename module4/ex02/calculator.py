#!/usr/bin/env python3
def clean_num(n):
    return int(n) if isinstance (n, float) and n.is_integer() else n
first = float(input("Give me the first number: "))
second = float(input("Give me the second number: "))
print("Thank you!")
print(f"{clean_num(first)} + {clean_num(second)} = {clean_num(first + second)}")
print(f"{clean_num(first)} - {clean_num(second)} = {clean_num(first - second)}")
if second!=0:
    print(f"{clean_num(first)} / {clean_num(second)} = {clean_num(first / second)}")
else :
    print(f"{clean_num(first)} / {clean_num(second)} = {clean_num(undefined)}")
print(f"{clean_num(first)} * {clean_num(second)} = {clean_num(first * second)}")