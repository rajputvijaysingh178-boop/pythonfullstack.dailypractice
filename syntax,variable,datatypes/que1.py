# . Swap two variables holding different types and print their new types.
a,b=5,"hi"
a,b=b,a 
print(type(a))
print(type(b))
