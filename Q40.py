
def main():
    lst_of_result = solve()
    result = 1
    for num in lst_of_result:
        result *= num
    print(result)

def solve():
    num = ("")
    cnt = 0
    check = 1
    result = []
    for i in range(1, 1000001):
        num += str(i)
        cnt += 1
        if len(num) == check:
            result.append(int(num[-1]))
            check *= 10
        elif len(num) > check:
            result.append(int(num[-1-(len(num)-check)]))
            check *= 10
    return result

if __name__ == '__main__':
    main()