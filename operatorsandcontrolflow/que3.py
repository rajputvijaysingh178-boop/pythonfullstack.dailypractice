# Print 1 to 20, skip multiples of 3, and stop completely after 15.
for i in range(1,21):
    if i>15:
        break
    if i%3==0:
        continue  
    print(i)
    