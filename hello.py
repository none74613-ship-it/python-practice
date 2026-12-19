def main():
    x = get_int()
    print(f"{x} is an integer ")
def get_int():
    while True:
        try:
            x = int(input("whats the value of x? "))
        except ValueError:
            print("x is not an integer")
        else:
             return x
    
main()