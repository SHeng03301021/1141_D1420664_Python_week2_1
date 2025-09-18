# practice.py

# 題目 1
print("=== 題目 1: 兩個數字的加減乘除 ===")
a = float(input("請輸入第一個數字: "))
b = float(input("請輸入第二個數字: "))

print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
if b != 0:
    print(f"{a} / {b} = {a / b}")
else:
    print("除數不能為 0！")