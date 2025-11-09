"""
Một số hoàn hảo là một số mà tổng các ước số thực của nó (các ước số không bao gồm chính nó)
đúng bằng chính số đó. Ví dụ, tổng các ước số thực của 28 là 1 + 2 + 4 + 7 + 14 = 28,
có nghĩa là 28 là một số hoàn hảo. Một số n được gọi là thiếu hụt nếu tổng các ước số thực
của nó nhỏ hơn n và được gọi là phong phú nếu tổng này vượt quá n. Vì 12 là số phong phú
nhỏ nhất, 1 + 2 + 3 + 4 + 6 = 16, nên số nhỏ nhất có thể được viết dưới dạng tổng của hai số
phong phú là 24. Bằng phân tích toán học, có thể chứng minh rằng tất cả các số nguyên lớn
hơn 28123 đều có thể được viết dưới dạng tổng của hai số phong phú.
Tuy nhiên, giới hạn trên này không thể giảm thêm bằng phân tích mặc dù người
ta biết rằng số lớn nhất không thể biểu diễn dưới dạng tổng của hai số phong phú nhỏ
hơn giới hạn này. Tìm tổng của tất cả các số nguyên dương mà không thể viết dưới dạng
tổng của hai số phong phú.
"""
from math import isqrt

lst_of_abundant = []
lst_of_deficient = []

def sum_divisors(n):
    tong = 0
    for i in range(1, isqrt(n)+1):
        if n % i == 0:
            tong += i
            if i != n // i and i != 1:
                tong += n/i
    return int(tong)

def create_lst_of_deficient():
    for i in range(1,28123):
        if sum_divisors(i) < i:
            lst_of_deficient.append(i)

if __name__ == '__main__':
    create_lst_of_deficient()
    lst_of_num = [32, 38, 44, 50]
    tong = sum(i for i in range(58))
    tong -= sum(lst_of_num)
    for i in lst_of_deficient:
        if i >57 and i % 2 != 0:
            tong += i
    print(tong)