# 21. Create a list of 10 numbers and print all elements
print("21. List of 10 Numbers")
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

print("List Elements:")
for num in numbers:
    print(num, end=" ")

print("\n\n----------------------\n")

# 22. Find largest element in a list
print("22. Largest Element in List")
largest = max(numbers)
print("Largest Element =", largest)

print("\n----------------------\n")

# 23. Calculate sum of all elements in a list
print("23. Sum of All Elements")
total = sum(numbers)
print("Sum =", total)

print("\n----------------------\n")

# 24. Count even numbers in a list
print("24. Count Even Numbers")
count = 0

for num in numbers:
    if num % 2 == 0:
        count += 1

print("Number of Even Elements =", count)

print("\n----------------------\n")

# 25. Remove duplicate elements using set
print("25. Remove Duplicates Using Set")
list_with_duplicates = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7]

print("Original List =", list_with_duplicates)

unique_list = list(set(list_with_duplicates))

print("List After Removing Duplicates =", unique_list)