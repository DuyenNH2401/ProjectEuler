
def main():
    lst_of_nums = generate_num()
    print(max(lst_of_nums))

def pandigital(n):
    return len(n) == 9 and set(n) == set("123456789")

def generate_num():
    num = ""
    lst = []
    for i in range(1, 100000):
        for j in range(1, 10):
            num += str(i * j)
            print(len(num))
            if len(num) > 9:
                num = ""
                break
            if len(num) == 9 and pandigital(num):
                lst.append(num)
                num = ""
    return lst

if __name__ == '__main__':
    main()