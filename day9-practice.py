# Day 9 - Python Practice
# Student Python Practice Programs

print("Welcome to Python Practice!")

# 1. Get student details
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# 2. Calculate marks
marks = []

for i in range(3):
    mark = int(input(f"Enter subject {i + 1} marks: "))
    marks.append(mark)

# 3. Calculate average
average = sum(marks) / len(marks)

# 4. Display results
print("\n--- Student Report ---")
print("Name:", name)
print("Age:", age)
print("Marks:", marks)
print("Total:", sum(marks))
print("Average:", round(average, 2))

# 5. Check result
if average >= 40:
    print("Result: Pass")
else:
    print("Result: Fail")