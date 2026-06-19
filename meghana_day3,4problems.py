# 11. Print numbers from 1 to 100
print("11. Numbers from 1 to 100")
for i in range(1, 101):
    print(i, end=" ")

print("\n\n----------------------\n")

# 12. Print even numbers between 1 and 100
print("12. Even Numbers from 1 to 100")
for i in range(2, 101, 2):
    print(i, end=" ")

print("\n\n----------------------\n")

# 13. Sum of first N natural numbers
print("13. Sum of First N Natural Numbers")
n = int(input("Enter N: "))
sum_n = n * (n + 1) // 2
print("Sum =", sum_n)

print("\n----------------------\n")

# 14. Multiplication Table
print("14. Multiplication Table")
num = int(input("Enter a number: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)

print("\n----------------------\n")

# 15. Factorial of a Number
print("15. Factorial of a Number")
n = int(input("Enter a number: "))
fact = 1
for i in range(1, n + 1):
    fact *= i
print("Factorial =", fact)

print("\n----------------------\n")

# 16. Function to find square of a number
print("16.Function to find square of a number ")
def square(num):
    return num * num

num = int(input("Enter a number for square: "))
print("Square =", square(num))

print("\n----------------------\n")

# 17. Function to find maximum of two numbers
print("17.Function to find maximum of two numbers")
def maximum(a, b):
    if a > b:
        return a
    return b

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Maximum =", maximum(a, b))

print("\n----------------------\n")

# 18. Function to calculate simple interest
print("18.Function to calculate simple interest")
def simple_interest(p, r, t):
    return (p * r * t) / 100

p = float(input("Enter Principal: "))
r = float(input("Enter Rate: "))
t = float(input("Enter Time: "))
print("Simple Interest =", simple_interest(p, r, t))

print("\n----------------------\n")

# 19. Function to check even or odd
print("19. Function to check even or odd")
def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    return "Odd"

num = int(input("Enter a number: "))
print(check_even_odd(num))

print("\n----------------------\n")

# 20. Function to calculate area of a circle
print("20. Function to calculate area of a circle")
def area_circle(radius):
    return 3.14 * radius * radius

radius = float(input("Enter radius: "))
print("Area of Circle =", area_circle(radius))