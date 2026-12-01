# Question 3: Leap Year Checker
# Medium

# Write a program that checks whether a given year is a leap year.

# Rules:
# - Divisible by 400 → Leap year
# - Divisible by 100 but not 400 → Not a leap year
# - Divisible by 4 but not 100 → Leap year
# - Otherwise → Not a leap year
year = int(input("enter the year "))

if year %400 ==0:
    print("lear year")
elif year %100 ==0:
    print("not leap year")
elif year %4 ==0:
    print("leap year")
else:
    print("not a leap year")
    