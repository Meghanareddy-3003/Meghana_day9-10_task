# 1. Sum of Two Numbers
print("1. Sum of Two Numbers")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print("Sum =", num1 + num2)

print("\n----------------------\n")

# 2. Area of Rectangle
print("2. Area of Rectangle")
length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))
area = length * breadth
print("Area of Rectangle =", area)

print("\n----------------------\n")

# 3. Simple Interest
print("3. Simple Interest")
principal = float(input("Enter Principal Amount: "))
rate = float(input("Enter Rate of Interest: "))
time = float(input("Enter Time (in years): "))
si = (principal * rate * time) / 100
print("Simple Interest =", si)

print("\n----------------------\n")

# 4. Celsius to Fahrenheit
print("4. Celsius to Fahrenheit")
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print("Temperature in Fahrenheit =", fahrenheit)

print("\n----------------------\n")

# 5. Employee Salary - HRA and DA
print("5. Employee Salary Calculation")
basic_salary = float(input("Enter Basic Salary: "))
hra = basic_salary * 20 / 100
da = basic_salary * 10 / 100
print("HRA =", hra)
print("DA =", da)