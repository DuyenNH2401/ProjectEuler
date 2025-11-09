"""
tìm độ lệch giữa tổng bình phương các số và tổng các số bình phương từ 1 --> 100
"""
def sum_of_square(n):
    sum = 0
    for i in range(n+1):
        sum += i**2
    return sum
def square_of_sum(n):
    sum = 0
    for i in range(n+1):
        sum += i
    return sum**2
if __name__ == '__main__':
    n = 100
    print(f"The difference is: {square_of_sum(n)-sum_of_square(n)}")