"""
tìm tổng của các số chẵn trong dãy fibonacci giới hạn dưới 4 triệu
"""
def fibonacci():
    f1, f2, fn =1, 1, 0
    sum = 0
    while fn < 4000000:
        fn = f1 + f2
        f1, f2 = f2, fn
        if fn % 2 == 0:
           sum += fn
    return sum

if __name__ == '__main__':
    print(fibonacci())
