# ---------- Functions ----------
def square(x):
    return x * x


def is_even(x):
    return x % 2 == 0


def average(a, b, c):
    return (a + b + c) / 3


def greet(name):
    return f"Hello {name}!"


# ---------- Menu ----------
print("=== Functions Practice ===")
print("1. Square")
print("2. Even / Odd checker")
print("3. Average of 3 numbers")
print("4. Greet")

choice = input("Choose a program (1/2/3/4): ")

if choice == "1":
    x = float(input("Enter a number: "))
    print(f"Square of {x} is {square(x):.2f}")

elif choice == "2":
    n = int(input("Enter a number: "))
    if is_even(n):
        print(f"{n} is even")
    else:
        print(f"{n} is odd")

elif choice == "3":
    a = float(input("Enter number 1: "))
    b = float(input("Enter number 2: "))
    c = float(input("Enter number 3: "))
    print(f"Average is {average(a, b, c):.2f}")

elif choice == "4":
    name = input("Enter your name: ")
    print(greet(name))

else:
    print("Wrong choice")