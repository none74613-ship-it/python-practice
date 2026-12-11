age = int(input("Enter the age: "))
if age <=0:
    print("Invalid age")
elif age >= 18:
    print("You are eligible for vote")
else:
    years_left = 18 -age
    if years_left == 1:
        print("you can vote after 1 year")
    else:
        print(f"You can vote after {years_left} years")
