def is_palindromes(n):
    tmp = n
    result = 0
    while n != 0:
        result = result*10 + n%10
        n //= 10
    return result == tmp

def octtobin(n):
    result = ""
    while n != 0:
        result += str(n % 2)
        n //= 2
    return int(result[::-1])

if __name__ == '__main__':
    tong = 0
    for i in range(1,1000001):
        if is_palindromes(i) and is_palindromes(octtobin(i)):
            tong += i
    print(tong)