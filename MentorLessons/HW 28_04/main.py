from unittest import result

# Task 1
age = int(input("Yasiniz: "))

if age >= 18:
    print("Səs verə bilərsiniz")
else:
    print("Səs vermək üçün hələ çox gəncsiniz")

# Task 2
height = float(input("Uzunluq: "))
width = float(input("En: "))
area = height * width
print(f"Düzbucaqlının sahəsi: {area}")

# Task 3
temp = float(input("Temperature: "))

if temp >= 30:
    print("Hava çox istidir, bol su üçün.")
elif temp >= 15 and temp <= 30:
    print("Hava idealdır, gəzintiyə çıxa bilərsiniz.")
else:
    print("Hava soyuqdur, qalın geyinin.")

# Task 4
number1 = int(input("Eded 1:  "))
number2 = int(input("Eded 2:  "))

if number1 > number2:
    print(f"{number1} daha boyukdur")
elif number1 == number2:
    print("Ədədlər bərabərdir")
else:
    print(f"{number2} daha boyukdur")

# Task 5
a = int(input("Eded 1: "))
b = int(input("Eded 2: "))
operator = input("Operator: ")
if operator == "+":
    print(a + b)
elif operator == "-":
    print(a - b)
elif operator == "*":
    print(a * b)
elif operator == "/":
    print(a / b)

# Task 6
num = int(input("Eded 1: "))
result = num % 2

if result == 0:
    print("Bu ədəd cütdür")
else:
    print("Bu ədəd təkdir")