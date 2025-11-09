def main():
    cnt = 0
    for i in range(1,101):
        for j in range(1,i+1):
            if solve(i, j) > 1000000:
                cnt +=1
    print(cnt)

def fact(n):
    if n == 0 or n == 1:
        return 1
    return n * fact(n-1)

def solve(n, r):
    f = lambda n, r: (fact(n))/(fact(r)*fact(n-r))
    return f(n, r)

if __name__ == '__main__':
    main()