"""
tìm số nguyên tố thứ 10001
"""
from math import isqrt
lst = lst = [True] * (10**6 + 1)

def sieve(n = 10**6):
    global lst
    lst[0], lst[1] = False, False
    for i in range(2, isqrt(n)):
        if lst[i] == True:
            for j in range(i*i,n+1,i):
                lst[j] = False


if __name__ == '__main__':
    sieve()
    prime_list = []
    n = int(input("Place?: "))
    for index, value in enumerate(lst):
        if value == True:
            prime_list.append(index)

    print(f"Prime number place {n} is {prime_list[n - 1]}")