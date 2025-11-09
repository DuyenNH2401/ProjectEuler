from math import isqrt

def isprime(n):
    for i in range(2,isqrt(n)+1):
        if n % i == 0:
            return False
    return True

def rotation(n):
    lst_rotation = []
    length = len(str(n))
    str_n = str(n)
    for i in range(length):
        tmp = int(str_n[i:] + str_n[:i])
        if not isprime(tmp):
            return [0]
        lst_rotation.append(tmp)
    return lst_rotation

def main():
    tmp_result = []
    result = set()

    for i in range(2, 1000000):
        if isprime(i):
            rota = rotation(i)
            tmp_result.append(rota)
    for i in tmp_result:
        for j in i:
            result.add(j)
    print(len(result) - 1)

if __name__ == '__main__':
    main()
