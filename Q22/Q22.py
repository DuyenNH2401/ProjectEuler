
def score_names(names):
    tong = 0
    for i in names:
        tong += (ord(i) - 64)
    return tong

if __name__ == '__main__':
    score = []
    count = 1
    with open("0022_names.txt", "r") as f:
        line = f.read()
        ten_str = line.strip().replace('"', '')
        danh_sach_ten = ten_str.split(",")
        danh_sach_ten.sort()
        for ten in danh_sach_ten:
            score_name = score_names(ten)
            score.append(score_name*count)
            count += 1
    print(sum(score))