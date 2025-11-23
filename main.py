from pyscript import display

subjects = ["Math", "English", "Science", "Filipino", "Social Studies"]
units = (3, 3, 3, 2, 2)

fname = input("Enter first name: ")
lname = input("Enter last name: ")

grades = []
for subject in subjects:
    while True:
        try:
            grade = float(input(f"Enter grade for {subject}: "))
            grades.append(grade)
            break
        except ValueError:
            print("Please enter a valid number!")

weighted_sum = sum(grade * unit for grade, unit in zip(grades, units))
total_units = sum(units)
gwa = weighted_sum / total_units

print(f"\nStudent: {fname} {lname}")
print(f"General Weighted Average (GWA): {gwa:.2f}\n")
print("Summary of grades:")
for subj, grade, unit in zip(subjects, grades, units):
    print(f"{subj} - Grade: {grade}, Units: {unit}")
