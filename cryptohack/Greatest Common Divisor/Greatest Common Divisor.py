a = 5
b = 8

def gcd(int1: int, int2: int):
    # I used a recursive algorithm
    # Condition: a>=b>0
    if int1 < int2:
        a = int2
        b = int1
    else:
        a = int1
        b = int2

    if a % b == 0:
        print("b: ", b)
    else:
        r = a % b
        gcd(b, r)
    print("r: ", r)

gcd(a, b)