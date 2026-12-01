# Ask the user to enter numbers until they enter 0. Use continue to ignore negative numbers, and calculate and print the sum of the positive numbers entered.
total = 0

while True:
    number = int(input("Enter a number (0 to stop): "))

    if number == 0:
        break
    if number < 0:
        continue

    total += number

print("Sum:", total)