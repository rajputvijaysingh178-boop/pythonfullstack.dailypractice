# Use for ... else to find the first number in a list divisible by 7, with a message if none exists
a=[2,3,7,5,67,44,49,23,70]
for n in a:
    if n%7==0:
        print("found",n)
        break
else:
    print("no divisible of 7")