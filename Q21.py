from math import isqrt

list_of_amicable = []


def sum_of_divisor(n):
    tong =  0
    for i in range(1, isqrt(n)+1):
        if n % i == 0:
            tong += i
            if n % i != i and i != 1:
                tong += n/i
    return int(tong)

def amicable_check(a):
    d = lambda x: sum_of_divisor(x)
    if a == d(d(a)) and a != d(a):
        list_of_amicable.append(a and d(a))


if __name__ == '__main__':
    for i in range(1,10000):
        amicable_check(i)
    print(sum(list_of_amicable))