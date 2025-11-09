
def generate_num():
    lst_of_nums = []
    for a in range(2,101):
        for b in range(2,101):
            lst_of_nums.append(a**b)
    return lst_of_nums

if __name__ == '__main__':
    cnt = 0
    lst_of_nums = generate_num()

    print(lst_of_nums)
    print(len(lst_of_nums))