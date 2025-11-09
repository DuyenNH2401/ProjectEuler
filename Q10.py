"""
tìm tổng các số nguyên tố dưới 2 triệu

"""
from math import isqrt

prime_list = [True] * (2*10**6+1)

def sieve():
    global prime_list
    prime_list[0], prime_list[1] = False, False
    for i in range(2, isqrt(2*10**6)+1):
        if prime_list[i] == True:
            for j in range(i*i, 2*10**6+1, i):
                prime_list[j] = False

if __name__ == '__main__':
    sieve()
    total_sum = 0
    for num, check in enumerate(prime_list):
        if check == True:
            total_sum +=num
    print(total_sum)