a = float(input("Enter the number 1:  "))
b = float(input("Enter the number 2:  "))
c = float(input("Enter the number 3:  "))

if a >= b and a >= c:
    print(f"Biggest number is: {a}")
elif b >= a and b >= c:
    print(f"Biggest number is: {b}")
else:
    print(f"Biggest number is: {c}")
