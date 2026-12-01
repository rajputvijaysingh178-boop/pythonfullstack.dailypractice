# Take a student's marks (0–100) and print the grade.
# Marks	Grade
# 90–100	A
# 75–89	B
# 60–74	C
# 40–59	D
# Below 40	Fail
marks = int(input("Enter student's marks (0–100): "))

if 90 <= marks <= 100:
    print("Grade A")
elif 75 <= marks < 90:
    print("Grade B")
elif 60 <= marks < 75:
    print("Grade C")
elif 40 <= marks < 60:
    print("Grade D")
elif 0 <= marks < 40:
    print("Fail")
else:
    print("Marks must be between 0 and 100.")