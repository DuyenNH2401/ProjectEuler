"""
tim số palindrome lớn nhất tạo từ tích của 2 số có 3 chữ số
"""

def is_palindrome(n):
    tmp = n
    check = 0
    while n != 0:
        check = check * 10 + n % 10
        n //= 10
    return tmp == check

def find_largest_pal():
    largest_palindrome = 0
    tmp = 0
    for i in range(999, 99, -1):
        for j in range(i, 99, -1):
            tmp = i * j
            if tmp < largest_palindrome:
                break
            if is_palindrome(tmp):
                largest_palindrome = tmp
    return largest_palindrome

if __name__ == '__main__':
    largest_pal = find_largest_pal()
    print(largest_pal)


