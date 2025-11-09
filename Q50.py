from math import isqrt

n = 10**6
prime_lst = [True]*n

def main():
    lst_res = []
    sieve_of_eratosthenes()
    total = solve()
    print(total)

def solve():
    total = 0
    tmp = 0
    primes = []
    for i in range(2, n):
        if prime_lst[i]:
            primes.append(i)

    for prime in primes:
        total += prime
        print(total)
        if total + prime > 1000000:
            return total

def sieve_of_eratosthenes():
     prime_lst[0] = prime_lst[1] = False
     for i in range(2,isqrt(n)+1):
         if prime_lst[i]:
             for j in range(i*i, n, i):
                 prime_lst[j] = False

if __name__ == '__main__':
    main()