# 6. Check Positive, Negative or Zero
print("6. Check Positive, Negative or Zero")
num = int(input("Enter a number: "))

if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")

print("\n----------------------\n")

# 7. Largest Among Two Numbers
print("7. Largest Among Two Numbers")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("Largest Number =", a)
else:
    print("Largest Number =", b)

print("\n----------------------\n")

# 8. Largest Among Three Numbers
print("8. Largest Among Three Numbers")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest Number =", a)
elif b >= a and b >= c:
    print("Largest Number =", b)
else:
    print("Largest Number =", c)

print("\n----------------------\n")

# 9. Check Even or Odd
print("9. Check Even or Odd")
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

print("\n----------------------\n")

# 10. Check Leap Year
print("10. Check Leap Year")
year = int(input("Enter a year: "))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")