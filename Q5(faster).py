from math import gcd

def lcm(a, b):
    return a*b // gcd(a, b)

def multiple(n):
    multi = 1
    for i in range(2, n + 1):
        multi = lcm(multi, i)
    return multi

if __name__ == "__main__":
    n = 20
    multi = multiple(n)
    print(multi)