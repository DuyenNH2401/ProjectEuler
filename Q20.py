def factorial(n):
    if n < 1: return 1
    else:
        return n * factorial(n - 1)


if __name__ == '__main__':
    fac = str(factorial(100))
    sum_of_digifact = sum(int(i) for i in fac)
    print(sum_of_digifact)