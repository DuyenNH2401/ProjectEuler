"""
tìm bộ ba pytago thỏa điệu kiện
a + b + c = 1000
a^2 + b^2 = c^2
Giải:
ta có

(a+b)^2 = (1000-c)^2
2ab = 1000^2 - 2000c
"""

def triange_pytago(a, b, c):
    return a**2 + b**2 == c**2 or a**2 + c**2 == b**2 or c**2 + b**2 == a**2


if __name__ == '__main__':

    for a in range(1000,1,-1):
        for b in range(1000,a,-1):
            c = 1000-a-b
            if triange_pytago(a,b,c):
                print(f"{a}, {b},{c}")