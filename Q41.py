from math import isqrt


def main():
    num = 7800000
    while True:
        if pandigital(num) and isprime(num):
            break
        print(num)
        num -= 1
    print(num)

def pandigital(n):
    check = [False] * 10
    for i in str(n):
        if i == "0":
            return False
        if check[int(i)] == False:
            check[int(i)] = True
        else:
            return False
    return True

def isprime(n):
    for i in range(2, isqrt(n)+1):
        if n % i == 0:
            return False
    return True

if __name__ == "__main__":
    main()
