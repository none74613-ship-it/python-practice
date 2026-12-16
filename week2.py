def main():
    hit(in_number())

def in_number():
    while True:
        n = int(input("whats the v of n: "))
        if n > 0:
            return n
def hit(n):
    for _ in range(n):
        print("hit")

main()