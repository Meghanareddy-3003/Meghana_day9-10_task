# ==============================
# 1. Create file and store 5 names
# ==============================
print("1. Create File and Store Names")

file = open("student.txt", "w")

for i in range(5):
    name = input(f"Enter student name {i+1}: ")
    file.write(name + "\n")

file.close()


# ==============================
# 2. Read entire file
# ==============================
print("\n2. Read File Content")

file = open("student.txt", "r")
data = file.read()
print(data)
file.close()


# ==============================
# 3. Count characters
# ==============================
print("\n3. Count Characters")

file = open("student.txt", "r")
data = file.read()
print("Characters =", len(data))
file.close()


# ==============================
# 4. Count lines
# ==============================
print("\n4. Count Lines")

file = open("student.txt", "r")
lines = file.readlines()
print("Lines =", len(lines))
file.close()


# ==============================
# 5. Count words
# ==============================
print("\n5. Count Words")

file = open("student.txt", "r")
data = file.read()
words = data.split()
print("Words =", len(words))
file.close()


# ==============================
# 6. Read line by line
# ==============================
print("\n6. Read Line by Line")

file = open("student.txt", "r")
while True:
    line = file.readline()
    if line == "":
        break
    print(line.strip())
file.close()


# ==============================
# 7. Append data
# ==============================
print("\n7. Append Data")

file = open("student.txt", "a")

for i in range(3):
    name = input(f"Enter new student {i+1}: ")
    file.write(name + "\n")

file.close()


# ==============================
# 8. Search a word
# ==============================
print("\n8. Search Word")

file = open("student.txt", "r")
data = file.read()

word = input("Enter word to search: ")

if word in data:
    print("Word Found")
else:
    print("Word Not Found")

file.close()


# ==============================
# 9. Count vowels in file
# ==============================
print("\n9. Count Vowels")

file = open("student.txt", "r")
data = file.read()

vowels = "aeiouAEIOU"
count = 0

for ch in data:
    if ch in vowels:
        count += 1

print("Vowels =", count)
file.close()


# ==============================
# 10. Uppercase & Lowercase count
# ==============================
print("\n10. Uppercase & Lowercase")

file = open("student.txt", "r")
data = file.read()

upper = 0
lower = 0

for ch in data:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1

print("Uppercase =", upper)
print("Lowercase =", lower)

file.close()


# ==============================
# 11. Longest line
# ==============================
print("\n11. Longest Line")

file = open("student.txt", "r")
lines = file.readlines()

longest = max(lines, key=len)
print("Longest Line:", longest.strip())

file.close()


# ==============================
# 12. Copy file
# ==============================
print("\n12. Copy File Content")

source = open("student.txt", "r")
dest = open("copy.txt", "w")

dest.write(source.read())

source.close()
dest.close()

print("File copied successfully")


# ==============================
# 13. Replace word
# ==============================
print("\n13. Replace Word")

file = open("student.txt", "r")
data = file.read()

data = data.replace("Python", "Programming")

file = open("student.txt", "w")
file.write(data)
file.close()

print("Replacement Done")


# ==============================
# 14. Store marks and filter
# ==============================
print("\n14. Store & Filter Marks")

file = open("marks.txt", "w")

for i in range(3):
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")
    file.write(name + "," + marks + "\n")

file.close()

file = open("marks.txt", "r")

print("Students scoring > 75:")
for line in file:
    name, marks = line.split(",")
    if int(marks) > 75:
        print(name)

file.close()


# ==============================
# 15. Binary file (pickle)
# ==============================
import pickle

print("\n15. Binary File (Employee Records)")

employees = [
    {"id": 1, "name": "Asha"},
    {"id": 2, "name": "Ravi"},
    {"id": 3, "name": "Kiran"}
]

file = open("emp.dat", "wb")
pickle.dump(employees, file)
file.close()

file = open("emp.dat", "rb")
data = pickle.load(file)

search_id = int(input("Enter Emp ID to search: "))

found = False
for emp in data:
    if emp["id"] == search_id:
        print("Employee Found:", emp["name"])
        found = True

if not found:
    print("Not Found")

file.close()


# ==============================
# 16. Count blank lines
# ==============================
print("\n16. Blank Lines Count")

file = open("student.txt", "r")

count = 0
for line in file:
    if line.strip() == "":
        count += 1

print("Blank Lines =", count)

file.close()


# ==============================
# 17. Digits, Alphabets, Special chars
# ==============================
print("\n17. Character Types")

file = open("student.txt", "r")
data = file.read()

digits = letters = special = 0

for ch in data:
    if ch.isdigit():
        digits += 1
    elif ch.isalpha():
        letters += 1
    else:
        special += 1

print("Digits =", digits)
print("Letters =", letters)
print("Special Characters =", special)

file.close()


# ==============================
# 18. Lines starting with vowel
# ==============================
print("\n18. Lines starting with vowel")

file = open("student.txt", "r")

for line in file:
    if line.strip() and line.strip()[0].lower() in "aeiou":
        print(line.strip())

file.close()


# ==============================
# 19. Word frequency
# ==============================
print("\n19. Word Frequency")

file = open("student.txt", "r")
data = file.read().lower()

word = input("Enter word: ")

print("Frequency =", data.split().count(word))

file.close()


# ==============================
# 20. Student Result File (Topper)
# ==============================
print("\n20. Student Result Topper")

file = open("result.txt", "w")

for i in range(3):
    name = input("Enter Name: ")
    p = int(input("Physics: "))
    c = int(input("Chemistry: "))
    m = int(input("Maths: "))

    file.write(f"{name},{p},{c},{m}\n")

file.close()

file = open("result.txt", "r")

topper = ""
max_total = 0

for line in file:
    name, p, c, m = line.split(",")
    total = int(p) + int(c) + int(m)

    if total > max_total:
        max_total = total
        topper = name

print("Topper =", topper)
print("Total Marks =", max_total)

file.close()