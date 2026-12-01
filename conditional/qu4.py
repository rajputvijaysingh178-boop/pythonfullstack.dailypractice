# Question 4: ATM Withdrawal System
# Hard

# Create a simple ATM program.

# Starting balance: ₹10,000.

# Ask the user for a PIN and withdrawal amount.

# Conditions:
# - Correct PIN is 1234.
# - If the PIN is wrong, print "Invalid PIN".
# - Withdrawal amount must be positive.
# - Withdrawal must be a multiple of ₹100.
# - If the amount exceeds the balance, print "Insufficient balance".
# - Otherwise, deduct the amount and display the remaining balance.
# Example:
# Enter PIN: 1234
# Enter amount: 2500

# Withdrawal successful!
# Remaining balance: 7500

balance = 10000
pin=1234

correct_pin=int(input("enter correct"))

withdrawl_amount=int(input("enter withdrawl amount"))
if pin != correct_pin:
    print("invalid pin")
elif withdrawl_amount<=0:
    print("withdrawl is positive and can be deducted")
elif withdrawl_amount % 100 != 0:
    print("Withdrawal amount must be a multiple of ₹100")
elif withdrawl_amount > balance:
    print("insufficient balance")
else:
    balance = balance - withdrawl_amount
    print("Withdrawal successful!")
    print("Remaining balance:", balance)