def main():
    total = 0
    for i in range(2,295246):
        if fifth_pow_check(i):
            total += i
    return total

def fifth_pow_check(n):
    tmp = n
    num_check = 0
    while n != 0:
        num_check += (n % 10)**5
        n //= 10
    return num_check == tmp

if __name__ == '__main__':
    sum_of_all = main()
    print(sum_of_all)