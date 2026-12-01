# Build an electricity billing program using conditional statements.

# Electricity charges
# Units consumed	Rate
# First 100 units	₹5/unit
# Next 100 units	₹7/unit
# Above 200 units	₹10/unit

# Additional conditions:
# - Calculate charges slab-wise (progressively).
# - If the bill exceeds ₹2,000, add a 5% surcharge.
# - If the customer is a senior citizen (age 60 or above), apply a 10% discount after any surcharge.
# - Reject negative electricity units and invalid ages.
units = int(input("Enter electricity units consumed: "))
age = int(input("Enter customer age: "))

if units < 0:
    print("Invalid electricity units")
elif age < 0:
    print("Invalid age")
else:
    if units <= 100:
        bill = units * 5
    elif units <= 200:
        bill = (100 * 5) + ((units - 100) * 7)
    else:
        bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)

    if bill > 2000:
        bill = bill + (bill * 0.05)

    if age >= 60:
        bill = bill - (bill * 0.10)




    print("Final electricity bill: ₹", bill)

