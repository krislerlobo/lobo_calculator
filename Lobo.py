def grade_calculator(grades):
    # Add all grades and divide by how many subjects
    average = sum(grades) / len(grades)
    status = "Passed" if average >= 75 else "Failed"
    return (average, status)


# List of all subjects
subjects = [
    "GameDev",
    "P.E",
    "Rizal",
    "WebDev",
    "Net1",
    "SOSCI102",
    "SOSCI103",
    "AppDev"
]

# Empty list to store all grades
grades = []

# Loop through each subject and ask for input
for subject in subjects:
    grade = float(input(f"Enter grade for {subject}: "))

    # Add grade to the list
    grades.append(grade)

# Call the function to calculate results
average, status = grade_calculator(grades)

# Print a blank line for cleaner output
print("\n--- Results ---")

# Display each subject with its grade
for i in range(len(subjects)):
    print(f"{subjects[i]}: {grades[i]}")

# Show final average
print(f"\nAverage: {average:.2f}")

# Show pass/fail status
print("Status:", status)