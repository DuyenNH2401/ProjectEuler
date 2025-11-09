"""
tìm số nguyên dương nhỏ nhất có thể chia hết cho 1-->20

"""

def check(n):
    for i in range(1,21):
        if n % i != 0:
            return False
    return True

if __name__ == '__main__':
    smallest = False
    n = 3*5*7*11*13*17*19
    step = n
    while True:
        if check(n) == True:
            break
        n+=step
    print(n)