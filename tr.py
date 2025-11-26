n = int(input("Enter the number you want to check "))
g=n

while n > 0:
    digit = g % 10
    m=n//10 

if m >= 0 and digit >= 0:
    print("There are no zeros in the number ")
else:
    print("There are zeros in the number")