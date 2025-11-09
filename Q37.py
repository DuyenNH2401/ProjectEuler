from math import isqrt

n =  (10 ** 7)
sieve_list = [True] * (n + 1)


def sieve_eratosthenes():
    global sieve_list

    sieve_list[0] = sieve_list[1] = False

    for i in range(2, isqrt(n) + 1):
        if sieve_list[i]:
            for j in range(i * i, n, i):
                sieve_list[j] = False

def solve(n):

    # right to left
    tmp = n
    tmp2 = n
    while tmp != 0:
        tmp //= 10
        if not sieve_list[tmp] and tmp != 0:
            return False

    # left to right
    while tmp2 != 0:
        length = 10**(len(str(tmp2))-1)
        tmp2 = tmp2 % length
        if not sieve_list[tmp2] and tmp2 != 0:
            return False

    return True

if __name__ == '__main__':
    sieve_eratosthenes()
    current = 11
    cnt = 0
    tong = 0
    while cnt < 11:
        if sieve_list[current] and solve(current):
            cnt +=1
            print(f"Found {current}")
            tong += current
        current += 1
    print(tong)