# Write a grade calculator: 90+ is A, 80+ is B, 70+ is C, otherwise F.
marks=int(input("enter the marks :"))
if marks >90:
    print("grade is A")
elif marks > 80:
    print("grade is B")
elif marks > 70:
    print("grade is C")
else:
    print("grade is f")