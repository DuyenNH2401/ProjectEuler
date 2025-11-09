
lst = [2*n**2 for n in range(1000)]
n = 6*10**6
sieve_lst = [True] * n
prime_lst = []
odd_non_prime_lst = []

def main():
    sieve()
    for index, value in enumerate(sieve_lst):
        if not value and index % 2 == 1:
            odd_non_prime_lst.append(index)
    print(solve())

def solve():
    check = False
    for x in odd_non_prime_lst:
        for y in prime_lst:
            for z in lst:
                check = False
                if y+z > x:
                    break
                if y +z == x:
                    check = True
                    break
            if check:
               break
        if not check:
            print(x)

def sieve():
    sieve_lst[0] = sieve_lst[1] = False
    for i in range(2,int(n**0.5)+1):
        if sieve_lst[i]:
            prime_lst.append(i)
            for j in range(i*i, n, i):
                sieve_lst[j] = False

if __name__ == '__main__':
    main()