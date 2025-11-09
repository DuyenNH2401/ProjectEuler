import math

def main():
    res = solve()
    print(res)

def solve():
    cnt = 0
    n = 285
    while True:
        n+=1
        tri = (n**2+n)//2
        if is_pan(tri) and is_hex(tri):
            print(n, tri)
            return tri

def is_pan(n:int)->int:
    check = (1+math.sqrt(1+24*n))/6
    return check.is_integer()

def is_hex(n:int)->int:
    check = (1+math.sqrt(1+8*n))/4
    return check.is_integer()

if __name__ == '__main__':
    main()