# 26. Reverse a Number
print("26. Reverse a Number")
num = int(input("Enter a number: "))
reverse = int(str(num)[::-1])
print("Reversed Number =", reverse)

print("\n----------------------\n")

# 27. Check Palindrome Number
print("27. Check Palindrome Number")
num = int(input("Enter a number: "))
if str(num) == str(num)[::-1]:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")

print("\n----------------------\n")

# 28. Count Digits in a Number
print("28. Count Digits in a Number")
num = input("Enter a number: ")
print("Number of Digits =", len(num))

print("\n----------------------\n")

# 29. Sum of Digits of a Number
print("29. Sum of Digits")
num = input("Enter a number: ")
sum_digits = 0

for digit in num:
    sum_digits += int(digit)

print("Sum of Digits =", sum_digits)

print("\n----------------------\n")

# 30. Fibonacci Series
print("30. Fibonacci Series")
n = int(input("Enter number of terms: "))

a, b = 0, 1
print("Fibonacci Series:")

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

print("\n\n----------------------\n")

# 31. Check Prime Number
print("31. Check Prime Number")
num = int(input("Enter a number: "))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("Not a Prime Number")
            break
    else:
        print("Prime Number")
else:
    print("Not a Prime Number")

print("\n----------------------\n")

# 32. Print Prime Numbers from 1 to 100
print("32. Prime Numbers from 1 to 100")

for num in range(2, 101):
    prime = True
    for i in range(2, num):
        if num % i == 0:
            prime = False
            break

    if prime:
        print(num, end=" ")

print("\n\n----------------------\n")

# 33. Count Vowels in a String
print("33. Count Vowels")
text = input("Enter a string: ")

count = 0
for ch in text.lower():
    if ch in "aeiou":
        count += 1

print("Number of Vowels =", count)

print("\n----------------------\n")

# 34. Reverse a String
print("34. Reverse a String")
text = input("Enter a string: ")

print("Reversed String =", text[::-1])

print("\n----------------------\n")

# 35. Frequency of Each Character
print("35. Character Frequency")
text = input("Enter a string: ")

freq = {}

for ch in text:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

print("Character Frequencies:")
for key, value in freq.items():
    print(key, ":", value)