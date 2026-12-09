name = input("enter your name: ")
age = int(input("enter your age: "))

if age < 0:
    print("invalid age")
elif age < 13:
    print(f"{name}, you are a child")
elif age < 20:
    print(f"{name}, you are a teenager")
elif age < 60:
    print(f"{name}, you are an adult")
else:
    print(f"{name}, you are a senior citizen")
