"""
Phân tích thừa số nguyên tố của một số và tìm số lớn nhất
"""
from math import isqrt


def sieve(n: int):
    list_of_prime = [True] * int(n+1)
    list_of_prime[0], list_of_prime[1] = False, False
    for i in range(2,isqrt(n)):
        if list_of_prime[i]:
            for j in range(i*i,n,i):
                list_of_prime[j] = False
    return list_of_prime

if __name__ == '__main__':
    n = int(input("Number = "))
    lst = sieve(isqrt(n))
    tmp = 0
    for index, val in enumerate(lst, start = 0):
        if val == True and n % index == 0:
            n //= index
            tmp = index

    print(tmp)