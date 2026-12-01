# Demonstrate that lists are mutable and ints are not, using aliasing.
x=[1,2,3]
a=x
a.append(4)
print(x)

n=10
m=n
m +=1
print(m)