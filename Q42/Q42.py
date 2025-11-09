
lst_of_nums = [False] * 1000
def main():
    create_triangle_nums()
    cnt = solve()
    print(cnt)

def solve():
    cnt = 0
    with open("0042_words.txt", mode= "r") as file:
        read = file.read()
        names = read.split(",")
        for name in names:
            total = 0
            _name = name.strip('"')
            for char in _name:
                total += ord(char)-64
            if lst_of_nums[total] == True:
                cnt +=1
    return cnt

def create_triangle_nums():
    for i in range(1,30):
        num = (1/2)*i*(i+1)
        lst_of_nums[int(num)] = True

if __name__ == "__main__":
    main()