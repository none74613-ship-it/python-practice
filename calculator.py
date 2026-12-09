print("simple calculator")

num1 = float(input("enter first number"))
num2 = float(input("enter second number"))
op = input("choose operation(+,-,*,/,%):")

if op =="+":
    print("answer",num1 + num2)
elif op == "-":
    print("answer",num1 - num2)
elif op == "*":
    print("answer",num1 * num2)
elif op == "/":
    if num2 == 0:
        print("you can't divide by zero")
    else:
        print("answer",num1 / num2)
elif op == "%":
    if num2 == 0:
        print("you can't divide by zero")
    else:
        print("answer",num1 % num2)
else:
    print("wrong operation")


