def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"


# Store student data
students = {
    "Manjunath": [94, 97, 92],
    "Rahul": [70, 65, 80],
    "Sneha": [95, 88, 90],
    "Anjali": [60, 72, 68],
    "Kiran": [50, 55, 58]
}

averages = {}

# Calculate averages and grades
for name, marks in students.items():
    avg = sum(marks) / len(marks)
    averages[name] = avg
    grade = calculate_grade(avg)
    print(f"{name} - Average: {avg:.2f}, Grade: {grade}")

# Find topper
topper = max(averages, key=averages.get) 
print("\nTopper:", topper, f"with {averages[topper]:.2f}")

# Class average
class_avg = sum(averages.values()) / len(averages)
print("Class Average:", round(class_avg, 2))




"""
output:
Manjunath - Average: 94.33, Grade: A
Rahul - Average: 71.67, Grade: C
Sneha - Average: 91.00, Grade: A
Anjali - Average: 66.67, Grade: C
Kiran - Average: 54.33, Grade: D

Topper: Manjunath with 94.33
Class Average: 75.6
"""