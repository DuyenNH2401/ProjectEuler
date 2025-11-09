from math import factorial


def sum_of_fac_digital(n):
    total = 0
    tmp = n
    while n != 0:
        total += factorial(n % 10)
        n //= 10
    return total == tmp

if __name__ == '__main__':
    lst_of_q34 = []
    for i in range(10,2540160):
        if sum_of_fac_digital(i):
            lst_of_q34.append(i)

    print(sum(lst_of_q34))