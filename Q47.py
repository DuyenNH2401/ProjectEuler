import math

def main():
    print(solve());

def solve():
    num = 1;
    while True:
        s1 = fact(num);
        s2 = fact(num+1);
        s3 = fact(num+2);
        s4 = fact(num+3);
        if (len(s1) == 4 and len(s2) == 4 and len(s3) == 4 and len(s4) == 4):
            return (num, num+1, num+2, num+3);
        num+=1;

def fact(n):
    s = set();
    for i in range(2, math.isqrt(n)+1):
        while n % i == 0:
            s.add(i);
            n //= i;
    if n != 1:
        s.add(n);
    return s;

if __name__ == '__main__':
    main();