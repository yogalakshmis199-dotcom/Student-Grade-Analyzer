print("================================")
print("     STUDENT GRADE ANALYZER")
print("================================")

# Student Details
name = input("Enter Student Name: ")

# Subject Marks
print("\nEnter Subject Marks")

# Function for Validating Marks
def get_marks(subject):
    while True:
        try:
            marks = int(input(f"{subject}: "))

            if 0 <= marks <= 100:
                return marks
            else:
                print("Enter marks between 0 and 100!")

        except ValueError:
            print("Please enter numbers only!")


# Subject Marks
python = get_marks("Python")
java = get_marks("Java")
maths = get_marks("Maths")
english = get_marks("English")
science = get_marks("Science")

print("\nMarks entered successfully!")
# Total Marks Calculation
total = python + java + maths + english + science

# Average Calculation
average = total / 5

# Display Results
print("\n========== MARKS SUMMARY ==========")

print("Student Name:", name)
print("Total Marks:", total, "/ 500")
print("Average Marks:", average)

print("===================================")
# Grade Calculation
if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"

# Pass or Fail
if python >= 35 and java >= 35 and maths >= 35 and english >= 35 and science >= 35:
    result = "PASS"
else:
    result = "FAIL"

# Performance Remarks
if average >= 90:
    remarks = "Excellent Performance!"
elif average >= 80:
    remarks = "Very Good Performance!"
elif average >= 70:
    remarks = "Good Performance!"
elif average >= 60:
    remarks = "Average Performance!"
else:
    remarks = "Needs Improvement!"

# Final Student Performance Report

print("\n")
print("=" * 45)
print("       STUDENT PERFORMANCE REPORT")
print("=" * 45)

print("Student Name :", name)

print("-" * 45)
print("SUBJECT-WISE MARKS")
print("-" * 45)

print("Python       :", python)
print("Java         :", java)
print("Maths        :", maths)
print("English      :", english)
print("Science      :", science)

print("-" * 45)
print("Total Marks  :", total, "/ 500")
print("Average      :", average, "%")
print("Grade        :", grade)
print("Result       :", result)

print("-" * 45)
print("Remarks      :", remarks)
print("=" * 45)
print("       THANK YOU!")
print("=" * 45)

print("\n========== FINAL RESULT ==========")
print("Student Name:", name)
print("Total Marks:", total, "/ 500")
print("Average:", average)
print("Grade:", grade)
print("Result:", result)
print("==================================")