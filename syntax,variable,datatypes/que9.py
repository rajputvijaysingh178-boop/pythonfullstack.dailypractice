import math
from fractions import Fraction

a = float(input("Enter the first decimal: "))
b = float(input("Enter the second decimal: "))

print("Are they nearly equal?", math.isclose(a, b))

x = Fraction(input("Enter a fraction (like 1/3): "))
y = Fraction(input("Enter another fraction (like 1/6): "))

print("Exact sum:", x + y)