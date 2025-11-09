"""
số triangle là số tạo từ tổng các số tự nhiên liên tiếp
ví dụ
1 = 1
3 = 1 + 2
6 = 1 + 2 + 3
10 = 1 + 2 + 3 + 4
15 =1 + ... + 5
...
và số 28 là số đầu tiên có 5 ước(không kể ban thân nó)
tìm số triangle đầu tiên có 500 ước

"""
from math import isqrt

def divisor(n):
    count = 0
    for i in range(1, isqrt(n)+1):
        if n % i == 0:
            count += 2
        if n / i == i:
            count -= 1
    return count > 500

if __name__ == '__main__':
    check = False
    n = 1
    sum = 0
    while not check:
        sum += n
        n+=1
        if divisor(sum):
            break
    print(sum)