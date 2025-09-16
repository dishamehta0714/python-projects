


marks = [56, 78, 98, 45, 67, 89 , 33 , 45 , 67 ,9 ,90 ,35 ,76 , 59, 62, 88, 95, 84, 49, 37, 92, 65, 77]

# Pass mark
pass_mark = 40

# Step-by-step calculations
total_students = len(marks)
highest = max(marks)
lowest = min(marks)
average = sum(marks) / total_students

# Passed and Failed
passed = 0
for mark in marks:
    if mark >= pass_mark:
        passed += 1
failed = total_students - passed
pass_percentage = (passed / total_students) * 100

# Sorted Marks
sorted_marks = sorted(marks)

# Grade counts
grade_counts = {'A': 0, 'B': 0, 'C': 0, 'D': 0}
for mark in marks:
    if mark >= 90:
        grade_counts['A'] += 1
    elif mark >= 80:
        grade_counts['B'] += 1
    elif mark >= 70:
        grade_counts['C'] += 1
    else:
        grade_counts['D'] += 1

# Output
print("Total Students:", total_students)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Average Marks:", round(average, 1))
print("Passed:", passed)
print("Failed:", failed)
print(f"Pass Percentage: {pass_percentage:.1f}%")
print("Sorted Marks:", sorted_marks)

# Print grades
for grade in sorted(grade_counts.keys()):
    print(f"Grade {grade}: {grade_counts[grade]} Students")
