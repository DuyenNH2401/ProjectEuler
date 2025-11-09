"""
như ta biết thì bội của 3 và 5 nhỏ hơn 10 là 3 5 6 và 9 có tổng là 23.
hỏi: tổng của các bội của 3 và 5 nhỏ hơn 1000 là bao nhiêu

Giải:
cứ 30 đơn vị số thì tổng của 3 nhiều hơn của 5, 9 đơn vị
như sao:
10 40 70 100 --> 4
20 50 80 110 --> 3
30 60 90 120 --> 2
"""

def sum_of_multiples(n: int, limit: int) -> int:
    total_sum, num = 0, n
    while n < limit:
        total_sum += n
        n += num
    return total_sum

if __name__ == '__main__':
    test_case = int(input("How many test cases?: "))
    while test_case > 0:
        test_case -= 1
        limit = int(input("Find the sum of all multiples of 3 or 5 below: "))
        sum_3 = sum_of_multiples(3, limit)
        sum_5 = sum_of_multiples(5, limit)
        sum_15 = sum_of_multiples(15, limit)  # To avoid double counting
        total_sum = sum_3 + sum_5 - sum_15
        print(f"The sum of all multiples of 3 or 5 below {limit} is: {total_sum}")