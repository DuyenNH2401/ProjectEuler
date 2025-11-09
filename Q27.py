from math import isqrt

def isprime(n):
    if n < 2:
        return False
    for i in range(2,isqrt(n)+1):
        if n % i == 0:
            return False
    return True

def check_produces(a, b):
    f = lambda x: x**2 + a*x + b
    i = 0
    while True:
        if isprime(f(i)):
            i+=1
        else:return i

if __name__ == '__main__':
    lst_of_prime = [int(i) for i in range(1001) if isprime(i)]
    longest = 0
    current = 0
    lst_of_pair = []
    for b in lst_of_prime:
        for a in range(-1000,1001):
            current = check_produces(a, b)
            if current > longest:
                longest = current
                lst_of_pair.append([longest, (a,b)])

    longest_products = max(lst_of_pair, key= lambda x:x[0])
    print(f"Longest product is {longest_products[0]} and a={longest_products[1][0]}, b={longest_products[1][1]}")