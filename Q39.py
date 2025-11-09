from pandas.io.formats.format import return_docstring


def main():
    lst = generate()
    maximize = max(lst, key= lambda x:x[1])
    print(maximize)

def generate():
    lst_of_cnt = []
    for p in range(1000,100,-1):
        cnt = 0
        for a in range(1, p//2):
            for b in range(a, p//2):
                c = p - a - b
                if c**2 == a**2 + b**2:
                    cnt += 1
        lst_of_cnt.append((p,cnt))
    return lst_of_cnt

if __name__ == '__main__':
    main()