def power_of_num(n,m):
    tmp = n
    if m == 1:
        return n
    if m == 0:
        return 1
    while m > 1:
        n *= tmp
        m -= 1
    return n

def sum_of_digital(n):
    sum = 0
    while n != 0:
        sum += n % 10
        n //= 10
    return sum

if __name__ == '__main__':
    num = power_of_num(2, 1000)
    sum_of_digi = sum_of_digital(num)
    print(sum_of_digi)